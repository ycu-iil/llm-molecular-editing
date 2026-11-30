# Molecular-editing prompt templates

`editor_prompt.json` contains all four conditions: `unguided`, `property-informed`, `search-assisted`, and `variety-oriented`.

| Condition identifier | Paper label |
| --- | --- |
| `unguided` | Unguided editing |
| `property-informed` | Property-informed editing |
| `search-assisted` | Search-assisted editing |
| `variety-oriented` | Variety-oriented editing |
| `posthoc_variety_oriented` | Posthoc variety-oriented |

Legacy condition identifiers are normalized when loading earlier configurations and results.

The Search-assisted editing entry includes source-exclusion instructions.
The other three entries are unchanged from the standard templates.
Posthoc generation uses the same `variety-oriented` entry with its assigned additional editing idea.

Each entry contains separate `instructions` and `input` fields.
Render their placeholders before submitting a request; preserve this separation when constructing provider-specific messages.
`current_smiles` is the parent structure, `max_candidates` is 10, `target_property` is the configured objective, and `strategy` is the serialized editing idea context prepared by the workflow.
Search-assisted editing additionally supplies `excluded_source_identifiers` from the evaluation source registry.
The reference-child structure is used for scoring, not as a template input.

Use the [repository execution instructions](../../README.md) to prepare, submit, and collect an experiment.
Every experiment config refers to this single prompt file; its condition settings select the applicable entries.
