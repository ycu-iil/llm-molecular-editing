"""Recompute exact recovery, diversity and quality from exported candidates."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd
from rdkit import rdBase

from llm_molecular_editing.analysis.chemistry import DIVERSITY_DEFINITION, canonical
from llm_molecular_editing.analysis.metrics import bools, build_figure_data
from llm_molecular_editing.analysis.quality import quality_tables, summarize
from llm_molecular_editing.prompt_conditions import canonical_prompt_name

COMBINED = "general-plus-property-specific-strategy-guided"
SLOT = [
    "model",
    "run_id",
    "property_key",
    "evaluation_id",
    "prompt_name",
    "strategy_index",
]
COLUMNS = {
    *SLOT,
    "candidate_smiles",
    "candidate_rank",
    "exact_match",
    "raw_exact_match",
    "eligible_exact_match",
    "candidate_source_valid",
    "status",
    "source_request_id",
    "source_group",
    "source_custom_id",
    "input_smiles",
    "reference_child_smiles",
}


def condition(value):
    name = canonical_prompt_name(value)
    return "strategy-guided" if name == COMBINED else name


def digest(path):
    with Path(path).open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def load_candidates(paths, evaluation, scope="main"):
    frames = []
    for path in paths:
        frame = pd.read_csv(
            path, dtype=str, keep_default_na=False, usecols=lambda c: c in COLUMNS
        )
        required = {
            *SLOT,
            "candidate_smiles",
            "candidate_rank",
            "exact_match",
            "status",
        }
        missing = required - set(frame.columns)
        if missing:
            raise ValueError(f"Missing columns in {path}: {sorted(missing)}")
        for column in ("source_request_id", "source_group", "source_custom_id"):
            if column not in frame:
                frame[column] = ""
        legacy = frame.source_request_id.ne("")
        fresh = frame.source_group.ne("") & frame.source_custom_id.ne("")
        if not (legacy | fresh).all():
            raise ValueError(
                "Generation identity requires source_request_id "
                "or source_group/source_custom_id"
            )
        identities = frame[
            ["model", "run_id", "source_request_id", "source_group", "source_custom_id"]
        ]
        frame["_request_id"] = [
            json.dumps(
                [scope, model, run, rid] if rid else [scope, model, run, group, custom]
            )
            for model, run, rid, group, custom in identities.itertuples(
                index=False, name=None
            )
        ]
        frame["prompt_name"] = frame.prompt_name.map(condition)
        frames.append(frame)
    if not frames:
        raise ValueError("At least one result file is required")
    rows = pd.concat(frames, ignore_index=True).fillna("")
    if rows[list(SLOT)].eq("").any().any():
        raise ValueError("Empty scoring-slot identity")
    if rows.duplicated([*SLOT, "candidate_rank"]).any():
        raise ValueError(
            "Duplicate scoring slot/candidate rank; do not load overlapping files"
        )
    rows["has_candidate"] = rows.candidate_smiles.str.strip().ne("")
    if rows.loc[rows.has_candidate, "candidate_rank"].eq("").any():
        raise ValueError("Nonempty candidate without rank")
    lookup = {x: canonical(x) for x in rows.candidate_smiles.unique()}
    rows["canonical_candidate_smiles"] = rows.candidate_smiles.map(lookup)
    references = evaluation.set_index("evaluation_id")
    if not rows.evaluation_id.isin(references.index).all():
        raise ValueError("Unknown evaluation ID")
    children = rows.evaluation_id.map(references.child_smiles.map(canonical))
    raw = rows.canonical_candidate_smiles.ne("") & rows.canonical_candidate_smiles.eq(
        children
    )
    for column, reference_column in (
        ("input_smiles", "parent_smiles"),
        ("reference_child_smiles", "child_smiles"),
    ):
        if column in rows:
            expected = rows.evaluation_id.map(
                references[reference_column].map(canonical)
            )
            if not rows[column].map(canonical).eq(expected).all():
                raise ValueError(f"Molecular pair mismatch: {column}")
    research = rows.prompt_name.eq("research-guided")
    saved_raw = bools(rows["exact_match"])
    if "raw_exact_match" in rows:
        supplied_raw = rows.raw_exact_match.ne("")
        saved_raw = saved_raw.where(~supplied_raw, bools(rows.raw_exact_match))
    # Historical tables store raw Exact Match; fresh exports supply raw_exact_match.
    if not saved_raw.eq(raw).all():
        raise ValueError("Saved Exact Match disagrees with the reference structures")
    if research.any():
        if not {"eligible_exact_match", "candidate_source_valid"} <= set(rows):
            raise ValueError("Research results require source eligibility columns")
        eligible = raw & bools(rows.candidate_source_valid)
        if (
            not bools(rows.loc[research, "eligible_exact_match"])
            .eq(eligible[research])
            .all()
        ):
            raise ValueError("Research eligibility disagrees with the source audit")
        raw = raw.where(~research, eligible)
    rows["exact_bool"] = raw
    return rows


def check_coverage(rows, evaluation, expected_runs):
    observed = rows[
        ["run_id", "property_key", "evaluation_id", "prompt_name"]
    ].drop_duplicates()
    runs = sorted(rows.run_id.unique())
    if len(runs) != expected_runs:
        raise ValueError(f"Expected {expected_runs} runs, found {runs}")
    prompts = sorted(rows.prompt_name.unique())
    for prop in sorted(rows.property_key.unique()):
        prefix = "EGFR" if prop == "TK" else prop
        expected_ids = set(
            evaluation.loc[
                evaluation.evaluation_id.str.startswith(prefix + "-"), "evaluation_id"
            ]
        )
        if not expected_ids:
            raise ValueError(f"No evaluation cases for property {prop}")
        for run in runs:
            for prompt in prompts:
                actual = set(
                    observed.loc[
                        observed.run_id.eq(run)
                        & observed.property_key.eq(prop)
                        & observed.prompt_name.eq(prompt),
                        "evaluation_id",
                    ]
                )
                if actual != expected_ids:
                    raise ValueError(
                        f"Incomplete cases: {run}/{prop}/{prompt}; "
                        f"missing={sorted(expected_ids - actual)}"
                    )


def add_overall(tables):
    # ALL exact/diversity has equal case weights; quality pools scoring rows.
    for name in ("exact_by_run", "diversity_by_run"):
        frame = tables[name]
        source = tables[
            "success_by_evaluation" if name == "exact_by_run" else "diversity"
        ]
        if name == "exact_by_run":
            all_runs = source.groupby(["run_id", "prompt_name"], as_index=False).agg(
                success_rate=("success", "mean")
            )
        else:
            all_runs = source.groupby(["run_id", "prompt_name"], as_index=False).agg(
                mean_unique_rate=("unique_rate", "mean"),
                mean_diversity_score=("diversity_score", "mean"),
            )
        all_runs["property_key"] = "ALL"
        if name == "exact_by_run":
            totals = frame.groupby(["run_id", "prompt_name"], as_index=False)[
                ["successful", "total"]
            ].sum()
            all_runs = all_runs.merge(totals, on=["run_id", "prompt_name"])
            tables["exact_summary"] = pd.concat(
                [
                    tables["exact_summary"],
                    summarize(
                        all_runs,
                        {"success_rate": ("mean_success_rate", "sd_success_rate")},
                    ),
                ],
                ignore_index=True,
            )
        else:
            tables["diversity_summary"] = pd.concat(
                [
                    tables["diversity_summary"],
                    summarize(
                        all_runs,
                        {
                            "mean_unique_rate": ("mean_unique_rate", "sd_unique_rate"),
                            "mean_diversity_score": (
                                "mean_diversity_score",
                                "sd_diversity_score",
                            ),
                        },
                    ),
                ],
                ignore_index=True,
            )
        tables[name] = pd.concat([frame, all_runs], ignore_index=True)
    union = (
        tables["union_summary"]
        .groupby("prompt_name", as_index=False)[["successful", "total"]]
        .sum()
    )
    union["success_rate"] = union.successful / union.total
    union["property_key"] = "ALL"
    tables["union_summary"] = pd.concat(
        [tables["union_summary"], union], ignore_index=True
    )


def analyze(
    evaluation_path,
    paths,
    output,
    *,
    prompts=None,
    group_by="prompt",
    posthoc_paths=(),
    expected_runs=3,
    figures=True,
):
    evaluation = pd.read_csv(evaluation_path, keep_default_na=False)
    if evaluation.evaluation_id.duplicated().any():
        raise ValueError("Duplicate evaluation IDs")
    rows = load_candidates(paths, evaluation)
    if prompts:
        rows = rows.loc[rows.prompt_name.isin([condition(p) for p in prompts])].copy()
    if rows.empty:
        raise ValueError("No selected candidates")
    if posthoc_paths:
        if group_by != "prompt" or rows.model.nunique() != 1:
            raise ValueError(
                "Posthoc overlay requires a single-model prompt comparison"
            )
        extra = load_candidates(posthoc_paths, evaluation, "posthoc")
        if set(extra.model) != set(rows.model) or set(extra.run_id) != set(rows.run_id):
            raise ValueError("Posthoc model/runs differ from the base")
        if set(extra.prompt_name) != {"strategy-guided"}:
            raise ValueError(
                "Posthoc files must contain only additional strategy requests"
            )
        base = rows.loc[rows.prompt_name.eq("strategy-guided")].copy()
        if base.empty:
            raise ValueError("Posthoc requires the ordinary Strategy-guided pool")
        # Extra requests get a disjoint index, while generation identities persist.
        offset = pd.to_numeric(base.strategy_index).max()
        extra["strategy_index"] = pd.to_numeric(extra.strategy_index) + offset
        extra["prompt_name"] = base["prompt_name"] = "posthoc_strategy_guided"
        rows = pd.concat([rows, base, extra], ignore_index=True)
    if group_by == "model":
        if rows.prompt_name.nunique() != 1:
            raise ValueError(
                "Model comparison requires one condition; use --prompts strategy-guided"
            )
        rows["prompt_name"] = rows.model
    elif rows.model.nunique() != 1:
        raise ValueError(
            "Prompt comparison requires a single model; use --group-by model"
        )
    check_coverage(rows, evaluation, expected_runs)
    print(f"Analyzing {len(rows):,} scoring rows", flush=True)
    data = build_figure_data(evaluation, rows)
    tables = {
        name: frame
        for name, frame in data.items()
        if isinstance(frame, pd.DataFrame) and name not in {"universe", "success"}
    }
    add_overall(tables)
    tables.update(quality_tables(rows))
    slots = rows.drop_duplicates(
        ["run_id", "property_key", "evaluation_id", "prompt_name", "strategy_index"]
    )
    tables["request_status"] = slots.groupby(
        ["run_id", "property_key", "prompt_name", "status"], as_index=False
    ).size()
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    for name, table in tables.items():
        table.to_csv(output / f"{name}.csv", index=False)
    if figures:
        from llm_molecular_editing.analysis.figures import plot_tables

        plot_tables(tables, output / "figures")
    manifest = {
        "inputs": [
            {"path": str(p), "sha256": digest(p)}
            for p in [evaluation_path, *paths, *posthoc_paths]
        ],
        "group_by": group_by,
        "prompts": prompts,
        "expected_runs": expected_runs,
        "scoring_rows": len(rows),
        "scoring_requests": len(slots),
        "diversity": DIVERSITY_DEFINITION,
        "aggregation": (
            "Equal-case exact/diversity; candidate-pooled ALL validity; "
            "distinct-source request counts; run mean and sample SD (ddof=1)."
        ),
        "posthoc": "Ordinary strategy pool plus additional requests; exploratory."
        if posthoc_paths
        else None,
        "versions": {"rdkit": rdBase.rdkitVersion, "pandas": pd.__version__},
        "code": {p.name: digest(p) for p in Path(__file__).parent.glob("*.py")},
        "tables": {name: digest(output / f"{name}.csv") for name in tables},
    }
    (output / "analysis_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )
    return tables


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--evaluation-set",
        type=Path,
        default=Path("data/evaluation_sets/evaluation_set.csv"),
    )
    parser.add_argument("--results", type=Path, nargs="+", required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--prompts", nargs="+")
    parser.add_argument("--group-by", choices=("prompt", "model"), default="prompt")
    parser.add_argument("--posthoc-results", type=Path, nargs="+", default=[])
    parser.add_argument("--expected-runs", type=int, default=3)
    parser.add_argument("--no-figures", action="store_true")
    args = parser.parse_args()
    analyze(
        args.evaluation_set,
        args.results,
        args.output_dir,
        prompts=args.prompts,
        group_by=args.group_by,
        posthoc_paths=args.posthoc_results,
        expected_runs=args.expected_runs,
        figures=not args.no_figures,
    )


if __name__ == "__main__":
    main()
