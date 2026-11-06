"""Build provider-independent molecular-editing evaluation tasks."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import pandas as pd

from llm_molecular_editing.batch.common import (
    canonicalize_smiles,
    canonicalize_smiles_for_match,
)
from llm_molecular_editing.config import ExperimentConfig
from llm_molecular_editing.prompt_conditions import PROMPT_NAMES
from llm_molecular_editing.prompting import (
    EditorPromptTemplate,
    load_editor_prompt_templates,
)
from llm_molecular_editing.source_identity import (
    format_excluded_source_identifiers,
    load_source_identity_registry,
    normalize_doi,
)


def _load_json(path: Path) -> dict[str, Any]:
    """Load a strategy-library JSON object."""
    with path.open(encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object: {path}")
    return value


def _strategy_ids(library: dict[str, Any]) -> list[str]:
    """Return non-empty strategy IDs in their library order."""
    return [
        strategy_id
        for strategy in library.get("strategies", [])
        if (strategy_id := str(strategy.get("strategy_id") or "").strip())
    ]


def _strategy_selection(
    library: dict[str, Any],
    strategy_id: str,
    property_name: str,
    prompt_target_property: str,
    index: int,
    total: int,
    evaluation_id: str,
    explicitly_assigned: bool = False,
) -> dict[str, Any]:
    """Build prompt context for one strategy-guided request."""
    strategies = {
        str(item.get("strategy_id") or "").strip(): item
        for item in library.get("strategies", [])
        if str(item.get("strategy_id") or "").strip()
    }
    strategy = strategies[strategy_id]
    rationale = (
        f"Explicit strategy assignment for {evaluation_id}; "
        f"strategy {index} of {total}."
        if explicitly_assigned
        else (
            f"All-strategies evaluation for {evaluation_id}; "
            f"strategy {index} of {total}."
        )
    )
    return {
        "strategy_id": strategy_id,
        "strategy_name": strategy.get("strategy_name", ""),
        "priority": 1.0,
        "rationale": rationale,
        "expected_objective_changes": strategy.get(
            "expected_directional_changes", strategy.get("expected_effect", [])
        ),
        "expert_property": property_name,
        "target_property": prompt_target_property,
        "strategy_source_property": (
            strategy.get("target_property") or library.get("target_property", "")
        ),
        "strategy": strategy,
    }


def _empty_selection(
    evaluation_id: str,
    property_name: str,
    prompt_target_property: str,
    index: int,
    total: int,
) -> dict[str, Any]:
    """Build placeholder context for a request that does not expose strategy."""
    return {
        "strategy_id": f"NO_STRATEGY_{index:03d}",
        "strategy_name": "",
        "priority": "",
        "rationale": (
            f"No-strategy baseline for {evaluation_id}; call {index} of {total}."
        ),
        "expected_objective_changes": [],
        "expert_property": property_name,
        "target_property": prompt_target_property,
        "strategy_source_property": "",
        "strategy": {},
    }


def _result_base(
    row: dict[str, Any],
    prompt_name: str,
    property_key: str,
    property_name: str,
    target_property: str,
    selection: dict[str, Any],
    strategy_index: int,
    strategy_total: int,
    repeat_index: int,
    repeat_total: int,
) -> dict[str, Any]:
    """Create provider-independent metadata for one generation task."""
    parent = str(row.get("parent_smiles") or "").strip()
    child = str(row.get("child_smiles") or "").strip()
    return {
        "evaluation_id": str(row["evaluation_id"]),
        "repeat_index": repeat_index,
        "repeat_total": repeat_total,
        "prompt_name": prompt_name,
        "property_key": property_key,
        "property_name": property_name,
        "target_property_for_prompt": target_property,
        "strategy_id": str(selection["strategy_id"]),
        "strategy_name": str(selection.get("strategy_name") or ""),
        "strategy_index": strategy_index,
        "strategy_total": strategy_total,
        "input_smiles": parent,
        "canonical_input_smiles": canonicalize_smiles(parent),
        "reference_child_smiles": child,
        "reference_child_canonical_smiles": canonicalize_smiles_for_match(child),
    }


def fingerprint_tasks(tasks: list[dict[str, Any]]) -> str:
    """Return a stable SHA-256 for provider-independent task content."""
    encoded = json.dumps(
        tasks,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def build_tasks(
    config: ExperimentConfig,
    property_key: str,
    prompt_names: tuple[str, ...] | None = None,
    evaluation_ids: tuple[str, ...] | None = None,
    strategy_ids: tuple[str, ...] | None = None,
    strategy_ids_by_evaluation: dict[str, tuple[str, ...]] | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Build deterministic tasks and metadata without an API request format."""
    if property_key not in config.properties:
        raise ValueError(
            f"Unknown property {property_key!r}; available={sorted(config.properties)}"
        )
    property_config = config.properties[property_key]
    prompt_names = prompt_names or config.prompt_conditions
    unknown_conditions = [name for name in prompt_names if name not in PROMPT_NAMES]
    if unknown_conditions:
        raise ValueError(f"Unknown prompt conditions: {unknown_conditions}")
    templates = load_editor_prompt_templates(config.prompt_config)
    unknown = [name for name in prompt_names if name not in templates]
    if unknown:
        raise ValueError(f"Prompt templates not found: {unknown}")

    mapping = pd.read_csv(config.evaluation_set, encoding="utf-8-sig").fillna("")
    prefix = f"{property_config.evaluation_prefix}-"
    mapping = mapping[mapping["evaluation_id"].astype(str).str.startswith(prefix)]
    if mapping.empty:
        raise ValueError(f"No evaluation rows found with prefix {prefix!r}")
    if evaluation_ids is not None:
        if not evaluation_ids:
            raise ValueError("evaluation_ids must not be empty")
        if len(set(evaluation_ids)) != len(evaluation_ids):
            raise ValueError("evaluation_ids must not contain duplicates")
        rows_by_id = {
            str(row["evaluation_id"]): row for row in mapping.to_dict("records")
        }
        missing = [item for item in evaluation_ids if item not in rows_by_id]
        if missing:
            raise ValueError(
                f"Evaluation IDs are not available for {property_key}: {missing}"
            )
        mapping_records = [rows_by_id[item] for item in evaluation_ids]
    else:
        mapping_records = mapping.to_dict("records")

    source_registry: dict[str, dict[str, Any]] = {}
    if (
        "research-guided" in prompt_names
        and config.research_source_registry is not None
    ):
        source_registry = load_source_identity_registry(config.research_source_registry)

    library = _load_json(property_config.strategy_library)
    property_name = str(library.get("target_property") or "").strip()
    available_strategy_ids = _strategy_ids(library)
    if not property_name or not available_strategy_ids:
        raise ValueError(
            f"Invalid strategy library: {property_config.strategy_library}"
        )
    if strategy_ids_by_evaluation is not None:
        if strategy_ids is not None:
            raise ValueError(
                "strategy_ids cannot be combined with strategy_ids_by_evaluation"
            )
        if evaluation_ids is None:
            raise ValueError(
                "strategy_ids_by_evaluation requires explicit evaluation_ids"
            )
        assignment_ids = set(strategy_ids_by_evaluation)
        evaluation_id_set = set(evaluation_ids)
        if assignment_ids != evaluation_id_set:
            missing = sorted(evaluation_id_set - assignment_ids)
            extra = sorted(assignment_ids - evaluation_id_set)
            raise ValueError(
                "Strategy assignments must match evaluation_ids exactly: "
                f"missing={missing}, extra={extra}"
            )
        selected_strategy_ids = list(
            dict.fromkeys(
                strategy_id
                for evaluation_id in evaluation_ids
                for strategy_id in strategy_ids_by_evaluation[evaluation_id]
            )
        )
        if not selected_strategy_ids:
            raise ValueError("Strategy assignments must not be empty")
        missing = [
            item for item in selected_strategy_ids if item not in available_strategy_ids
        ]
        if missing:
            raise ValueError(
                f"Strategy IDs are not available for {property_key}: {missing}"
            )
    elif strategy_ids is not None:
        if not strategy_ids:
            raise ValueError("strategy_ids must not be empty")
        if len(set(strategy_ids)) != len(strategy_ids):
            raise ValueError("strategy_ids must not contain duplicates")
        missing = [item for item in strategy_ids if item not in available_strategy_ids]
        if missing:
            raise ValueError(
                f"Strategy IDs are not available for {property_key}: {missing}"
            )
        selected_strategy_ids = list(strategy_ids)
    else:
        selected_strategy_ids = available_strategy_ids

    tasks: list[dict[str, Any]] = []
    request_index = 0
    for row in mapping_records:
        evaluation_id = str(row["evaluation_id"])
        evaluation_strategy_ids = (
            list(strategy_ids_by_evaluation[evaluation_id])
            if strategy_ids_by_evaluation is not None
            else selected_strategy_ids
        )
        strategy_total = len(evaluation_strategy_ids)
        excluded_source_doi = str(row.get("source_doi") or "").strip()
        if "research-guided" in prompt_names and not excluded_source_doi:
            raise ValueError(
                f"Evaluation row {evaluation_id} has no source_doi required for "
                "research-guided source exclusion"
            )
        excluded_source_identity = (
            source_registry.get(normalize_doi(excluded_source_doi))
            if source_registry
            else {
                "doi": normalize_doi(excluded_source_doi),
                "evaluation_ids": [evaluation_id],
            }
        )
        if "research-guided" in prompt_names:
            if excluded_source_identity is None:
                raise ValueError(
                    f"Evaluation row {evaluation_id} has no source identity for "
                    f"{excluded_source_doi}"
                )
            registered_evaluation_ids = {
                str(value)
                for value in excluded_source_identity.get("evaluation_ids", [])
            }
            if evaluation_id not in registered_evaluation_ids:
                raise ValueError(
                    f"Source identity {excluded_source_doi} does not include "
                    f"{evaluation_id}"
                )
        canonical_input = canonicalize_smiles(str(row["parent_smiles"]))
        path_context = [
            {
                "key": canonical_input,
                "smiles": canonical_input,
                "reward": None,
                "objectives": {},
                "is_filtered": False,
                "action": None,
            }
        ]
        for repeat_index in range(1, config.repeats + 1):
            for prompt_name in prompt_names:
                for strategy_index, strategy_id in enumerate(
                    evaluation_strategy_ids, start=1
                ):
                    if prompt_name == "strategy-guided":
                        selection = _strategy_selection(
                            library,
                            strategy_id,
                            property_name,
                            property_config.prompt_target_property,
                            strategy_index,
                            strategy_total,
                            evaluation_id,
                            explicitly_assigned=(
                                strategy_ids_by_evaluation is not None
                            ),
                        )
                    else:
                        selection = _empty_selection(
                            evaluation_id,
                            property_name,
                            property_config.prompt_target_property,
                            strategy_index,
                            strategy_total,
                        )
                    instructions, input_text = templates[prompt_name].render(
                        current_smiles=canonical_input,
                        target_property=property_config.prompt_target_property,
                        max_candidates=config.max_candidates,
                        path_context=json.dumps(path_context, ensure_ascii=False),
                        strategy=json.dumps(selection, ensure_ascii=False),
                        excluded_source_doi=excluded_source_doi,
                        excluded_source_identifiers=(
                            format_excluded_source_identifiers(
                                excluded_source_identity
                            )
                            if prompt_name == "research-guided"
                            else ""
                        ),
                    )
                    request_index += 1
                    task = {
                        "custom_id": f"req-{request_index:06d}",
                        "result_base": _result_base(
                            row,
                            prompt_name,
                            property_key,
                            property_name,
                            property_config.prompt_target_property,
                            selection,
                            strategy_index,
                            strategy_total,
                            repeat_index,
                            config.repeats,
                        ),
                        "rendered_instructions": instructions,
                        "rendered_input": input_text,
                        "rendered_prompt": EditorPromptTemplate(
                            instructions, input_text
                        ).as_legacy_prompt(),
                    }
                    if prompt_name == "research-guided":
                        task["research_audit_context"] = {
                            "excluded_source_doi": excluded_source_doi,
                            "excluded_source_identity": excluded_source_identity,
                        }
                    tasks.append(task)

    metadata = {
        "property_key": property_key,
        "property_name": property_name,
        "prompt_target_property": property_config.prompt_target_property,
        "strategy_total": len(selected_strategy_ids),
        "evaluation_count": len(mapping_records),
        "evaluation_ids": [str(row["evaluation_id"]) for row in mapping_records],
        "strategy_ids": selected_strategy_ids,
        "task_fingerprint": fingerprint_tasks(tasks),
    }
    if strategy_ids_by_evaluation is not None:
        metadata["strategy_assignments"] = {
            evaluation_id: list(strategy_ids_by_evaluation[evaluation_id])
            for evaluation_id in evaluation_ids or ()
        }
    return tasks, metadata
