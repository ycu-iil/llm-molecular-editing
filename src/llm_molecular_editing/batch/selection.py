"""Load a small, explicit subset of evaluation tasks."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from llm_molecular_editing.prompt_conditions import PROMPT_NAMES, canonical_prompt_names


@dataclass(frozen=True)
class TaskAssignment:
    """One evaluation ID and the strategy IDs assigned only to that ID."""

    evaluation_id: str
    strategy_ids: tuple[str, ...]

    def configured_values(self) -> dict[str, Any]:
        """Return the assignment in a YAML-compatible form."""
        return {
            "evaluation_id": self.evaluation_id,
            "strategy_ids": list(self.strategy_ids),
        }


@dataclass(frozen=True)
class TaskSelection:
    """Validated task filters and their expected request count."""

    source_path: Path
    property_key: str
    prompt_conditions: tuple[str, ...]
    evaluation_ids: tuple[str, ...]
    strategy_ids: tuple[str, ...]
    assignments: tuple[TaskAssignment, ...]
    expected_request_count: int

    @property
    def strategy_ids_by_evaluation(self) -> dict[str, tuple[str, ...]] | None:
        """Return explicit per-evaluation assignments when configured."""
        if not self.assignments:
            return None
        return {
            assignment.evaluation_id: assignment.strategy_ids
            for assignment in self.assignments
        }

    def configured_values(self) -> dict[str, Any]:
        """Return the selection in a JSON-serializable form."""
        values: dict[str, Any] = {
            "property": self.property_key,
            "prompt_conditions": list(self.prompt_conditions),
            "expected_request_count": self.expected_request_count,
        }
        if self.assignments:
            values["assignments"] = [
                assignment.configured_values() for assignment in self.assignments
            ]
        else:
            values["evaluation_ids"] = list(self.evaluation_ids)
            values["strategy_ids"] = list(self.strategy_ids)
        return values


def _string_list(raw: Any, field: str) -> tuple[str, ...]:
    """Validate one non-empty list of unique, non-empty strings."""
    if not isinstance(raw, list) or not raw:
        raise ValueError(f"{field} must be a non-empty list")
    values = tuple(str(value).strip() for value in raw)
    if any(not value for value in values):
        raise ValueError(f"{field} must contain only non-empty strings")
    if len(set(values)) != len(values):
        raise ValueError(f"{field} must not contain duplicates")
    return values


def load_task_selection(path: Path) -> TaskSelection:
    """Load and validate a task-selection YAML file."""
    source_path = path.resolve()
    raw = yaml.safe_load(source_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"Task selection must be a YAML object: {source_path}")

    allowed = {
        "schema_version",
        "property",
        "prompt_conditions",
        "evaluation_ids",
        "strategy_ids",
        "assignments",
        "expected_request_count",
    }
    unknown = sorted(set(raw) - allowed)
    if unknown:
        raise ValueError(f"Unknown task-selection fields: {unknown}")
    if raw.get("schema_version") != 1:
        raise ValueError("Task-selection schema_version must be 1")

    property_key = str(raw.get("property") or "").strip()
    if not property_key:
        raise ValueError("property must be a non-empty string")
    prompt_conditions = canonical_prompt_names(
        _string_list(raw.get("prompt_conditions"), "prompt_conditions")
    )
    unknown_prompts = sorted(set(prompt_conditions) - set(PROMPT_NAMES))
    if unknown_prompts:
        raise ValueError(f"Unknown prompt conditions: {unknown_prompts}")

    expected_request_count = raw.get("expected_request_count")
    if (
        isinstance(expected_request_count, bool)
        or not isinstance(expected_request_count, int)
        or expected_request_count < 1
    ):
        raise ValueError("expected_request_count must be an integer of at least 1")

    raw_assignments = raw.get("assignments")
    if raw_assignments is not None:
        if "evaluation_ids" in raw or "strategy_ids" in raw:
            raise ValueError(
                "assignments cannot be combined with evaluation_ids or strategy_ids"
            )
        if not isinstance(raw_assignments, list) or not raw_assignments:
            raise ValueError("assignments must be a non-empty list")
        assignments: list[TaskAssignment] = []
        for index, item in enumerate(raw_assignments, start=1):
            if not isinstance(item, dict):
                raise ValueError(f"assignments[{index}] must be an object")
            unknown_assignment_fields = sorted(
                set(item) - {"evaluation_id", "strategy_ids"}
            )
            if unknown_assignment_fields:
                raise ValueError(
                    f"Unknown assignments[{index}] fields: {unknown_assignment_fields}"
                )
            evaluation_id = str(item.get("evaluation_id") or "").strip()
            if not evaluation_id:
                raise ValueError(
                    f"assignments[{index}].evaluation_id must be non-empty"
                )
            assignments.append(
                TaskAssignment(
                    evaluation_id=evaluation_id,
                    strategy_ids=_string_list(
                        item.get("strategy_ids"),
                        f"assignments[{index}].strategy_ids",
                    ),
                )
            )
        evaluation_ids = tuple(item.evaluation_id for item in assignments)
        if len(set(evaluation_ids)) != len(evaluation_ids):
            raise ValueError("assignments must not repeat an evaluation_id")
        strategy_ids = tuple(
            dict.fromkeys(
                strategy_id
                for assignment in assignments
                for strategy_id in assignment.strategy_ids
            )
        )
        parsed_assignments = tuple(assignments)
    else:
        evaluation_ids = _string_list(raw.get("evaluation_ids"), "evaluation_ids")
        strategy_ids = _string_list(raw.get("strategy_ids"), "strategy_ids")
        parsed_assignments = ()

    return TaskSelection(
        source_path=source_path,
        property_key=property_key,
        prompt_conditions=prompt_conditions,
        evaluation_ids=evaluation_ids,
        strategy_ids=strategy_ids,
        assignments=parsed_assignments,
        expected_request_count=expected_request_count,
    )
