"""Check scientific metric definitions and the public offline analysis workflow."""

import gzip
import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from rdkit import Chem, DataStructs

from llm_molecular_editing.analysis.analyze import analyze
from llm_molecular_editing.analysis.chemistry import FPGEN, diversity
from llm_molecular_editing.analysis.summarize import (
    build_generated_smiles,
    load_research_audits,
)
from llm_molecular_editing.analysis.summarize import (
    load_results as load_summary_results,
)


class AnalysisTest(unittest.TestCase):
    def test_compressed_research_audit_preserves_eligibility(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            record = {
                "run_id": "run00",
                "repeat_index": 1,
                "property_key": "EGFR",
                "prompt_name": "search-assisted",
                "evaluation_id": "EGFR-001",
                "strategy_id": "",
                "strategy_index": 1,
                "candidates": [
                    {
                        "candidate_rank": 1,
                        "candidate_source_valid": False,
                        "raw_exact_match": True,
                    }
                ],
            }
            text = json.dumps(record) + "\n"
            plain = root / "audit.jsonl"
            compressed = root / "audit.jsonl.gz"
            plain.write_text(text)
            with gzip.open(compressed, "wt", encoding="utf-8") as handle:
                handle.write(text)
            first = load_research_audits([plain])
            self.assertEqual(first, load_research_audits([compressed]))
            self.assertFalse(next(iter(first.values()))["candidate_source_valid"])

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.evaluation = self.root / "evaluation.csv"
        pd.DataFrame(
            {
                "evaluation_id": ["EGFR-001", "EGFR-002"],
                "parent_smiles": ["C", "C"],
                "child_smiles": ["CO", "CC"],
            }
        ).to_csv(self.evaluation, index=False)
        records = []
        for run in ("run00", "run01", "run02"):
            for prop in ("EGFR", "TK"):
                for eid, child in (("EGFR-001", "CO"), ("EGFR-002", "CC")):
                    for rank, smiles in enumerate(("CO", "CC", "invalid"), 1):
                        records.append(
                            dict(
                                model="model-a",
                                run_id=run,
                                property_key=prop,
                                evaluation_id=eid,
                                prompt_name="variety-oriented",
                                strategy_index=1,
                                candidate_rank=rank,
                                candidate_smiles=smiles,
                                exact_match=smiles == child,
                                status="ok",
                                source_request_id="shared",
                                input_smiles="C",
                                reference_child_smiles=child,
                            )
                        )
                    records.append(
                        {
                            **records[-1],
                            "strategy_index": 2,
                            "candidate_rank": "",
                            "candidate_smiles": "",
                            "exact_match": False,
                            "status": "error_api",
                            "source_request_id": "empty",
                        }
                    )
        self.rows = pd.DataFrame(records)
        self.results = self.root / "results.csv"
        self.rows.to_csv(self.results, index=False)

    def run_analysis(self, **options):
        return analyze(
            self.evaluation,
            [self.results],
            self.root / "analysis",
            figures=False,
            **options,
        )

    def test_diversity_matches_expanded_pairs_retaining_duplicates(self):
        smiles = ["CC", "CC", "CO", "N", "invalid", ""]
        fps = [FPGEN.GetFingerprint(Chem.MolFromSmiles(x)) for x in smiles[:4]]
        expected = np.mean(
            [
                1 - DataStructs.TanimotoSimilarity(a, b)
                for i, a in enumerate(fps)
                for b in fps[:i]
            ]
        )
        supplied, valid, unique, rate, score = diversity(smiles)
        self.assertEqual((supplied, valid, unique), (5, 4, 3))
        self.assertEqual(rate, 3 / 4)
        self.assertAlmostEqual(score, expected)
        self.assertEqual(diversity(["CC", "CC"])[-1], 0)

    def test_shared_requests_empty_failures_and_pooled_validity(self):
        tables = self.run_analysis()
        overall = tables["request_candidate_counts_by_run"].query(
            "property_key == 'ALL'"
        )
        self.assertTrue(overall.request_count.eq(2).all())
        self.assertTrue(overall.mean_candidate_count.eq(1.5).all())
        self.assertTrue(overall.mean_valid_candidate_count.eq(1).all())
        valid = tables["validity_summary"].query("property_key == 'ALL'").iloc[0]
        self.assertEqual(valid.supplied, 36)
        self.assertAlmostEqual(valid.mean_valid_rate, 2 / 3)
        self.assertTrue(tables["exact_summary"].mean_success_rate.eq(1).all())
        errors = tables["request_status"].query("status == 'error_api'")
        self.assertEqual(errors["size"].sum(), 12)
        self.assertTrue((self.root / "analysis/analysis_manifest.json").exists())

    def test_run_sd_and_union_have_different_meaning(self):
        # Remove matching candidates for case 2 in two runs, preserving failed slots.
        change = (
            self.rows.run_id.ne("run00")
            & self.rows.evaluation_id.eq("EGFR-002")
            & self.rows.candidate_smiles.eq("CC")
        )
        self.rows.loc[change, ["candidate_smiles", "exact_match"]] = ["N", False]
        # Source identity changes because this fixture now uses different pools.
        self.rows["source_request_id"] += ":" + self.rows.evaluation_id
        self.rows.to_csv(self.results, index=False)
        tables = self.run_analysis()
        exact = tables["exact_summary"].query("property_key == 'ALL'").iloc[0]
        self.assertAlmostEqual(exact.mean_success_rate, np.mean([1, 0.5, 0.5]))
        self.assertAlmostEqual(exact.sd_success_rate, np.std([1, 0.5, 0.5], ddof=1))
        union = tables["union_summary"].query("property_key == 'ALL'").iloc[0]
        self.assertEqual(union.success_rate, 1)

    def test_research_exclusion_affects_exact_only_for_legacy_and_fresh(self):
        self.rows["prompt_name"] = "search-assisted"
        self.rows["candidate_source_valid"] = False
        self.rows["eligible_exact_match"] = False
        for fresh in (False, True):
            with self.subTest(fresh=fresh):
                self.rows["prompt_name"] = (
                    "search-assisted" if fresh else "research-guided"
                )
                if fresh:
                    self.rows["raw_exact_match"] = self.rows.exact_match
                    self.rows["exact_match"] = False
                self.rows.to_csv(self.results, index=False)
                tables = self.run_analysis()
                self.assertTrue(tables["exact_summary"].mean_success_rate.eq(0).all())
                self.assertTrue(
                    tables["diversity_summary"].mean_diversity_score.gt(0).all()
                )

    def test_missing_cases_and_duplicate_files_are_rejected(self):
        incomplete = self.rows.loc[
            ~(
                self.rows.run_id.eq("run02")
                & self.rows.property_key.eq("TK")
                & self.rows.evaluation_id.eq("EGFR-002")
            )
        ]
        incomplete.to_csv(self.results, index=False)
        with self.assertRaisesRegex(ValueError, "Incomplete cases"):
            self.run_analysis()
        with self.assertRaisesRegex(ValueError, "Duplicate scoring"):
            analyze(self.evaluation, [self.results, self.results], self.root / "bad")

    def test_no_candidates_preserves_undefined_valid_rate(self):
        self.rows = self.rows.loc[self.rows.strategy_index.eq(2)].copy()
        self.rows.to_csv(self.results, index=False)
        tables = self.run_analysis()
        self.assertTrue(tables["validity_summary"].mean_valid_rate.isna().all())
        self.assertTrue(tables["diversity_summary"].mean_diversity_score.eq(0).all())
        self.assertTrue(tables["exact_summary"].mean_success_rate.eq(0).all())
        self.assertTrue(
            tables["request_candidate_counts_summary"].mean_candidate_count.eq(0).all()
        )

    def test_all_validity_pools_candidate_counts(self):
        # EGFR supplies 2 valid + 1 invalid; TK supplies only the 2 valid strings.
        self.rows = self.rows.loc[
            ~(
                self.rows.property_key.eq("TK")
                & self.rows.candidate_smiles.eq("invalid")
            )
        ].copy()
        self.rows["source_request_id"] += ":" + self.rows.property_key
        self.rows.to_csv(self.results, index=False)
        tables = self.run_analysis()
        overall = tables["validity_summary"].query("property_key == 'ALL'").iloc[0]
        self.assertAlmostEqual(overall.mean_valid_rate, 4 / 5)
        self.assertNotAlmostEqual(overall.mean_valid_rate, (2 / 3 + 1) / 2)

    def test_na_placeholder_is_an_invalid_candidate_not_a_missing_row(self):
        self.rows.loc[self.rows.candidate_smiles.eq("invalid"), "candidate_smiles"] = (
            "N/A"
        )
        self.rows.to_csv(self.results, index=False)
        tables = self.run_analysis()
        overall = tables["validity_summary"].query("property_key == 'ALL'").iloc[0]
        self.assertEqual(overall.supplied, 36)
        self.assertAlmostEqual(overall.mean_valid_rate, 2 / 3)
        invalid = (
            tables["invalid_categories_summary"]
            .query("property_key == 'ALL' and error_category == 'placeholder'")
            .iloc[0]
        )
        self.assertEqual(invalid["count"], 12)

    def test_minimal_summary_retains_placeholders_without_rationale_columns(self):
        rows = self.rows.assign(strategy_id="TEST")
        rows.loc[rows.candidate_smiles.eq("invalid"), "candidate_smiles"] = "N/A"
        rows.to_csv(self.results, index=False)
        loaded = load_summary_results([self.results])
        self.assertTrue(loaded.repeat_index.eq(1).all())
        generated = build_generated_smiles(loaded)
        self.assertEqual(generated.candidate_smiles.eq("N/A").sum(), 12)
        self.assertTrue(generated.edit_summary.eq("").all())
        self.assertTrue(generated.editor_rationale.eq("").all())

    def test_models_are_not_silently_pooled(self):
        extra = self.rows.assign(model="model-b")
        pd.concat([self.rows, extra]).to_csv(self.results, index=False)
        with self.assertRaisesRegex(ValueError, "single model"):
            self.run_analysis()
        tables = self.run_analysis(group_by="model")
        self.assertEqual(
            set(tables["exact_summary"].prompt_name), {"model-a", "model-b"}
        )

    def test_legacy_condition_names_and_cli_filters_keep_identical_metrics(self):
        current = self.run_analysis(prompts=["variety-oriented"])
        self.rows["prompt_name"] = "general-plus-property-specific-strategy-guided"
        self.rows.to_csv(self.results, index=False)
        legacy = self.run_analysis(prompts=["strategy-guided"])
        for name in current:
            pd.testing.assert_frame_equal(current[name], legacy[name])

    def test_posthoc_overlay_and_figures(self):
        extra = self.rows.loc[
            self.rows.evaluation_id.eq("EGFR-002") & self.rows.strategy_index.eq(1)
        ].copy()
        path = self.root / "posthoc.csv"
        extra.to_csv(path, index=False)
        tables = analyze(
            self.evaluation, [self.results], self.root / "plots", posthoc_paths=[path]
        )
        self.assertEqual(
            set(tables["exact_summary"].prompt_name),
            {"variety-oriented", "posthoc_variety_oriented"},
        )
        counts = tables["request_candidate_counts_by_run"].query(
            "property_key == 'ALL'"
        )
        self.assertEqual(set(counts.request_count), {2, 3})
        for name in (
            "exact_match.pdf",
            "structural_diversity.png",
            "invalid_breakdown_ALL.pdf",
        ):
            self.assertGreater(
                (self.root / "plots/figures" / name).stat().st_size, 1000
            )


if __name__ == "__main__":
    unittest.main()
