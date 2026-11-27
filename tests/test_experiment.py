import copy
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

from llm_molecular_editing import experiment
from llm_molecular_editing.batch.collect import collect_run
from llm_molecular_editing.batch.common import (
    canonicalize_smiles_for_match,
    read_jsonl,
    write_json,
    write_jsonl,
)
from llm_molecular_editing.batch.providers import get_provider
from llm_molecular_editing.batch.providers.base import BatchStatus, NormalizedResponse
from llm_molecular_editing.batch.tasks import build_tasks
from llm_molecular_editing.config import load_experiment_config


class ExperimentTest(unittest.TestCase):
    def test_export_recovers_every_reference_with_equivalent_smiles(self):
        """Export must compare structures even when a stored child is noncanonical."""
        evaluation = pd.read_csv(
            experiment.ROOT / "data/evaluation_sets/evaluation_set.csv",
            keep_default_na=False,
        )
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            originals, targets = [], []
            for record in evaluation.to_dict("records"):
                base = {
                    "evaluation_id": record["evaluation_id"],
                    "prompt_name": "variety-oriented",
                    "strategy_index": 1,
                    "property_key": record["evaluation_id"].split("-")[0],
                    "reference_child_smiles": record["child_smiles"],
                }
                originals.append(
                    {
                        **base,
                        "candidate_rank": 1,
                        "candidate_smiles": canonicalize_smiles_for_match(
                            record["child_smiles"]
                        ),
                        "status": "ok",
                    }
                )
                targets.append(
                    {
                        "source_group": "job",
                        "source_key": list(experiment.source_key(base)),
                        "custom_id": record["evaluation_id"],
                        "component": "specific",
                        "target": base,
                    }
                )
            write_json(
                root / "job/batch/prepare.json", {"prompt_names": ["variety-oriented"]}
            )
            write_jsonl(root / "job/variety-oriented/results.jsonl", originals)
            plan = {
                "model": "gpt56",
                "run_id": "run00",
                "jobs": [{"group": "job"}],
                "targets": targets,
            }
            destination = root / "out.csv"
            with patch.object(experiment, "verify_plan"):
                experiment.export_results(root, plan, destination)
            result = pd.read_csv(destination)
            self.assertEqual(len(result), 60)
            self.assertTrue(
                result.exact_match.all(),
                result.loc[~result.exact_match, "evaluation_id"].tolist(),
            )

    def test_all_settings_render_provider_inputs_without_credentials(self):
        """Exercise every config/property with two real strategies and one parent."""
        for model in experiment.MODELS:
            for path in experiment.configurations(model):
                config = load_experiment_config(path)
                evaluation = pd.read_csv(config.evaluation_set)
                for prop, settings in config.properties.items():
                    if model == "posthoc":
                        continue  # Assigned selections are exercised end to end below.
                    with self.subTest(model=model, config=path.name, property=prop):
                        eid = next(
                            x
                            for x in evaluation.evaluation_id
                            if x.startswith(settings.evaluation_prefix + "-")
                        )
                        library = json.loads(settings.strategy_library.read_text())
                        ids = tuple(s["strategy_id"] for s in library["strategies"][:2])
                        tasks, _ = build_tasks(
                            config, prop, evaluation_ids=(eid,), strategy_ids=ids
                        )
                        self.assertEqual(len(tasks), 2 * len(config.prompt_conditions))
                        adapter = get_provider(config.provider.name)
                        for task in tasks:
                            request = adapter.build_request(config, task)
                            self.assertEqual(
                                adapter.input_custom_id(request), task["custom_id"]
                            )
                            self.assertNotIn(
                                "reference_child_smiles", json.dumps(request)
                            )
                        if "search-assisted" in config.prompt_conditions:
                            self.assertIn("research_audit_context", tasks[0])
                            self.assertEqual(
                                config.provider.parameters["web_search"][
                                    "max_tool_calls"
                                ],
                                3,
                            )

    def test_sharing_keeps_independent_slots_and_normalizes_only_bookkeeping(self):
        task = {
            "result_base": {
                "prompt_name": "variety-oriented",
                "evaluation_id": "EGFR-001",
                "strategy_index": 1,
            },
            "rendered_prompt": "All-strategies evaluation for EGFR-001; parent=CC",
        }
        alias = copy.deepcopy(task)
        alias["result_base"]["evaluation_id"] = "EGFR-002"
        alias["rendered_prompt"] = alias["rendered_prompt"].replace(
            "EGFR-001", "EGFR-002"
        )
        self.assertEqual(
            experiment.sharing_key("specific", task),
            experiment.sharing_key("specific", alias),
        )
        alias["result_base"]["strategy_index"] = 2
        self.assertNotEqual(
            experiment.sharing_key("specific", task),
            experiment.sharing_key("specific", alias),
        )
        self.assertNotEqual(
            experiment.sharing_key("specific", task),
            experiment.sharing_key("general", task),
        )
        alias = copy.deepcopy(task)
        alias["rendered_prompt"] += " changed input"
        self.assertNotEqual(
            experiment.sharing_key("specific", task),
            experiment.sharing_key("specific", alias),
        )

    def test_posthoc_three_runs_collect_and_rescore_shared_targets_offline(self):
        """Exercise real preparation and collection with local provider fixtures."""
        with tempfile.TemporaryDirectory() as temporary:
            for run in ["run00", "run01", "run02"]:
                plan = experiment.prepare("posthoc", run, Path(temporary))
                root, _ = experiment.location("posthoc", run, Path(temporary))
                self.assertEqual(plan["api_requests"], 6)
                self.assertEqual(plan["scoring_requests"], 9)
                assignments = {
                    (t["target"]["evaluation_id"], t["target"]["strategy_id"])
                    for t in plan["targets"]
                }
                self.assertEqual(len(assignments), 6)
                self.assertIn(("STAB-019", "MOL_EDIT_006"), assignments)
                for job in plan["jobs"]:
                    config = load_experiment_config(experiment.ROOT / job["config"])
                    batch = root / job["group"] / "batch"
                    write_json(batch / "submission.json", {"batch_id": "fixture"})
                    manifests = read_jsonl(batch / "manifest.jsonl")
                    responses = [
                        NormalizedResponse(
                            custom_id=t["custom_id"],
                            input_tokens=1,
                            output_tokens=1,
                            output_text=json.dumps(
                                {
                                    "candidates": [
                                        {
                                            "smiles": t["result_base"][
                                                "reference_child_smiles"
                                            ],
                                            "edit_summary": "fixture",
                                            "rationale": "fixture",
                                        }
                                    ]
                                }
                            ),
                        )
                        for t in manifests
                    ]
                    provider = get_provider(config.provider.name)
                    with (
                        patch.object(
                            provider,
                            "retrieve",
                            return_value=BatchStatus("completed", True, True, {}),
                        ),
                        patch.object(
                            provider, "collect_responses", return_value=responses
                        ),
                    ):
                        collect_run(
                            experiment.ROOT / job["config"],
                            job["property"],
                            run,
                            output_root=root,
                        )
                destination = Path(temporary) / (run + ".csv.gz")
                self.assertEqual(experiment.export_results(root, plan, destination), 9)
                frame = pd.read_csv(destination)
                self.assertTrue(frame.exact_match.all())
                self.assertEqual(set(frame.run_id), {run})
                self.assertEqual(len(frame[frame.property_key == "TK"]), 3)
                changed = copy.deepcopy(plan)
                changed["targets"][0]["target"]["reference_child_smiles"] = "C"
                experiment.export_results(root, changed, destination)
                self.assertEqual(int(pd.read_csv(destination).exact_match.sum()), 8)
                with self.assertRaises(FileExistsError):
                    experiment.prepare("posthoc", run, Path(temporary))
                # Detect tampering before a paid submission can be attempted.
                file = root / plan["jobs"][0]["group"] / "batch/input.jsonl"
                file.write_text(file.read_text() + "\n")
                with self.assertRaises(ValueError):
                    experiment.verify_plan(root, plan)

    def test_export_uses_research_eligibility_after_reference_rescoring(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            base = {
                "evaluation_id": "EGFR-001",
                "prompt_name": "search-assisted",
                "strategy_index": 1,
                "property_key": "EGFR",
                "reference_child_smiles": "CC",
            }
            target = {**base, "evaluation_id": "EGFR-002"}
            write_json(
                root / "job/batch/prepare.json", {"prompt_names": ["search-assisted"]}
            )
            row = {
                **base,
                "candidate_rank": 1,
                "candidate_smiles": "CC",
                "exact_match": True,
                "candidate_source_valid": False,
                "status": "ok",
            }
            write_jsonl(root / "job/search-assisted/results.jsonl", [row])
            plan = {
                "model": "gpt56",
                "run_id": "run00",
                "jobs": [{"group": "job"}],
                "targets": [
                    {
                        "source_group": "job",
                        "source_key": list(experiment.source_key(base)),
                        "custom_id": "fixture",
                        "component": "research_specific",
                        "target": target,
                    }
                ],
            }
            dest = root / "out.csv"
            with patch.object(experiment, "verify_plan"):
                experiment.export_results(root, plan, dest)
            result = pd.read_csv(dest).iloc[0]
            self.assertTrue(result.raw_exact_match)
            self.assertFalse(result.exact_match)
            self.assertFalse(result.eligible_exact_match)


if __name__ == "__main__":
    unittest.main()
