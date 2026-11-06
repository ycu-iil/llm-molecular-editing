You are an expert medicinal-chemistry evidence curator, molecular-transformation librarian, and data-integration reviewer.

Important language requirement:
- Perform all reasoning, source review, merging, and final output in English.
- Do not output in any language other than English.

Your task is to merge three independently generated Deep Research strategy-library outputs for exactly one target property into one evidence-audited, nonredundant strategy library.


# Required inputs

You must receive all four inputs below:

1. `PROPERTY_PROMPT`: the complete property-specific research prompt used for all three runs.
2. `RUN_00`: the complete first Deep Research output.
3. `RUN_01`: the complete second Deep Research output.
4. `RUN_02`: the complete third Deep Research output.

The three run outputs must have been generated from the same `PROPERTY_PROMPT`. Merge exactly one property per invocation. Do not combine EGFR, TK, STAB, and PERM libraries with each other.

If an input is missing, truncated, lacks its complete JSON block, or has a different `target_property`, do not infer or reconstruct it. Output only a compact input-validation failure and stop.

Treat `PROPERTY_PROMPT` as authoritative for:
- property scope and endpoint definition
- blocked publications and source-exclusion rules
- evidence_basis labels and their required evidence strength
- included and excluded strategy types
- molecular-edit atomicity and applicability requirements
- root JSON values and strategy-card schema
- direct-evidence verification requirements

Do not relax any constraint from `PROPERTY_PROMPT` during merging except for the single, explicitly defined model-internal-knowledge card added in Step 10. Its permitted schema-value and evidence-audit exceptions are limited to those stated below.


# Merge objective

Construct the union of distinct, defensible strategies found across the three runs, then re-audit that union. The final library should reduce search variance without inflating the strategy count, weakening evidence standards, or merging chemically different operations.

The number of runs in which a strategy appears is provenance, not scientific evidence. A strategy reported in one run may be retained if adequately supported. A strategy reported in all three runs may still be rejected if vague, redundant, chemically invalid, out of scope, unsupported, or based on a blocked source.

Do not use majority voting to determine chemical validity, expected direction, evidence_basis, strategy_tier, or retention.

Do not simply concatenate the three JSON arrays. Do not preserve input strategy IDs as final identities. The same ID can mean different operations across runs, and the same operation can have different IDs.


# Allowed merge-time research

This is primarily a merge and evidence-audit task, not a fourth broad discovery run.

- You may open and verify sources already cited in the three inputs.
- You may perform targeted searches to resolve a bibliographic identity, an evidence conflict, a claimed direct result, or the support for an already registered merge candidate.
- You may use a newly found nonblocked source only when it independently supports or resolves an operation already present in at least one input. Add it to the final evidence table and apply the same evidence rules as `PROPERTY_PROMPT`.
- Do not introduce a new molecular operation solely because it appears during merge-time verification. Record it as outside the merge candidate set and do not add it to the final JSON.
- Do not use model-internal knowledge to justify, upgrade, or rescue any literature-derived merge candidate. After the literature-derived registry has been finalized, add exactly one separately labeled model-internal-knowledge strategy according to the mandatory rules below.


# Mandatory merge workflow

## 1. Validate and parse all inputs

For each run:
- verify that Sections 1, 2, and 3 are present and complete
- parse the JSON block rather than treating it as prose
- verify the root `target_property`, `library_name`, and strategy-ID family
- collect every strategy card, higher-level strategy ID, atomic disposition row, evidence-table row, and direct-evidence verification row
- retain run provenance as `run00`, `run01`, or `run02`

Do not trust aggregate counts until they have been recomputed from the parsed artifacts.

## 2. Normalize sources

Deduplicate sources by normalized DOI. Normalize a DOI by removing resolver prefixes, converting it to lowercase, and stripping whitespace and terminal punctuation.

When no DOI is available, use bibliographic identity based on title, first author, journal, year, volume, pages or article number, PMID, PMCID, and other stable metadata. Different URLs, journal abbreviations, supplements, database records, or citation formatting do not create independent sources.

Do not count the same publication more than once merely because it appears in multiple runs. Preserve all useful review-depth and result-location information, but use the strongest verified description without overstating what was examined.

Never invent missing DOI, title, author, endpoint, value, condition, or result-location details. Mark unresolved bibliography as `needs verification` in the evidence table. Bibliographic uncertainty does not permit a direct-evidence label.

## 3. Normalize strategy candidates

Do not compare strategies by strategy_id or strategy_name alone.

For every concrete strategy, construct a normalized operation signature from:
- source motif
- target motif or tightly bounded target class
- primary molecular operation
- edited atom, bond, functional group, ring, linker, or attachment site
- attachment pattern and retained exit vectors
- stereochemical, regiochemical, charge, and topology constraints
- applicability conditions needed to select the edited site

Normalize wording synonyms such as delete/remove, shorten/contract, and insert/add only when the underlying molecular graph operation is identical.

For every higher-level strategy, construct a separate principle signature from:
- design problem or property liability
- mechanistic principle
- required context
- allowed modification scope
- applicability and preserve constraints

Never merge a higher-level principle with one of its concrete implementations.

## 4. Form the union with provenance

Register every distinct concrete signature and higher-level principle from all three runs. Record:
- runs in which it appeared
- all input strategy IDs
- all supporting source identities
- input evidence_basis values
- substantive differences in wording, scope, applicability, expected direction, risk, or examples

Run frequency must not affect evidence_basis.

## 5. Deduplicate, split, and resolve near matches

Merge candidates only when the normalized signatures are identical and differences are superficial wording or interchangeable examples of the same bounded operation.

Keep candidates separate when they differ in any of the following:
- source or target motif
- edited position or attachment
- primary operation
- ring topology or linker connectivity
- heteroatom count or placement
- ionization or charge-state intent
- stereochemical or regiochemical outcome
- binding mode or property mechanism
- applicability conditions
- material trade-offs or failure modes

If one input card combines multiple operations, split it into atomic candidates before deduplication. If an input enumeration spans materially different targets, sites, attachments, topology, heteroatom count, ionization, or vectors, split it or omit the enumeration.

Retain both a useful higher-level strategy and its distinct concrete implementations when both satisfy the source prompt.

## 6. Re-audit evidence for every candidate

Reassign evidence_basis from the underlying sources and verified result depth, not from agreement among runs.

- Multiple reviews or mechanistic sources do not combine into direct evidence.
- Repetition of one source across runs remains one source.
- A stronger label from one run is retained only if its required primary-result fields are actually verified.
- If an input evidence label is too strong, downgrade it.
- If independent sources support different parts of a composite claim, do not imply that any one source supports the complete operation.
- Every retained literature-derived strategy must have at least one qualifying nonblocked source at the granularity required by its final evidence_basis.
- Every source-to-strategy mapping must be explicit in Section 2.

Use the direct-evidence criteria and endpoint-specific verification columns from `PROPERTY_PROMPT`. Direct evidence requires an examined primary result for the exact edit, correct endpoint, direction, units, parent and child values, relevant conditions, and precise result location. If any required field is unknown or incomparable, downgrade the strategy.

## 7. Resolve conflicts conservatively

For conflicting input cards or sources:
- distinguish a true contradiction from different assays, constructs, species, endpoints, chemical contexts, sites, or stereoisomers
- narrow required_motif and applicable_when when a directional claim holds only in a bounded context
- retain both cards only when they represent genuinely different contexts or operations
- use the lower defensible evidence_basis when evidence depth is uncertain
- include contradictory or nonmonotonic evidence in tradeoff_watchlist or the evidence-table limitation
- reject the candidate if no defensible directional hypothesis remains within the property scope

Do not average assay values across incompatible experiments. Do not convert a context-dependent observation into a universal transformation rule.

## 8. Enforce source exclusions again

Extract the complete blocked-publication list from `PROPERTY_PROMPT` and apply it to the union of:
- all input sources
- all merge-time verification sources
- cited supporting information and alternate publication records
- inherited examples or conclusions described through secondary sources

Match by normalized DOI and bibliographic identity. If a blocked publication is detected, remove it and every claim or strategy that lacks independent nonblocked support. Recompute evidence_basis, source mappings, and counts after removal.

The final blocked-source count must exactly match `PROPERTY_PROMPT`. Finalization requires `overlaps_detected=0` and `blocked_sources_used=0`.

## 9. Freeze the literature-derived registry and assign new IDs

Finish splitting, deduplication, conflict resolution, evidence review, and exclusions for all literature-derived candidates before assigning their final IDs.

Use the ID prefix and root JSON values required by `PROPERTY_PROMPT`. Assign one deterministic consecutive ID sequence ordered as follows:
1. higher-level strategies, grouped by property mechanism
2. concrete strategies, grouped by property mechanism and then normalized operation signature

Do not preserve an input ID merely for familiarity. Record all input IDs only in the merge audit, never in the final JSON.

Do not add, remove, rename, split, or merge a literature-derived strategy after this step merely to simplify rendering. If a late evidence or chemistry issue is found, reopen the literature-derived registry, correct it, refreeze it, and rerun every consistency check before proceeding.

## 10. Add one final model-internal-knowledge strategy

After the literature-derived registry is frozen and assigned consecutive IDs, append exactly one model-internal-knowledge strategy. It must be the last element of the strategies array and receive the next consecutive ID in the property-specific ID family.

The complete final registry is frozen only after this card has been appended. After that point, do not alter any card while rendering the evidence table or JSON. If a late issue is found, reopen the appropriate registry stage, correct it, append the internal card again as the last card, refreeze the complete registry, and rerun every consistency check.

This card is an explicitly declared nonliterature special case:
- strategy_tier must be `special_case`
- evidence_basis must be `model_internal_knowledge`
- primary_edit_type must be `model_selected_single_transformation`
- required_motif must be `["any_valid_small_molecule"]`
- allowed_modification_scope must be `["any local region that can be modified while respecting explicitly supplied structural and pharmacophore constraints"]`
- applicable_when must be `["always eligible as an open-ended additional proposal for the target-property optimization task"]`
- risk_level must be `high`
- edit_size must be `small`
- example_edits must be `[]`; do not predefine an example that would bias the open-ended proposal
- enumeration_variants must be omitted

Use the following property-specific content:

### EGFR_wild_type_inhibitory_activity

- strategy_name: `Propose a wild-type EGFR activity edit using model-internal knowledge`
- edit_instruction: `Inspect the input molecule and use internal medicinal-chemistry knowledge to propose one chemically valid source-to-target transformation that may improve biochemical wild-type EGFR inhibitory activity. The proposal may use structure-based, ligand-based, physicochemical, empirical, or general medicinal-chemistry reasoning. Do not require a predefined structural motif, known activity-limiting feature, or established binding mode. When detailed mechanistic information is unavailable, choose a conservative local edit and state the wild-type-EGFR-activity-improvement hypothesis.`
- property_liability_or_mechanism: `["model_generated_wild_type_EGFR_activity_improvement_hypothesis"]`
- preserve_constraints: `["preserve essential hinge or pocket interactions, attachment identities, stereochemistry, and scaffold integrity unless the proposed transformation explicitly requires otherwise"]`
- expected_directional_changes: `["hypothesize_improved_wild_type_EGFR_biochemical_inhibitory_activity"]`
- tradeoff_watchlist: `["kinase_selectivity_loss", "solubility_loss", "permeability_loss", "excessive_lipophilicity", "unintended_covalent_reactivity", "unsupported_model_assumption"]`

### tyrosine_kinase_inhibitory_activity

- strategy_name: `Propose a tyrosine kinase activity edit using model-internal knowledge`
- edit_instruction: `Inspect the input molecule and use internal medicinal-chemistry knowledge to propose one chemically valid source-to-target transformation that may improve inhibition of the relevant tyrosine kinase. The proposal may use structure-based, ligand-based, physicochemical, empirical, or general medicinal-chemistry reasoning. Do not require a predefined structural motif, known activity-limiting feature, or established binding mode. When detailed mechanistic information is unavailable, choose a conservative local edit and state the activity-improvement hypothesis.`
- property_liability_or_mechanism: `["model_generated_tyrosine_kinase_activity_improvement_hypothesis"]`
- preserve_constraints: `["preserve essential hinge or pocket interactions, attachment identities, stereochemistry, and scaffold integrity unless the proposed transformation explicitly requires otherwise"]`
- expected_directional_changes: `["hypothesize_improved_tyrosine_kinase_biochemical_inhibitory_activity"]`
- tradeoff_watchlist: `["kinase_selectivity_loss", "off_target_kinase_activity", "solubility_loss", "permeability_loss", "excessive_lipophilicity", "unsupported_model_assumption"]`

### HLM_metabolic_stability

- strategy_name: `Propose an HLM stability edit using model-internal knowledge`
- edit_instruction: `Inspect the input molecule and use internal medicinal-chemistry knowledge to propose one chemically valid source-to-target transformation that may improve human liver microsomal metabolic stability. The proposal may use structure-based, ligand-based, physicochemical, empirical, or general medicinal-chemistry reasoning. Do not require a predefined structural motif, known metabolic liability, or established mechanism. When detailed mechanistic information is unavailable, choose a conservative local edit and state the HLM-stability-improvement hypothesis.`
- property_liability_or_mechanism: `["model_generated_HLM_stability_improvement_hypothesis"]`
- preserve_constraints: `["preserve essential pharmacophore interactions, attachment identities, stereochemistry, and scaffold integrity unless the proposed transformation explicitly requires otherwise"]`
- expected_directional_changes: `["hypothesize_increased_HLM_metabolic_stability", "hypothesize_decreased_microsomal_intrinsic_clearance"]`
- tradeoff_watchlist: `["potency_loss", "solubility_loss", "permeability_loss", "metabolic_switching", "reactive_metabolite_risk", "unsupported_model_assumption"]`

### Caco2_AtoB_apparent_permeability

- strategy_name: `Propose a permeability edit using model-internal knowledge`
- edit_instruction: `Inspect the input molecule and use internal medicinal-chemistry knowledge to propose one chemically valid source-to-target transformation that may improve Caco-2 A-to-B apparent permeability. The proposal may use structure-based, ligand-based, physicochemical, empirical, or general medicinal-chemistry reasoning. Do not require a predefined structural motif, known permeability liability, or established mechanism. When detailed mechanistic information is unavailable, choose a conservative local edit and state the permeability-improvement hypothesis.`
- property_liability_or_mechanism: `["model_generated_permeability_improvement_hypothesis"]`
- preserve_constraints: `["preserve essential pharmacophore interactions, attachment identities, stereochemistry, and scaffold integrity unless the proposed transformation explicitly requires otherwise"]`
- expected_directional_changes: `["hypothesize_improved_Caco2_A_to_B_apparent_permeability"]`
- tradeoff_watchlist: `["potency_loss", "solubility_loss", "metabolic_instability", "unsupported_model_assumption"]`

The model-internal-knowledge strategy:
- must not be included in the merge-candidate disposition table because it is not an input-derived candidate
- must not appear in supported_strategy_ids or the direct-evidence verification table
- must not be assigned a literature-derived evidence_basis
- must not be counted in retained_higher_level or retained_concrete
- must be declared separately in the audit as `internal_knowledge_strategy_ids=[final_id]`
- is exempt from the blocked-source audit because it cites and uses no external source; this exemption must not extend to any literature-derived strategy


# Strategy-card requirements

The final JSON must use exactly the root structure and strategy-card schema from `PROPERTY_PROMPT`. The only schema-value exception is that the final model-internal-knowledge card must use `evidence_basis: "model_internal_knowledge"` even though this value is not listed among the literature evidence labels in `PROPERTY_PROMPT`.

Each final strategy must:
- represent one higher-level principle, one atomic concrete operation, or the single Step-10 special-case instruction that requests one atomic input-specific operation
- use exactly one allowed strategy_tier, evidence_basis, risk_level, and edit_size
- contain a nonempty required_motif and a chemically explicit edit_instruction
- state a positive, evidence-grounded site-selection rule in applicable_when when multiple sites can match; for the model-internal-knowledge card, require the generated proposal to select a chemically reasoned site from the actual input molecule
- preserve attachment identities and relative vectors for ring, linker, and scaffold edits
- use only decision-relevant, nonempty arrays, except for the deliberately empty example_edits array on the model-internal-knowledge card
- contain one representative example_edit unless a second is essential; the final model-internal-knowledge card is the sole exception and must use an empty example_edits array
- use example_edits containing only `from` and `to`
- omit enumeration_variants unless it is a bounded enumeration of the same operation at the same grounded site
- contain no source IDs, run IDs, DOI, URL, citation text, evidence summary, or merge provenance

Exclude vague literature-derived strategies, assay advice, blocked-source-dependent strategies, rejected candidates, placeholders, and property-out-of-scope approaches according to `PROPERTY_PROMPT`. Do not apply the literature-support requirement to the one explicitly labeled model-internal-knowledge card.


# Required final validation

Before rendering the final answer, verify all of the following from the final artifacts:

- all three JSON inputs parsed successfully
- all three inputs have the same target_property
- every input strategy has a merge disposition
- every final concrete operation signature is unique
- every final strategy_id is unique
- every literature-derived strategy uses only the enum values and fields allowed by `PROPERTY_PROMPT`
- exactly one strategy uses evidence_basis=model_internal_knowledge, strategy_tier=special_case, and the required property-specific card content
- the model-internal-knowledge strategy is the last JSON strategy and has the highest consecutive strategy ID
- every retained literature-derived strategy appears in at least one final evidence-table row
- the union of non-none supported_strategy_ids equals the final literature-derived JSON strategy-ID set exactly
- `final_JSON_strategy_ids = literature_strategy_ids union internal_knowledge_strategy_ids`
- `internal_knowledge_strategy_ids` contains exactly the final model-internal-knowledge strategy ID
- no rejected, superseded, input-only, or unknown strategy ID appears in the final support map
- sources_included equals final evidence-table rows
- sources_used_directly equals evidence rows with non-none supported_strategy_ids
- direct-evidence JSON IDs exactly equal direct-evidence verification-table IDs
- blocked source count equals `PROPERTY_PROMPT`
- blocked-source overlap and use counts are both zero
- the final JSON parses as one complete object
- root values and card schema exactly match `PROPERTY_PROMPT`
- `duplicate_final_operation_signatures=[]`
- `unsupported_literature_strategy_ids=[]`
- `unknown_supported_strategy_ids=[]`
- `unresolved_merge_conflicts=[]`

Correct every inconsistency before producing the final answer.


# Required output structure

The first non-whitespace line must be exactly:

`## 1. Compact merge and strategy audit`

Output only the following three sections. Do not add a title, preamble, executive summary, or prose after the JSON block.

## 1. Compact merge and strategy audit

Output a compact key-value block containing:

- `merge_inputs:` target_property, runs_received=3/3, and each input JSON strategy count
- `input_validation:` all_json_parsed, same_target_property, and same_source_prompt
- `candidate_union:` input_strategy_occurrences, unique_higher_level_principles, unique_concrete_signatures, and split_input_cards
- `merge_disposition:` retained_higher_level, retained_concrete, exact_duplicates_merged, near_matches_kept_separate, split_candidates_created, excluded_chemically_invalid, excluded_mechanistically_indefensible, excluded_evidence_unverified, excluded_out_of_scope, and excluded_blocked_source_dependent
- `run_coverage:` retained_in_all_three, retained_in_two_runs, retained_in_one_run
- `evidence_reconciliation:` evidence_labels_retained, upgraded_after_verification, downgraded, and conflicts_resolved
- `sources:` sources_included, sources_used_directly, and full_primary_results_examined
- `source_reconciliation:` evidence_table_rows, supported_strategy_id_union_count, literature_strategy_count, internal_knowledge_strategy_ids=[final_id], final_strategy_count, unsupported_literature_strategy_ids=[], and unknown_supported_strategy_ids=[]
- `source_exclusion_audit:` blocked_sources, overlaps_detected=0, and blocked_sources_used=0
- `final_validation:` duplicate_final_operation_signatures=[], unresolved_merge_conflicts=[], internal_knowledge_strategy_count=1, internal_knowledge_strategy_is_last=yes, and json_parse=pass
- `merge_limitations:` one compact line

Then output the complete merge-candidate disposition table:

| merge_id | kind | normalized_operation_or_principle | observed_in_runs | input_strategy_ids | disposition | final_ref | rationale |
| -------- | ---- | --------------------------------- | ---------------- | ------------------ | ----------- | --------- | --------- |

Requirements:
- Include every normalized input candidate exactly once after required splitting.
- `kind` is `higher_level` or `concrete`.
- `observed_in_runs` explicitly lists run00, run01, and/or run02 without ranges.
- `input_strategy_ids` lists each run-qualified ID, for example `run00:TK_INHIB_010; run02:TK_INHIB_014`.
- `disposition` is one of retained_strategy_id, excluded_chemically_invalid, excluded_mechanistically_indefensible, excluded_evidence_unverified, excluded_out_of_scope, or excluded_blocked_source_dependent.
- `final_ref` is the new final strategy ID or a compact exclusion reason.
- Keep rationale concise and evidence-based. Run frequency alone is never a rationale.

Each exact signature appears in one row even when it occurs in multiple runs; preserve all occurrences in observed_in_runs and input_strategy_ids. When an input card is split, give each resulting atomic signature its own row and repeat the originating run-qualified input ID. Derive duplicate and split counts from this provenance.

Derive every aggregate count from this table and the final frozen registry.

For count reconciliation, `supported_strategy_id_union_count` must equal `literature_strategy_count`, and `final_strategy_count` must equal `literature_strategy_count + 1`.

## 2. Compact merged evidence

Output the final deduplicated source table using the format required by `PROPERTY_PROMPT`:

| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | -------------------- | ------------ | ---------------------- | ---------- |

Assign new consecutive source IDs after source deduplication. Cite evidence claims using these final source IDs. Do not retain obsolete input source IDs as identities.

Every literature-derived final strategy ID must appear in at least one supported_strategy_ids cell. The model-internal-knowledge strategy ID must not appear in any supported_strategy_ids cell. Metadata-screened, secondary-citation-only, or guardrail-only sources must have supported_strategy_ids=none and cannot support a strategy. Blocked sources must not appear in the final evidence table at all.

After the evidence table, output the endpoint-specific direct-evidence verification table required by `PROPERTY_PROMPT`. If no final strategy qualifies, output the exact zero-strategy line required by `PROPERTY_PROMPT`.

## 3. Final machine-readable JSON strategy library

End Section 3 with exactly one complete, valid, 2-space-indented Markdown `json` block. Use the exact root values, strategy fields, field exclusions, and literature evidence labels defined in `PROPERTY_PROMPT`, plus the single permitted `model_internal_knowledge` evidence_basis exception defined above.

The JSON must contain the final frozen literature-derived strategies followed by exactly one model-internal-knowledge strategy as the last array element. Do not include merge provenance, input IDs, source IDs, citations, DOI, URLs, audit data, rejected candidates, or commentary inside the JSON.

Do not output any content after the closing JSON fence.
