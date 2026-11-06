"""Candidate-weighted validity and distinct-generation-request counts."""

from __future__ import annotations

import io
import logging
import re
from contextlib import contextmanager
from functools import lru_cache

import pandas as pd
from rdkit import Chem, RDLogger, rdBase

CATEGORIES = (
    "kekulization",
    "nonring_aromatic",
    "valence",
    "ring_syntax",
    "other_syntax",
    "placeholder",
    "other_sanitization",
)


@contextmanager
def invalid_classifier():
    """Classify the first RDKit parse/sanitization failure, as in the paper."""
    stream = io.StringIO()
    logger = logging.getLogger("rdkit")
    handler = logging.StreamHandler(stream)
    old_handlers, old_propagate = logger.handlers[:], logger.propagate
    logger.handlers, logger.propagate = [handler], False
    rdBase.LogToPythonLogger()
    RDLogger.EnableLog("rdApp.error")

    @lru_cache(maxsize=None)
    def classify(smiles):
        stream.seek(0)
        stream.truncate(0)
        molecule = Chem.MolFromSmiles(smiles, sanitize=False)
        if molecule is None:
            if smiles.strip().lower() in {"n/a", "na", "none", "null", "nan", "..."}:
                return "placeholder"
            if re.search(
                r"unclosed ring|ring closure|ring bond|ring opening",
                stream.getvalue(),
                re.I,
            ):
                return "ring_syntax"
            return "other_syntax"
        flag = Chem.SanitizeMol(Chem.Mol(molecule), catchErrors=True)
        message = stream.getvalue().lower()
        if flag == Chem.SanitizeFlags.SANITIZE_NONE:
            raise ValueError(f"Expected an invalid candidate: {smiles}")
        if flag == Chem.SanitizeFlags.SANITIZE_PROPERTIES:
            return "valence"
        if "non-ring atom" in message and "aromatic" in message:
            return "nonring_aromatic"
        if flag == Chem.SanitizeFlags.SANITIZE_KEKULIZE:
            return "kekulization"
        return "other_sanitization"

    try:
        yield classify
    finally:
        logger.handlers, logger.propagate = old_handlers, old_propagate
        handler.close()
        rdBase.LogToCppStreams()
        RDLogger.DisableLog("rdApp.error")


def summarize(frame, values, totals=(), extra=()):
    """Mean and sample SD of run-level values; preserve NaN for undefined rates."""
    keys = ["property_key", "prompt_name", *extra]
    aggregations = {"run_count": ("run_id", "size")}
    aggregations.update({column: (column, "sum") for column in totals})
    for column, (mean, sd) in values.items():
        aggregations[mean] = (column, "mean")
        aggregations[sd] = (column, "std")
    result = frame.groupby(keys, as_index=False).agg(**aggregations)
    for column, (mean, sd) in values.items():
        result.loc[result.run_count.eq(1), sd] = 0.0
        observed = frame.groupby(keys, as_index=False)[column].count()
        incomplete = observed[column].to_numpy() != result.run_count.to_numpy()
        result.loc[incomplete, [mean, sd]] = float("nan")
    return result


def quality_tables(rows):
    keys = ["run_id", "property_key", "prompt_name"]
    candidates = rows.loc[rows.has_candidate].copy()
    candidates["valid"] = candidates.canonical_candidate_smiles.ne("")
    with invalid_classifier() as classify:
        bad = candidates.loc[~candidates.valid, "candidate_smiles"].unique()
        categories = {smiles: classify(smiles) for smiles in bad}
    candidates["error_category"] = candidates.candidate_smiles.map(categories).fillna(
        ""
    )
    # Validity retains every scoring observation, including EGFR-to-TK reuse.
    pooled = candidates.assign(property_key="ALL")
    expanded = pd.concat([candidates, pooled], ignore_index=True)
    groups = pd.concat(
        [rows[keys], rows[keys].assign(property_key="ALL")]
    ).drop_duplicates()
    counts = expanded.groupby(keys, as_index=False).agg(
        supplied=("valid", "size"), valid=("valid", "sum")
    )
    counts = groups.merge(counts, how="left", on=keys).fillna(0)
    counts["invalid"] = counts.supplied - counts.valid
    counts["valid_rate"] = counts.valid / counts.supplied.replace(0, float("nan"))
    invalid = (
        expanded.loc[~expanded.valid]
        .groupby([*keys, "error_category"], as_index=False)
        .size()
        .rename(columns={"size": "count"})
    )
    category_grid = counts.merge(
        pd.DataFrame({"error_category": CATEGORIES}), how="cross"
    )
    invalid = category_grid.merge(invalid, on=[*keys, "error_category"], how="left")
    invalid["count"] = invalid["count"].fillna(0)
    invalid["rate"] = invalid["count"] / invalid.supplied.replace(0, float("nan"))

    # A shared generation request is counted once overall, and once per property.
    identity = ["run_id", "prompt_name", "_request_id"]
    supplied = rows.loc[rows.has_candidate]
    rank_keys = [*identity, "candidate_rank"]
    if supplied.groupby(rank_keys).candidate_smiles.nunique().gt(1).any():
        raise ValueError("Shared request/rank has inconsistent candidate strings")
    ranks = supplied.drop_duplicates(rank_keys)
    rank_counts = ranks.groupby(identity, as_index=False).agg(
        candidate_count=("candidate_smiles", "size"),
        valid_candidate_count=("canonical_candidate_smiles", lambda x: x.ne("").sum()),
    )
    requests = rows[[*identity, "property_key"]].drop_duplicates()
    overall = requests.assign(property_key="ALL").drop_duplicates()
    requests = pd.concat([requests, overall]).merge(
        rank_counts, how="left", on=identity
    )
    requests[["candidate_count", "valid_candidate_count"]] = requests[
        ["candidate_count", "valid_candidate_count"]
    ].fillna(0)
    by_request = requests.groupby(keys, as_index=False).agg(
        request_count=("_request_id", "size"),
        candidate_count=("candidate_count", "sum"),
        valid_candidate_count=("valid_candidate_count", "sum"),
    )
    by_request["mean_candidate_count"] = (
        by_request.candidate_count / by_request.request_count
    )
    by_request["mean_valid_candidate_count"] = (
        by_request.valid_candidate_count / by_request.request_count
    )
    return {
        "validity_by_run": counts,
        "validity_summary": summarize(
            counts,
            {"valid_rate": ("mean_valid_rate", "sd_valid_rate")},
            ("supplied", "valid", "invalid"),
        ),
        "invalid_categories_by_run": invalid,
        "invalid_categories_summary": summarize(
            invalid,
            {"rate": ("mean_rate", "sd_rate")},
            ("count", "supplied", "invalid"),
            ("error_category",),
        ),
        "request_candidate_counts_by_run": by_request,
        "request_candidate_counts_summary": summarize(
            by_request,
            {
                "mean_candidate_count": ("mean_candidate_count", "sd_candidate_count"),
                "mean_valid_candidate_count": (
                    "mean_valid_candidate_count",
                    "sd_valid_candidate_count",
                ),
            },
            ("request_count", "candidate_count", "valid_candidate_count"),
        ),
    }
