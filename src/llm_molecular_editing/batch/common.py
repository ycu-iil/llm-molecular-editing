"""Shared helpers for the public Batch workflow."""

from __future__ import annotations

import csv
import json
import os
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from rdkit import Chem, RDLogger

CSV_FIELDS = [
    "status",
    "evaluation_id",
    "repeat_index",
    "repeat_total",
    "prompt_name",
    "candidate_rank",
    "property_key",
    "property_name",
    "target_property_for_prompt",
    "strategy_id",
    "strategy_name",
    "strategy_index",
    "strategy_total",
    "input_smiles",
    "canonical_input_smiles",
    "reference_child_smiles",
    "candidate_smiles",
    "exact_match",
    "source_exposure_detected",
    "source_exclusion_reason",
    "candidate_source_valid",
    "eligible_exact_match",
    "edit_summary",
    "editor_rationale",
    "input_tokens",
    "output_tokens",
    "model",
    "error",
]


def read_json(path: Path) -> dict[str, Any]:
    """Read a UTF-8 JSON object from disk."""
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def write_json(path: Path, value: Any) -> None:
    """Write indented UTF-8 JSON, creating parent directories as needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    """Read JSON Lines records; treat a missing optional file as empty."""
    if not path.exists():
        return []
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSONL at {path}:{line_number}") from exc
    return rows


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    """Write records in JSON Lines format without escaping Unicode."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    """Write candidate rows using the stable public result schema."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_api_key(environment_variable: str) -> str:
    """Return a configured API key or fail before performing network work."""
    value = os.environ.get(environment_variable, "").strip()
    if not value:
        raise RuntimeError(
            f"Set {environment_variable} before submit, status, or collect"
        )
    return value


def sdk_object_to_dict(value: Any) -> dict[str, Any]:
    """Convert a supported provider SDK model to plain JSON-compatible data."""
    if hasattr(value, "model_dump"):
        return value.model_dump(mode="json")
    if isinstance(value, dict):
        return value
    raise TypeError(f"Cannot serialize SDK object: {type(value).__name__}")


def extract_response_output_text(response_body: dict[str, Any]) -> str:
    """Extract structured-output text across supported Responses API shapes."""
    direct = response_body.get("output_text")
    if isinstance(direct, str) and direct.strip():
        return direct.strip()
    parts: list[str] = []
    for output_item in response_body.get("output", []):
        if not isinstance(output_item, dict):
            continue
        for content_item in output_item.get("content", []):
            if (
                isinstance(content_item, dict)
                and content_item.get("type") == "output_text"
            ):
                text = content_item.get("text")
                if isinstance(text, str):
                    parts.append(text)
    return "\n".join(parts).strip()


def canonicalize_smiles(smiles: str) -> str:
    """Return isomeric canonical SMILES, raising on invalid input."""
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"Invalid SMILES: {smiles}")
    return Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)


def canonicalize_smiles_for_match(smiles: str) -> str:
    """Return canonical SMILES for comparison, or empty text when invalid."""
    if not smiles:
        return ""
    RDLogger.DisableLog("rdApp.error")
    try:
        mol = Chem.MolFromSmiles(smiles)
    finally:
        RDLogger.EnableLog("rdApp.error")
    if mol is None:
        return ""
    return Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)


def is_exact_match(candidate: str, reference_canonical: str) -> bool:
    """Compare a candidate with an already-canonicalized reference structure."""
    return bool(
        candidate
        and reference_canonical
        and canonicalize_smiles_for_match(candidate) == reference_canonical
    )


def no_candidate_status(input_tokens: Any, output_tokens: Any) -> tuple[str, str]:
    """Distinguish a valid empty answer from a missing model response."""
    try:
        total = float(input_tokens or 0) + float(output_tokens or 0)
    except (TypeError, ValueError):
        total = 0
    if total == 0:
        return (
            "error_no_model_response",
            "No candidates and zero API tokens; no model response was recorded.",
        )
    return "ok_no_candidates", ""
