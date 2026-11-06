"""Canonical prompt-condition identifiers and legacy aliases."""

from __future__ import annotations

PROMPT_NAMES = (
    "unguided",
    "objective-guided",
    "research-guided",
    "strategy-guided",
)

PROMPT_NAME_ALIASES = {
    "unguided": "unguided",
    "objective-guided": "objective-guided",
    "research-guided": "research-guided",
    "strategy-guided": "strategy-guided",
    "structure_only": "unguided",
    "without_strategy": "objective-guided",
    "with_strategy": "strategy-guided",
    "wo_strategy": "objective-guided",
    "w_strategy": "strategy-guided",
}

PROMPT_DIR_NAMES = {name: name for name in PROMPT_NAMES}


def canonical_prompt_name(value: object, *, strict: bool = False) -> str:
    """Return the canonical condition ID, retaining unknown IDs unless strict."""
    name = str(value or "").strip()
    canonical = PROMPT_NAME_ALIASES.get(name)
    if canonical is not None:
        return canonical
    if strict:
        raise ValueError(
            f"Unknown prompt condition {name!r}; expected one of {list(PROMPT_NAMES)}"
        )
    return name
