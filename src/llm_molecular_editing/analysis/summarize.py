"""Create repeat-aware Exact Match summary tables."""

from __future__ import annotations

import argparse
import gzip
import json
from pathlib import Path
from typing import Any

import pandas as pd

from llm_molecular_editing.prompt_conditions import (
    PROMPT_NAMES,
    canonical_prompt_name,
)

COMPARISON_PROMPT_ORDER = (
    "unguided",
    "objective-guided",
    "general-strategy-guided",
    "property-specific-strategy-guided",
    "general-plus-property-specific-strategy-guided",
    *PROMPT_NAMES,
)

GROUP_COLUMNS = ["run_id", "repeat_index", "property_key", "prompt_name"]
EVALUATION_COLUMNS = [*GROUP_COLUMNS, "evaluation_id"]
GENERATED_CANDIDATE_KEY_COLUMNS = [
    "property_key",
    "evaluation_id",
    "prompt_name",
    "run_id",
    "strategy_id",
    "strategy_index",
]
MAX_CANDIDATE_RANK = 10
OBSOLETE_SUMMARY_FILENAMES = ("generated_smiles_wide.csv",)
PROPERTY_ORDER = ["EGFR", "TK", "STAB", "PERM"]
AUDIT_CANDIDATE_KEY_COLUMNS = [
    "run_id",
    "repeat_index",
    "property_key",
    "prompt_name",
    "evaluation_id",
    "strategy_id",
    "strategy_index",
    "candidate_rank",
]


def _bool_series(series: pd.Series) -> pd.Series:
    """Normalize serialized exact-match values to booleans."""
    if series.dtype == bool:
        return series.fillna(False)
    return series.astype(str).str.strip().str.lower().eq("true")


def load_results(paths: list[Path]) -> pd.DataFrame:
    """Load candidate tables and normalize run, prompt, and boolean fields."""
    frames: list[pd.DataFrame] = []
    for path in paths:
        frame = pd.read_csv(path, low_memory=False, keep_default_na=False)
        if "run_id" not in frame:
            inferred = path.parents[2].name if len(path.parents) >= 3 else path.stem
            frame.insert(0, "run_id", inferred)
        if "repeat_index" not in frame:
            frame["repeat_index"] = 1
        if "prompt_name" in frame:
            frame["prompt_name"] = frame["prompt_name"].map(canonical_prompt_name)
        frame["source_file"] = str(path)
        frames.append(frame)
    if not frames:
        raise ValueError("At least one result file is required")
    rows = pd.concat(frames, ignore_index=True, sort=False)
    required = {
        "run_id",
        "repeat_index",
        "property_key",
        "prompt_name",
        "evaluation_id",
        "exact_match",
    }
    missing = sorted(required - set(rows.columns))
    if missing:
        raise ValueError(f"Result files are missing required columns: {missing}")
    rows["repeat_index"] = pd.to_numeric(rows["repeat_index"], errors="raise").astype(
        int
    )
    rows["exact_match"] = _bool_series(rows["exact_match"])
    return rows


def _key_text(value: Any) -> str:
    """Normalize empty CSV cells and JSON strings for audit joins."""
    return "" if pd.isna(value) else str(value)


def _candidate_key(row: dict[str, Any] | pd.Series) -> tuple[Any, ...]:
    """Return the stable identity shared by a result and audit candidate."""
    return (
        _key_text(row["run_id"]),
        int(row["repeat_index"]),
        _key_text(row["property_key"]),
        canonical_prompt_name(_key_text(row["prompt_name"])),
        _key_text(row["evaluation_id"]),
        _key_text(row["strategy_id"]),
        int(row["strategy_index"]),
        int(row["candidate_rank"]),
    )


def load_research_audits(paths: list[Path]) -> dict[tuple[Any, ...], dict[str, bool]]:
    """Load candidate eligibility from research audit JSONL files."""
    records: dict[tuple[Any, ...], dict[str, bool]] = {}
    for path in paths:
        inferred_run_id = path.parents[2].name if len(path.parents) >= 3 else ""
        opener = gzip.open if path.suffix == ".gz" else open
        with opener(path, "rt", encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, start=1):
                if not line.strip():
                    continue
                try:
                    request = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSONL at {path}:{line_number}") from exc
                request_fields = {
                    "run_id": request.get("run_id") or inferred_run_id,
                    "repeat_index": request["repeat_index"],
                    "property_key": request["property_key"],
                    "prompt_name": request["prompt_name"],
                    "evaluation_id": request["evaluation_id"],
                    "strategy_id": request.get("strategy_id", ""),
                    "strategy_index": request["strategy_index"],
                }
                candidates = request.get("candidates")
                if not isinstance(candidates, list):
                    raise ValueError(
                        f"Audit candidates must be an array at {path}:{line_number}"
                    )
                for candidate in candidates:
                    candidate_fields = {
                        **request_fields,
                        "candidate_rank": candidate["candidate_rank"],
                    }
                    key = _candidate_key(candidate_fields)
                    if key in records:
                        raise ValueError(
                            f"Duplicate research audit candidate key: {key}"
                        )
                    records[key] = {
                        "candidate_source_valid": bool(
                            candidate["candidate_source_valid"]
                        ),
                        "raw_exact_match": bool(candidate["raw_exact_match"]),
                    }
    return records


def apply_research_audits(rows: pd.DataFrame, audit_paths: list[Path]) -> pd.DataFrame:
    """Exclude research candidates invalidated by evaluation-source exposure."""
    if not audit_paths:
        return rows
    audited = rows.copy()
    audited["candidate_source_valid"] = pd.NA
    audit_by_key = load_research_audits(audit_paths)
    research_candidates = audited[
        audited["prompt_name"].map(canonical_prompt_name).eq("research-guided")
        & audited["candidate_rank"].notna()
        & audited["candidate_rank"].astype(str).str.strip().ne("")
    ]
    result_keys: set[tuple[Any, ...]] = set()
    for index, row in research_candidates.iterrows():
        key = _candidate_key(row)
        result_keys.add(key)
        audit = audit_by_key.get(key)
        if audit is None:
            raise ValueError(f"Research result candidate has no audit record: {key}")
        raw_exact_match = bool(_bool_series(pd.Series([row["exact_match"]])).iloc[0])
        if raw_exact_match != audit["raw_exact_match"]:
            raise ValueError(f"Research audit Exact Match disagrees for: {key}")
        valid = audit["candidate_source_valid"]
        audited.at[index, "candidate_source_valid"] = valid
        if not valid:
            audited.at[index, "exact_match"] = False
    unexpected = set(audit_by_key) - result_keys
    if unexpected:
        raise ValueError(
            "Research audit contains candidates absent from results: "
            f"{sorted(unexpected)[:5]}"
        )
    return audited


def summarize(rows: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Calculate repeat-aware Exact Match tables at each reporting level."""
    rows = rows.copy()
    rows["prompt_name"] = rows["prompt_name"].map(canonical_prompt_name)
    # Exact Match is a request-level success: any matching candidate makes the
    # Evaluation ID successful for that run, repeat, property, and prompt.
    evaluation = (
        rows.groupby(EVALUATION_COLUMNS, dropna=False, as_index=False)["exact_match"]
        .any()
        .rename(columns={"exact_match": "success"})
    )
    by_run = (
        evaluation.groupby(GROUP_COLUMNS, dropna=False)["success"]
        .agg(successful="sum", total="size")
        .reset_index()
    )
    by_run["success_rate"] = by_run["successful"] / by_run["total"]
    summary = (
        by_run.groupby(["property_key", "prompt_name"], dropna=False)["success_rate"]
        .agg(
            replicate_count="size",
            mean_success_rate="mean",
            sd_success_rate="std",
            min_success_rate="min",
            max_success_rate="max",
        )
        .reset_index()
    )
    summary["sd_success_rate"] = summary["sd_success_rate"].fillna(0.0)

    frequency = (
        evaluation.groupby(
            ["property_key", "prompt_name", "evaluation_id"],
            dropna=False,
        )["success"]
        .agg(successful_replicates="sum", replicate_count="size")
        .reset_index()
    )
    frequency["success_frequency"] = (
        frequency["successful_replicates"] / frequency["replicate_count"]
    )

    union = (
        evaluation.groupby(
            ["property_key", "prompt_name", "evaluation_id"],
            dropna=False,
            as_index=False,
        )["success"]
        .any()
        .rename(columns={"success": "success_in_any_replicate"})
    )
    return {
        "evaluation_details": evaluation,
        "success_by_replicate": by_run,
        "summary_by_property": summary,
        "success_frequency_by_evaluation": frequency,
        "union_success_by_evaluation": union,
    }


def build_generated_smiles(rows: pd.DataFrame) -> pd.DataFrame:
    """Build a publication table containing one row per generated candidate.

    Candidate text is intentionally preserved verbatim, including duplicates
    and invalid SMILES, because this table records model output rather than a
    chemistry-filtered analysis dataset. Rows without a generated candidate
    are omitted instead of being represented as empty rank placeholders.
    """
    required = {
        *GENERATED_CANDIDATE_KEY_COLUMNS,
        "input_smiles",
        "reference_child_smiles",
        "candidate_rank",
        "candidate_smiles",
    }
    missing = sorted(required - set(rows.columns))
    if missing:
        raise ValueError(
            f"Cannot build generated SMILES table; missing columns: {missing}"
        )

    source = rows.copy()
    for column in ("edit_summary", "editor_rationale"):
        if column not in source:
            source[column] = ""
    source["prompt_name"] = source["prompt_name"].map(canonical_prompt_name)
    has_candidate = source["candidate_smiles"].notna() & source[
        "candidate_smiles"
    ].astype(str).str.strip().ne("")
    source = source.loc[has_candidate].copy()
    if source[GENERATED_CANDIDATE_KEY_COLUMNS].isna().any(axis=None):
        raise ValueError("Generated SMILES table keys must not be missing")

    numeric_rank = pd.to_numeric(source["candidate_rank"], errors="raise")
    integer_rank = numeric_rank.astype(int)
    if not numeric_rank.eq(integer_rank).all():
        raise ValueError("candidate_rank must contain integers")
    if not integer_rank.between(1, MAX_CANDIDATE_RANK).all():
        raise ValueError(f"candidate_rank must be between 1 and {MAX_CANDIDATE_RANK}")
    source["candidate_rank"] = integer_rank

    request_rank_columns = [
        *GENERATED_CANDIDATE_KEY_COLUMNS,
        "candidate_rank",
    ]
    if source.duplicated(request_rank_columns).any():
        raise ValueError(
            "Each generation request must have at most one candidate per rank"
        )

    generated = source.rename(
        columns={
            "prompt_name": "prompt_condition",
            "input_smiles": "ref_parent_smiles",
            "reference_child_smiles": "ref_child_smiles",
        }
    )
    output_columns = [
        "property_key",
        "evaluation_id",
        "prompt_condition",
        "run_id",
        "strategy_id",
        "strategy_index",
        "candidate_rank",
        "ref_parent_smiles",
        "ref_child_smiles",
        "candidate_smiles",
        "edit_summary",
        "editor_rationale",
    ]
    generated["_property_rank"] = (
        generated["property_key"]
        .map({value: index for index, value in enumerate(PROPERTY_ORDER)})
        .fillna(len(PROPERTY_ORDER))
    )
    generated["_prompt_rank"] = (
        generated["prompt_condition"]
        .map(
            {
                value: index
                for index, value in enumerate(dict.fromkeys(COMPARISON_PROMPT_ORDER))
            }
        )
        .fillna(len(COMPARISON_PROMPT_ORDER))
    )
    generated = generated.sort_values(
        [
            "_property_rank",
            "property_key",
            "evaluation_id",
            "_prompt_rank",
            "run_id",
            "strategy_index",
            "candidate_rank",
        ],
        kind="stable",
        ignore_index=True,
    )
    return generated[output_columns]


def write_summaries(
    tables: dict[str, pd.DataFrame],
    output_dir: Path,
    legacy_output_dirs: list[Path] | None = None,
) -> None:
    """Write summary tables and remove copies from the former location."""
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, frame in tables.items():
        frame.to_csv(output_dir / f"{name}.csv", index=False)
        for legacy_output_dir in legacy_output_dirs or []:
            if legacy_output_dir != output_dir:
                legacy_path = legacy_output_dir / f"{name}.csv"
                if legacy_path.is_file():
                    legacy_path.unlink()
    for directory in [output_dir, *(legacy_output_dirs or [])]:
        for filename in OBSOLETE_SUMMARY_FILENAMES:
            obsolete_path = directory / filename
            if obsolete_path.is_file():
                obsolete_path.unlink()
    for legacy_output_dir in legacy_output_dirs or []:
        if legacy_output_dir != output_dir:
            try:
                legacy_output_dir.rmdir()
            except OSError:
                pass


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for repeat-aware table generation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", nargs="+", required=True, type=Path)
    parser.add_argument(
        "--research-audits",
        nargs="*",
        default=[],
        type=Path,
        help=(
            "Candidate-level research_audit.jsonl files; requests exposed to an "
            "excluded evaluation source are removed from Exact Match"
        ),
    )
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument(
        "--legacy-output-dir",
        type=Path,
        action="append",
        default=[],
        help="Remove old copies of the generated tables from this directory",
    )
    return parser.parse_args()


def main() -> None:
    """Generate all summary tables from candidate-level result files."""
    args = parse_args()
    rows = load_results(args.results)
    rows = apply_research_audits(rows, args.research_audits)
    tables = summarize(rows)
    tables["generated_smiles"] = build_generated_smiles(rows)
    write_summaries(tables, args.output_dir, args.legacy_output_dir)
    print(f"Wrote repeat-aware summaries to {args.output_dir}")


if __name__ == "__main__":
    main()
