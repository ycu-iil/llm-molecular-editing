"""Candidate loading and repeat-aware aggregation for publication figures."""

from __future__ import annotations

import pandas as pd

from llm_molecular_editing.analysis.chemistry import diversity


def bools(series: pd.Series) -> pd.Series:
    """Interpret common serialized boolean values."""
    return series.fillna(False).astype(str).str.lower().isin({"true", "1", "yes"})


PROPERTY_ORDER = ["EGFR", "TK", "STAB", "PERM"]
PROMPT_ORDER = [
    "unguided",
    "property-informed",
    "search-assisted",
    "variety-oriented",
    "posthoc_variety_oriented",
]


def ordered_properties(values):
    observed = {str(value) for value in values}
    return [x for x in PROPERTY_ORDER if x in observed] + sorted(
        observed - set(PROPERTY_ORDER)
    )


def build_figure_data(
    evaluation: pd.DataFrame,
    rows: pd.DataFrame,
    prompt_order: list[str] | None = None,
) -> dict:
    """Build run-level and across-run tables consumed by all figures."""
    rows = rows.copy()
    if "run_id" not in rows:
        rows["run_id"] = "run"
    rows["run_id"] = rows["run_id"].astype(str)
    run_ids = sorted(set(rows["run_id"]))
    prompt_order = prompt_order or PROMPT_ORDER
    prompts = [prompt for prompt in prompt_order if prompt in set(rows.prompt_name)]
    prompts += sorted(set(rows.prompt_name) - set(prompts))

    if "property_key" in rows:
        observed_pairs = rows[["property_key", "evaluation_id"]].drop_duplicates()
        universe = observed_pairs[
            observed_pairs.evaluation_id.isin(set(evaluation.evaluation_id))
        ].copy()
    else:
        universe = evaluation[["evaluation_id"]].drop_duplicates().copy()
        universe["property_key"] = universe.evaluation_id.str.split("-").str[0]

    property_rank = {
        value: index
        for index, value in enumerate(ordered_properties(universe["property_key"]))
    }
    universe["_property_rank"] = universe["property_key"].map(property_rank)
    universe = (
        universe.sort_values(["_property_rank", "evaluation_id"], kind="stable")
        .drop(columns="_property_rank")
        .reset_index(drop=True)
    )

    success_by_evaluation = (
        rows.groupby(
            ["run_id", "property_key", "evaluation_id", "prompt_name"],
            as_index=False,
        )["exact_bool"]
        .any()
        .rename(columns={"exact_bool": "success"})
    )
    observed_conditions = rows[
        ["run_id", "property_key", "prompt_name"]
    ].drop_duplicates()
    complete = observed_conditions.merge(universe, how="inner", on="property_key")[
        ["run_id", "property_key", "evaluation_id", "prompt_name"]
    ].reset_index(drop=True)
    success_by_evaluation = complete.merge(
        success_by_evaluation,
        how="left",
        on=["run_id", "property_key", "evaluation_id", "prompt_name"],
    )
    success_by_evaluation["success"] = success_by_evaluation["success"].fillna(False)
    exact_by_run = success_by_evaluation.groupby(
        ["run_id", "property_key", "prompt_name"], as_index=False
    )["success"].agg(successful="sum", total="size")
    exact_by_run["success_rate"] = exact_by_run["successful"] / exact_by_run["total"]
    exact_summary = exact_by_run.groupby(
        ["property_key", "prompt_name"], as_index=False
    )["success_rate"].agg(
        run_count="size",
        mean_success_rate="mean",
        sd_success_rate="std",
        min_success_rate="min",
        max_success_rate="max",
    )
    exact_summary["sd_success_rate"] = exact_summary["sd_success_rate"].fillna(0.0)
    exact_summary["_property_rank"] = exact_summary["property_key"].map(property_rank)
    exact_summary["_prompt_rank"] = exact_summary["prompt_name"].map(
        {value: index for index, value in enumerate(prompts)}
    )
    exact_summary = (
        exact_summary.sort_values(
            ["_property_rank", "_prompt_rank"],
            kind="stable",
        )
        .drop(columns=["_property_rank", "_prompt_rank"])
        .reset_index(drop=True)
    )

    union_success = (
        success_by_evaluation.groupby(["property_key", "evaluation_id", "prompt_name"])[
            "success"
        ]
        .any()
        .unstack(fill_value=False)
        .reindex(
            index=pd.MultiIndex.from_frame(universe[["property_key", "evaluation_id"]]),
            columns=prompts,
            fill_value=False,
        )
    )
    union_success_by_evaluation = (
        success_by_evaluation.groupby(
            ["property_key", "evaluation_id", "prompt_name"],
            as_index=False,
        )["success"]
        .any()
        .rename(columns={"success": "success_in_any_run"})
    )
    union_summary = union_success_by_evaluation.groupby(
        ["property_key", "prompt_name"], as_index=False
    )["success_in_any_run"].agg(successful="sum", total="size")
    union_summary["success_rate"] = union_summary["successful"] / union_summary["total"]
    prompt_rank = {value: index for index, value in enumerate(prompts)}
    for frame in (union_success_by_evaluation, union_summary):
        frame["_property_rank"] = frame["property_key"].map(property_rank)
        frame["_prompt_rank"] = frame["prompt_name"].map(prompt_rank)
        frame.sort_values(
            ["_property_rank", "_prompt_rank"],
            kind="stable",
            inplace=True,
        )
        frame.drop(columns=["_property_rank", "_prompt_rank"], inplace=True)
        frame.reset_index(drop=True, inplace=True)

    # Level 1: one metric value per run × property × Evaluation ID × prompt.
    diversity_rows = []
    candidate_rows = rows[rows.has_candidate].copy()
    for (run_id, prop, evaluation_id, prompt), group in candidate_rows.groupby(
        ["run_id", "property_key", "evaluation_id", "prompt_name"]
    ):
        supplied, valid, unique, unique_rate, score = diversity(group.candidate_smiles)
        diversity_rows.append(
            {
                "run_id": run_id,
                "property_key": prop,
                "evaluation_id": evaluation_id,
                "prompt_name": prompt,
                "supplied_candidate_count": supplied,
                "valid_candidate_count": valid,
                "unique_count": unique,
                "unique_rate": unique_rate,
                "diversity_score": score,
            }
        )
    diversity_columns = [
        "run_id",
        "property_key",
        "evaluation_id",
        "prompt_name",
        "supplied_candidate_count",
        "valid_candidate_count",
        "unique_count",
        "unique_rate",
        "diversity_score",
    ]
    diversity_frame = pd.DataFrame(diversity_rows, columns=diversity_columns)
    diversity_frame = complete.merge(
        diversity_frame,
        how="left",
        on=["run_id", "property_key", "evaluation_id", "prompt_name"],
    ).fillna(0)
    # Level 2: within each run, mean and sample SD across Evaluation IDs.
    diversity_by_run = diversity_frame.groupby(
        ["run_id", "property_key", "prompt_name"], as_index=False
    ).agg(
        evaluation_count=("evaluation_id", "size"),
        supplied_candidates=("supplied_candidate_count", "sum"),
        valid_candidates=("valid_candidate_count", "sum"),
        mean_unique_rate=("unique_rate", "mean"),
        sd_unique_rate=("unique_rate", "std"),
        mean_diversity_score=("diversity_score", "mean"),
        sd_diversity_score=("diversity_score", "std"),
    )
    diversity_by_run[["sd_unique_rate", "sd_diversity_score"]] = diversity_by_run[
        ["sd_unique_rate", "sd_diversity_score"]
    ].fillna(0.0)
    # Level 3: for each Evaluation ID, mean and sample SD across runs.
    diversity_by_evaluation = diversity_frame.groupby(
        ["property_key", "evaluation_id", "prompt_name"], as_index=False
    ).agg(
        run_count=("run_id", "size"),
        mean_unique_rate=("unique_rate", "mean"),
        sd_unique_rate=("unique_rate", "std"),
        mean_diversity_score=("diversity_score", "mean"),
        sd_diversity_score=("diversity_score", "std"),
    )
    diversity_by_evaluation[["sd_unique_rate", "sd_diversity_score"]] = (
        diversity_by_evaluation[["sd_unique_rate", "sd_diversity_score"]].fillna(0.0)
    )
    # Level 4: mean and sample SD across the run-level property means.
    diversity_summary = diversity_by_run.groupby(
        ["property_key", "prompt_name"], as_index=False
    ).agg(
        run_count=("run_id", "size"),
        mean_unique_rate=("mean_unique_rate", "mean"),
        sd_unique_rate=("mean_unique_rate", "std"),
        mean_diversity_score=("mean_diversity_score", "mean"),
        sd_diversity_score=("mean_diversity_score", "std"),
    )
    diversity_summary[["sd_unique_rate", "sd_diversity_score"]] = diversity_summary[
        ["sd_unique_rate", "sd_diversity_score"]
    ].fillna(0.0)

    return {
        "run_ids": run_ids,
        "prompts": prompts,
        "universe": universe,
        "property_rank": property_rank,
        "success": union_success,
        "union_success_by_evaluation": union_success_by_evaluation,
        "union_summary": union_summary,
        "success_by_evaluation": success_by_evaluation,
        "exact_by_run": exact_by_run,
        "exact_summary": exact_summary,
        "diversity": diversity_frame,
        "diversity_by_run": diversity_by_run,
        "diversity_by_evaluation": diversity_by_evaluation,
        "diversity_summary": diversity_summary,
    }
