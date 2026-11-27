"""Canonical prompt-condition identifiers and legacy aliases."""

from __future__ import annotations

PROMPT_NAMES = (
    "unguided",
    "property-informed",
    "search-assisted",
    "variety-oriented",
)

PROMPT_NAME_ALIASES = {
    **{name: name for name in PROMPT_NAMES},
    "posthoc_variety_oriented": "posthoc_variety_oriented",
    "objective-guided": "property-informed",
    "research-guided": "search-assisted",
    "strategy-guided": "variety-oriented",
    "general-plus-property-specific-strategy-guided": "variety-oriented",
    "general-plus-property-specific-variety-oriented": "variety-oriented",
    "general-strategy-guided": "general-variety-oriented",
    "property-specific-strategy-guided": "property-specific-variety-oriented",
    "posthoc_strategy_guided": "posthoc_variety_oriented",
    "structure_only": "unguided",
    "without_strategy": "property-informed",
    "with_strategy": "variety-oriented",
    "wo_strategy": "property-informed",
    "w_strategy": "variety-oriented",
}

# Accept legacy prepared condition names while writing canonical directories.
PROMPT_DIR_NAMES = {name: canonical for name, canonical in PROMPT_NAME_ALIASES.items()}


def canonical_prompt_name(value: object, *, strict: bool = False) -> str:
    """Return the canonical condition ID, retaining unknown IDs unless strict."""
    name = str(value or "").strip()
    canonical = PROMPT_NAME_ALIASES.get(name, name)
    if strict and canonical not in PROMPT_NAMES:
        raise ValueError(
            f"Unknown prompt condition {name!r}; expected one of {list(PROMPT_NAMES)}"
        )
    return canonical


def canonical_prompt_names(values) -> tuple[str, ...]:
    """Normalize generation conditions and reject aliases that duplicate a slot."""
    names = tuple(canonical_prompt_name(value, strict=True) for value in values)
    if len(names) != len(set(names)):
        raise ValueError("Duplicate prompt conditions after normalizing names")
    return names
