# Experimental inputs

## Evaluation set

`evaluation_sets/evaluation_set.csv` is the fixed evaluation set used for the paper: 60 distinct parent–reference-child pairs (20 EGFR, 20 metabolic-stability, and 20 permeability pairs).
EGFR pairs are evaluated in both the EGFR and TK editing idea categories, giving 80 evaluation cases.
The file contains evaluation IDs, source DOIs, parent/reference-child compound IDs, reported measurements, and SMILES.

`evaluation_sets/evaluation_source_identities.json` links all 60 pairs to 26 source records and supplies the source-exclusion identifiers used for Search-assisted editing.
Reference-child structures are scoring targets and must not be included in generation prompts.

The set records literature-reported improvements; recovery of a reference edit does not establish experimental improvement for newly generated candidates.
`parent_property` and `child_property` retain the measurements of the evaluated property shown in the Supporting Information, including reported bounds, uncertainty, assay conditions, and units.
Ancillary properties are omitted; PERM-019 retains both PAMPA and Caco-2 permeability measurements, as in the Supporting Information.
In particular, PERM-010 has unspecified C=N geometry in its input CSV; no geometric configuration has been inferred or added.
The stored SMILES defines the scoring reference, including unspecified geometry; a configuration is not inferred from its drawn orientation.

## Editing idea libraries

| Library | Entries | Evaluation category |
| --- | ---: | --- |
| `strategy_libraries/General.json` | 21 | All categories |
| `strategy_libraries/EGFR.json` | 88 | EGFR |
| `strategy_libraries/TK.json` | 178 | TK, evaluated on the EGFR pairs |
| `strategy_libraries/STAB.json` | 153 | Metabolic stability |
| `strategy_libraries/PERM.json` | 174 | Permeability |

Each Variety-oriented editing request receives one editing idea entry.
General and property-specific editing ideas are applied in separate requests, and their candidates are subsequently pooled.
The corresponding per-case budgets are 109, 199, 174, and 195 requests per run for EGFR, TK, STAB, and PERM.
These are evaluation-case budgets; sharing identical parent inputs can reduce the number of independent API requests.

See [editing idea libraries](strategy_libraries/README.md) for the retained evidence mappings, including the final General editing idea–source assignments, and [deep_research](deep_research/README.md) for the construction prompts and saved outputs of all five libraries.
The source mapping preserves unresolved bibliographic details and model-reported evidence; it is not an independent verification of every cited publication.

## Molecular-editing prompts

The structured templates are stored in [`configs/prompts/editor_prompt.json`](../configs/prompts/editor_prompt.json).
This single file contains all four conditions, including the source-excluded Search-assisted editing template.
See the [prompt guide](../configs/prompts/README.md) for the input fields.

## Posthoc inputs

`strategy_libraries_additional/posthoc/libraries/` contains the additional editing idea libraries.
`strategy_libraries_additional/strategies/` contains the six individual molecular-edit ideas, and `strategy_libraries_additional/prompts/` contains the available extraction instructions and pair-specific prompt materials.

The selection files in `configs/selections/posthoc_*.yaml` assign:

| Evaluation pair | Additional editing idea |
| --- | --- |
| EGFR-004 | MOL_EDIT_001 |
| EGFR-007 | MOL_EDIT_002 |
| EGFR-008 | MOL_EDIT_003 |
| STAB-004 | MOL_EDIT_004 |
| PERM-014 | MOL_EDIT_005 |
| STAB-019 | MOL_EDIT_006 |

These editing ideas were extracted after examining the unrecovered reference edits.
Posthoc results must be distinguished from the main experiment and from performance on previously unseen edits.
The EGFR outputs can also be rescored against TK cases; this does not constitute additional TK generation requests.

## Saved results

The adopted candidate tables are distributed in [`results/`](../results/README.md).
That guide distinguishes saved results from fresh generation and explains the additional Posthoc pool.
