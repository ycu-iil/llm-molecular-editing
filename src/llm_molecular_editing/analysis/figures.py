"""Portable plots of the recomputed tables; no manuscript layout dependencies."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from llm_molecular_editing.analysis.metrics import ordered_properties
from llm_molecular_editing.analysis.quality import CATEGORIES

LABELS = {
    "unguided": "Unguided editing",
    "property-informed": "Property-informed editing",
    "search-assisted": "Search-assisted editing",
    "variety-oriented": "Variety-oriented editing",
    "posthoc_variety_oriented": "Posthoc variety-oriented",
    "gpt-5.2": "GPT-5.2",
    "gpt-5.4": "GPT-5.4",
    "gpt-5.5": "GPT-5.5",
    "gpt-5.6-luna": "GPT-5.6 Luna",
    "gpt-6-luna": "GPT-6 Luna",
    "gpt-6-sol": "GPT-6 Sol",
    "gpt-6.1-sol": "GPT-6.1 Sol",
    "gpt-6.2-sol": "GPT-6.2 Sol",
    "claude-sonnet-5": "Claude Sonnet 5",
    "gemini-3.5-flash-lite": "Gemini 3.5 Flash-Lite",
}
COLORS = [
    "#9CA3AF",
    "#4C78A8",
    "#E69F00",
    "#B279A2",
    "#59A14F",
    "#D97757",
    "#4285F4",
    "#008C91",
    "#8C563B",
    "#7045A0",
]
CATEGORY_COLORS = [
    "#332288",
    "#DDCC77",
    "#CC6677",
    "#AA4499",
    "#44AA99",
    "#88CCEE",
    "#999933",
]


def save(fig, stem):
    fig.tight_layout()
    for extension in ("pdf", "png"):
        fig.savefig(stem.with_suffix("." + extension), dpi=180, bbox_inches="tight")
    plt.close(fig)


def barplot(frame, value, error, label, stem, *, rate=True):
    props = ordered_properties(frame.property_key)
    conditions = list(dict.fromkeys(frame.prompt_name))
    x = np.arange(len(props))
    width = 0.8 / len(conditions)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    for i, prompt in enumerate(conditions):
        selected = (
            frame.loc[frame.prompt_name.eq(prompt)]
            .set_index("property_key")
            .reindex(props)
        )
        y = selected[value].to_numpy(dtype=float)
        sd = selected[error].to_numpy(dtype=float) if error else None
        ax.bar(
            x + (i - (len(conditions) - 1) / 2) * width,
            y,
            width,
            yerr=sd,
            capsize=2,
            label=LABELS.get(prompt, prompt),
            color=COLORS[i % len(COLORS)],
        )
    ax.set_xticks(x, props)
    ax.set_ylabel(label)
    ax.set_ylim(bottom=0)
    if rate:
        ax.set_ylim(top=max(1.0, ax.get_ylim()[1]))
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper left", bbox_to_anchor=(1, 1), frameon=False)
    save(fig, stem)


def plot_tables(tables, destination):
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=True)
    metrics = (
        (
            "exact_summary",
            "mean_success_rate",
            "sd_success_rate",
            "Exact recovery rate",
            "exact_match",
            True,
        ),
        (
            "union_summary",
            "success_rate",
            None,
            "Exact recovery rate (run union)",
            "exact_match_union",
            True,
        ),
        (
            "diversity_summary",
            "mean_diversity_score",
            "sd_diversity_score",
            "Structural diversity",
            "structural_diversity",
            True,
        ),
        (
            "diversity_summary",
            "mean_unique_rate",
            "sd_unique_rate",
            "Unique rate",
            "unique_rate",
            True,
        ),
        (
            "validity_summary",
            "mean_valid_rate",
            "sd_valid_rate",
            "Valid candidate rate",
            "valid_rate",
            True,
        ),
        (
            "request_candidate_counts_summary",
            "mean_candidate_count",
            "sd_candidate_count",
            "Candidates per request",
            "candidates_per_request",
            False,
        ),
        (
            "request_candidate_counts_summary",
            "mean_valid_candidate_count",
            "sd_valid_candidate_count",
            "Valid candidates per request",
            "valid_candidates_per_request",
            False,
        ),
    )
    for table, value, error, label, stem, rate in metrics:
        barplot(tables[table], value, error, label, destination / stem, rate=rate)
    invalid = tables["invalid_categories_summary"]
    for prop in ordered_properties(invalid.property_key):
        frame = invalid.loc[invalid.property_key.eq(prop)]
        conditions = list(dict.fromkeys(frame.prompt_name))
        fig, ax = plt.subplots(figsize=(8, 4.8))
        bottom = np.zeros(len(conditions))
        for category, color in zip(CATEGORIES, CATEGORY_COLORS):
            values = (
                frame.loc[frame.error_category.eq(category)]
                .set_index("prompt_name")
                .reindex(conditions)
                .mean_rate.to_numpy()
            )
            ax.barh(
                np.arange(len(conditions)),
                values,
                left=bottom,
                label=category.replace("_", " "),
                color=color,
            )
            bottom += values
        validity = tables["validity_summary"]
        sd = (
            validity.loc[validity.property_key.eq(prop)]
            .set_index("prompt_name")
            .reindex(conditions)
            .sd_valid_rate
        )
        ax.errorbar(
            bottom,
            np.arange(len(conditions)),
            xerr=sd,
            fmt="none",
            color="black",
            capsize=2,
        )
        ax.set_yticks(
            np.arange(len(conditions)), [LABELS.get(x, x) for x in conditions]
        )
        ax.set_xlabel("Invalid candidates / supplied candidates")
        ax.set_title(prop)
        ax.set_xlim(left=0)
        ax.legend(loc="upper left", bbox_to_anchor=(1, 1), frameon=False)
        save(fig, destination / f"invalid_breakdown_{prop}")
