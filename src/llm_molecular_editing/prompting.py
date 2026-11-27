"""Load and render structured editor prompts."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from llm_molecular_editing.prompt_conditions import canonical_prompt_name

LEGACY_INPUT_SEPARATOR = "\n\nInput:\n"


@dataclass(frozen=True)
class EditorPromptTemplate:
    """Instruction and input templates sent through the Responses API."""

    instructions: str
    input: str

    def as_legacy_prompt(self) -> str:
        """Combine both template sections for legacy manifests and reports."""
        if not self.instructions:
            return self.input
        return f"{self.instructions}{LEGACY_INPUT_SEPARATOR}{self.input}"

    def render(self, **values: Any) -> tuple[str, str]:
        """Substitute experiment values while preserving the two API fields."""
        return self.instructions.format(**values), self.input.format(**values)


def _nonempty_string(value: Any, field: str) -> str:
    """Normalize a string or list of lines and reject empty template fields."""
    if isinstance(value, list) and all(isinstance(line, str) for line in value):
        value = "\n".join(value)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string or string list")
    return value.strip()


def _parse_template(name: str, value: Any) -> EditorPromptTemplate:
    """Parse either the current structured format or the legacy text format."""
    if isinstance(value, (str, list)):
        prompt = _nonempty_string(value, f"Prompt config entry {name!r}")
        if LEGACY_INPUT_SEPARATOR in prompt:
            instructions, input_text = prompt.split(LEGACY_INPUT_SEPARATOR, 1)
            return EditorPromptTemplate(instructions.strip(), input_text.strip())
        return EditorPromptTemplate("", prompt)
    if not isinstance(value, dict) or set(value) != {"instructions", "input"}:
        raise ValueError(
            f"Prompt config entry {name!r} must contain exactly instructions and input"
        )
    return EditorPromptTemplate(
        _nonempty_string(value["instructions"], f"{name}.instructions"),
        _nonempty_string(value["input"], f"{name}.input"),
    )


def load_editor_prompt_templates(path: Path) -> dict[str, EditorPromptTemplate]:
    """Load all named editor templates from a JSON configuration file."""
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict) or not data:
        raise ValueError(f"Prompt config must be a non-empty JSON object: {path}")
    templates = {}
    for name, value in data.items():
        canonical = canonical_prompt_name(name, strict=True)
        if canonical in templates:
            raise ValueError(
                f"Duplicate prompt template after normalizing names: {name}"
            )
        templates[canonical] = _parse_template(str(name), value)
    return templates
