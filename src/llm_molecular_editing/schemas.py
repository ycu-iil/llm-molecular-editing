"""Schemas shared by Batch preparation and collection."""


def editor_response_schema(max_candidates: int) -> dict:
    """Build the structured-output schema for the configured candidate cap."""
    if max_candidates < 1:
        raise ValueError("max_candidates must be at least 1")
    return {
        "type": "object",
        "additionalProperties": False,
        "required": ["candidates"],
        "properties": {
            "candidates": {
                "type": "array",
                "maxItems": max_candidates,
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["smiles", "edit_summary", "rationale"],
                    "properties": {
                        "smiles": {"type": "string"},
                        "edit_summary": {"type": "string"},
                        "rationale": {"type": "string"},
                    },
                },
            },
        },
    }
