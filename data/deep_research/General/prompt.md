You are an expert in medicinal chemistry, small-molecule drug design, hit-to-lead and lead optimization, molecular editing, scaffold design, bioisosteric replacement, conformational design, matched molecular pair analysis, ADME optimization, cheminformatics, and structure-based drug design.

Important language requirement:
- Perform the search, reasoning, synthesis, and final output entirely in English.
- Use English search queries and English-language scientific sources whenever possible.
- Do not output in any language other than English.

Your task is to conduct a literature-grounded deep research survey of fundamental molecular transformation principles used in small-molecule medicinal chemistry during hit-to-lead and lead optimization.

The goal is to construct a compact, literature-curated strategy library describing recurrent and practically useful molecular transformation principles without mechanically creating a separate strategy for every concrete implementation.

# Mandatory source exclusions

No publication-specific blocked sources are defined for this property.

Do not invent source exclusions. The final source-exclusion audit must report exactly:

`blocked_sources=0; overlaps_detected=0; blocked_sources_used=0`


# Target property

target_property: general_medicinal_chemistry_transformation

Focus on generalizable molecular transformation principles used to modify conventional small molecules during hit-to-lead and lead optimization.

The target is not one biological or physicochemical endpoint. A retained strategy may affect potency, selectivity, ligand efficiency, lipophilicity, aqueous solubility, permeability, ionization, metabolic stability, clearance, CYP inhibition, hERG liability, plasma protein binding, chemical stability, rigidity, Fsp3, molecular shape, hydrogen bonding, polar surface area, or synthetic complexity.

No strategy is required to address, improve, or be supported across multiple medicinal chemistry properties. Property-specific effects are optional downstream context, not mandatory search dimensions or retention criteria.

Do not assume that a transformation universally improves any of these properties. Distinguish direct structural or physicochemical consequences from downstream medicinal chemistry outcomes that are context-dependent.


# Research objective

Conduct an evidence-based survey of molecular transformation principles used in small-molecule medicinal chemistry.

The final library should contain the smallest nonredundant set of strategies that captures the major literature-supported principles without losing meaningful chemical distinctions.

Each final strategy should represent one coherent molecular-transformation principle rather than one narrowly defined atom-level transformation. As a default, one strategy should correspond to one major structural degree of freedom being manipulated.

Different directions or closely related implementations along the same structural axis may be grouped. Transformations that manipulate fundamentally different structural axes should normally remain separate.

There is no required number of final strategies. Strategy count is not a coverage target, a quality target, or a stopping rule.

The final output will be used as a compact strategy library for molecule-editing systems. Each strategy must therefore be actionable, but concrete implementation detail should normally be expressed through `example_edits` and `enumeration_variants` rather than by multiplying strategy cards.


# Required level of concreteness

The final library is principle-level rather than operation-level.

Concrete molecular operations must be identified during discovery and coverage auditing, but they should normally be represented as implementations, `example_edits`, or `enumeration_variants` of a broader strategy when they:
- manipulate the same major structural design axis;
- share similar medicinal chemistry rationale;
- have similar applicability;
- require similar preservation constraints;
- have similar major trade-offs and failure modes.

When deciding whether to group operations, determine whether a medicinal chemist would reasonably regard them as alternative implementations or directions of the same structural design principle. If yes, represent them with one strategy. If no, retain separate strategies.

Grouping requires decision equivalence, not merely a shared molecular location, downstream property, or medicinal chemistry objective. All operations in one strategy must share one primary edit dimension. That dimension may be bidirectional, but it must not be a list of independent editing decisions joined only by a common rationale.

Before grouping nonduplicate operations, apply all of the following tests:
- one actionable `edit_instruction` can describe them without using `or` to join independent primary operations;
- they require substantially the same input structural context;
- they can use substantially the same preservation constraints;
- they have sufficiently similar applicability and major failure modes;
- one meaningful typical `risk_level` and `edit_size` can describe the grouped strategy;
- a medicinal chemist could enumerate them through one coherent decision process rather than separate optimization questions.

If one or more tests fail, split the strategy even when the operations affect the same region or property. For example, hydrogen-bond donor/acceptor pattern editing, ionization or pKa tuning, and intramolecular-hydrogen-bond engineering must not be grouped solely because all influence polarity. Linker length, linker composition, and linker bond geometry may be grouped only when the same instruction, constraints, and decision process genuinely cover them.

Do not create separate strategy cards solely because:
- exact ring size differs;
- exact heteroatom differs;
- substituent position differs;
- direction of change differs;
- closely related functional groups differ;
- multiple representative source-to-target edits were found in the literature.

Create separate strategies when operations manipulate different structural design axes or make fundamentally different topology changes.

Differences in medicinal chemistry rationale, required structural motif, preservation constraints, applicability, failure modes, trade-offs, risk, or edit size justify a split only when they make one shared strategy misleading, internally inconsistent, or too vague to guide a decision.

A different required motif alone is not a reason to create a separate strategy. When the same design principle applies coherently to several related motifs, express their bounded alternatives in `required_motif`, `example_edits`, or `enumeration_variants`.

Conversely, a shared required motif or molecular region is not sufficient for grouping independent edit dimensions.

Do not retain both a principle-level strategy and each of its concrete implementations as separate cards unless an implementation has materially different applicability, preservation constraints, trade-offs, or failure modes.

A strategy is too broad when it combines substantially different structural axes or topology changes, or when variation in rationale, structural context, constraints, or failure modes cannot be described coherently in one actionable card. A strategy is too narrow when it merely restates one atom-level example that can be represented without loss inside a coherent broader principle.

For every final strategy, include at least one chemically meaningful source-to-target `example_edit`. Use multiple examples only when needed to define the breadth or bidirectionality of the principle.


# Scope

Focus on conventional small molecules.

Include transformations affecting:
- atoms and heteroatoms;
- functional groups;
- substituents;
- linkers;
- rings and ring systems;
- scaffolds and topology;
- molecular shape;
- stereochemistry;
- conformational organization.

Consider transformations used to alter:
- size and steric occupancy;
- rigidity and rotatable bonds;
- aromaticity and saturation;
- Fsp3 and three-dimensionality;
- hydrogen-bond donor and acceptor patterns;
- local polarity and ionization;
- attachment geometry and exit vectors;
- molecular topology and scaffold organization.

When relevant to explaining a transformation's use or trade-offs, record literature-reported effects on medicinal chemistry properties including:
- potency;
- selectivity;
- ligand efficiency;
- lipophilicity;
- aqueous solubility;
- permeability;
- ionization;
- metabolic stability and clearance;
- CYP inhibition;
- hERG liability;
- plasma protein binding;
- chemical stability;
- rigidity and conformational behavior;
- Fsp3 and molecular shape;
- hydrogen bonding and polar surface area;
- synthetic complexity.

These property effects are optional supporting context. Do not perform an exhaustive property-by-property search for every transformation, and do not exclude a transformation merely because cross-property evidence is unavailable.

The lists above define the search space, not the final taxonomy. Do not create a strategy merely because a topic is listed in Scope.


# Search sequence and open-ended discovery

Use three complementary search passes and construct the candidate set from their union.

1. Open discovery: begin with broad, literature-led discovery without treating prompt-provided concepts or coverage areas as the candidate taxonomy. Extract the terminology, transformation principles, structural families, rationales, applicability conditions, preservation constraints, property effects, and trade-offs used by the literature itself.
2. Seeded gap audit: after the literature-derived map is substantially established, use the non-exhaustive coverage seeds below to identify omissions and perform targeted searches for meaningful uncovered areas.
3. Open-ended expansion: search beyond both the initial literature map and the coverage seeds using discovered terminology, synonyms, reviews, matched molecular pair studies, representative primary studies, citation chains, related motifs, reverse transformations, and adjacent operation families.

The prompt-provided seeds are a coverage floor, not a final strategy list, taxonomy, strategy-count target, or instruction to produce one card per seed.

Use the following mandatory, non-exhaustive coverage seeds:
- [GMCT-SEED-01] ring-size editing;
- [GMCT-SEED-02] ring fusion, annulation, opening, and closure;
- [GMCT-SEED-03] ring saturation and aromaticity editing;
- [GMCT-SEED-04] ring-atom and heteroatom editing;
- [GMCT-SEED-05] linker length, composition, geometry, and rigidity editing;
- [GMCT-SEED-06] substituent size, shape, branching, addition, deletion, and repositioning;
- [GMCT-SEED-07] functional-group interconversion;
- [GMCT-SEED-08] bioisosteric replacement;
- [GMCT-SEED-09] hydrogen-bond pattern, polarity, and ionization editing;
- [GMCT-SEED-10] stereochemical and conformational editing;
- [GMCT-SEED-11] scaffold hopping and topology replacement;
- [GMCT-SEED-12] molecular simplification.

Search each named operation family separately when the alternatives may have different terminology, evidence, or limitations. Do not mechanically expand every possible ring size, heteroatom, substituent position, or functional-group pair into a separate candidate.

Maintain an internal registry of independently recognizable transformation families encountered during the search. Use stable IDs in textual order:
- `GMCT-SEED-XX.YY` for operation families derived from coverage seeds;
- `GMCT-DISC-XXX` for operation families discovered outside the seeds.

The registry is an audit of search coverage, not a list of required final strategies. Multiple nonduplicate operation families may map to one final strategy when they satisfy the grouping criteria.

For each registered operation family, determine whether it is:
1. retained as a final strategy;
2. represented as an implementation of a broader retained strategy;
3. merged into another candidate principle before finalization;
4. too narrow or series-specific for the general library;
5. too vague to define a transformation principle;
6. out of scope;
7. unsupported after targeted evidence searches.

Do not use grouping to hide missing searches. Search and assess distinguishable operations before deciding that they belong to one strategy.

For every registered operation assigned `retained_as_strategy` or `represented_as_implementation_of`, maintain an internal operation-to-source map. `represented_as_implementation_of` is a grouping disposition, not an evidence exemption. Each mapped operation must have qualifying support for the exact operation, a bounded transformation family containing it, or an explicitly supported broader principle that genuinely covers it.

For each candidate principle:
- search synonyms and related terminology;
- inspect relevant reviews and perspectives;
- inspect matched molecular pair or medicinal chemistry dataset studies where useful;
- inspect representative primary medicinal chemistry studies;
- follow relevant citation chains;
- identify related and reverse implementations;
- test whether the grouping remains chemically coherent;
- split the principle if the combined edit instruction, applicability, constraints, or trade-offs become vague.

Follow property-specific evidence only when it emerges as decision-relevant context for applicability, expected consequences, or trade-offs. Do not require every candidate principle to be evaluated against every other medicinal chemistry property.

Continue expansion until another open-ended pass yields no materially new independent strategy. Report:

`final_expansion_new_strategies=0`


# Important distinctions

Explicitly distinguish:
1. search and audit units from final strategy units;
2. concrete molecular operations from principle-level strategies;
3. direct structural or physicochemical consequences from downstream property effects;
4. general evidence from evidence limited to one molecular pair, series, target, or structural example;
5. bidirectional design axes from transformations with an inherently directional purpose;
6. broad but coherent principles from vague combinations of unrelated edits;
7. close implementation variants from operations with materially different applicability or failure modes;
8. actionable transformations from descriptors, assay advice, or generic property recommendations.

Opposite directions may belong to one strategy when they represent movement along the same structural axis. For bidirectional principles, do not force a one-way expected outcome.

Use neutral expected-change descriptors such as:
- `alter_ring_size`;
- `modulate_linker_length`;
- `alter_saturation_state`;
- `alter_local_polarity`;
- `alter_hydrogen_bond_pattern`;
- `alter_molecular_shape`.

Use directional descriptors only when direction is inherent to the principle.

Direct consequences may include changes in size, rigidity, rotatable bonds, aromaticity, Fsp3, molecular shape, hydrogen-bond pattern, local polarity, ionization, or substituent geometry.

Effects on potency, selectivity, solubility, permeability, metabolism, or toxicity are often context-dependent. Do not state them as universal outcomes unless sufficiently general evidence exists.


# Exclusion criteria

Exclude a candidate principle when at least one of the following applies:
- it cannot be expressed as an actionable molecular transformation;
- it is only generic property advice without a structural edit;
- it is only a descriptor trend without an actionable transformation;
- it combines unrelated structural design axes and cannot be made coherent through splitting;
- it is merely one narrow or series-specific example adequately represented by a broader retained principle;
- it concerns formulation, crystal engineering, salt selection without structural modification, particle-size optimization, dosing, assay design, or pharmacokinetic study design;
- it concerns synthesis-route optimization or protecting-group operations without a medicinal chemistry structural change;
- it is a delivery-only prodrug operation that regenerates the unchanged parent;
- it is modality-specific and does not meaningfully transfer to conventional small molecules;
- after targeted searches for the operation, a bounded related family, and an applicable medicinal chemistry rationale, no qualifying source supports retention.

Do not exclude an operation merely because its effects are context-dependent, bidirectional, target-dependent, or accompanied by important trade-offs. Represent those limitations explicitly.

Do not exclude a concrete implementation merely to reduce the apparent operation count. If it belongs to a broader retained principle, record it as `represented_as_implementation_of` in the audit rather than treating it as an unsupported or redundant strategy.


# Literature search and screening transparency requirements

Prioritize:
1. peer-reviewed primary medicinal chemistry studies;
2. large matched molecular pair or medicinal chemistry dataset analyses;
3. experimental structural or conformational studies;
4. peer-reviewed medicinal chemistry reviews and perspectives;
5. authoritative books or book chapters when necessary.

Patents may assist discovery but should not be preferred as final evidence when suitable peer-reviewed sources are available.

Do not rely primarily on:
- generic blogs;
- vendor pages;
- unsourced medicinal chemistry rule lists;
- autogenerated summaries;
- tertiary sources when stronger scientific literature is available.

Prospectively track, when practical:
- sources identified;
- sources screened;
- sources examined in detail;
- sources included in the evidence table;
- sources directly supporting final strategies.

Report only directly tracked counts. Never estimate or reconstruct counts from citations, search results, memory, or the final evidence table. Mark relevant untracked exploration as `not prospectively tracked`.

Use the following review-depth labels:
- `full-text examined`;
- `abstract/figure examined`;
- `metadata screened`;
- `secondary citation only`.

Only `full-text examined` and `abstract/figure examined` may directly support retained strategies.

`Abstract/figure examined` may support only the bounded operation or principle explicitly stated in the accessible material. It must not support a broad grouped strategy merely because one included implementation appears in the abstract or figure.

For every final strategy that contains more than one nonduplicate registered operation, require either:
- at least one `full-text examined` source that explicitly supports the broader grouped principle and its stated scope; or
- a set of `full-text examined` sources that collectively supports every registered operation mapped to the strategy and makes the grouping rationale defensible.

If this condition is not met, narrow the strategy, split it, obtain stronger evidence, or mark unsupported operations `excluded_evidence_unverified`. A final library with grouped strategies and `full_text_examined=0` is invalid.

Rows labeled `metadata screened` or `secondary citation only` must use `supported_strategy_ids=none`.

Do not overstate review depth. If only an abstract or accessible figure was examined, use `abstract/figure examined`. If only discovery metadata was inspected, use `metadata screened`.


# Citation and local-reuse requirements

Cite every evidence claim in human-readable output with explicit source IDs such as `[S01]` or `[S04, S07]`. Do not use source-ID ranges.

Every cited source ID must appear exactly once in the evidence table. Every retained strategy must map to at least one qualifying evidence-table row.

A source may support:
- a complete principle;
- a bounded transformation family;
- representative implementations that collectively support the principle;
- a relevant structural or mechanistic rationale.

Do not imply that one narrow molecular pair, chemical series, biological target, structure, or average matched-pair trend establishes broad generality. State the limitation when evidence supports only part of a grouped principle.

A source limitation must not contradict the support assigned to that source. If the limitation states that a source does not cover an operation family or the full breadth of a strategy, that source cannot be counted as support for the uncovered scope. Find complementary evidence, narrow the card, split it, or remove the unsupported operation from the strategy.

Before freezing the strategy set, verify the internal operation-to-source map. Every operation with `retained_as_strategy` or `represented_as_implementation_of` must have qualifying support at the granularity claimed. Strategy-level ID set equality alone is insufficient.

Keep DOI and URL only in the evidence table. Exclude source IDs, DOI, URL, citation text, and bibliographic metadata from JSON.

Section 1 is an uncited audit index. Trace registered operations to final strategies through `final_ref`, and trace final strategies to sources through Section 2 `supported_strategy_ids`.


# Internal processing requirements

Extract transformation families and construct candidate principles internally. Use the operation registry to demonstrate coverage while keeping the final strategy library compact.

For each candidate principle determine:
- the structural feature being manipulated;
- the major structural degree of freedom that changes;
- representative implementations and directions;
- required structural context;
- preservation constraints;
- applicability conditions;
- direct structural or physicochemical consequences;
- supported downstream property effects, when relevant;
- context-dependent effects;
- major trade-offs and failure modes.

Assign exactly one `evidence_basis` representing the primary type of evidence supporting retention of the principle:
- `matched_molecular_pair_statistical_evidence`;
- `cross_series_medicinal_chemistry_evidence`;
- `series_level_transformation_evidence`;
- `structural_rationale`;
- `medicinal_chemistry_review_precedent`;
- `mechanistic_rationale`.

Definitions:
- `matched_molecular_pair_statistical_evidence`: an examined matched-pair or comparable dataset analysis supports the retained strategy at its claimed transformation-family scope across multiple compounds. A statistical result for one bounded edit does not support a broader card containing unrelated edits.
- `cross_series_medicinal_chemistry_evidence`: examined primary evidence from multiple independent medicinal chemistry series demonstrates the retained principle. A review that summarizes several series does not by itself establish this label.
- `series_level_transformation_evidence`: one or a few examined primary medicinal chemistry optimization series provide comparable analogue evidence for the retained transformation or bounded principle, but broad generality is limited. A synthetic-method paper that only demonstrates access to products does not qualify.
- `structural_rationale`: experimental structural or conformational evidence supports the principle through geometry, shape, preorganization, or related effects. Docking alone is insufficient.
- `medicinal_chemistry_review_precedent`: an examined peer-reviewed review, perspective, or authoritative source explicitly recognizes the retained principle at the scope claimed by the card. A review covering only one implementation cannot support an unrelated or substantially broader grouped strategy.
- `mechanistic_rationale`: scientific literature supports the underlying physicochemical or molecular rationale while direct medicinal chemistry evidence is limited.

This field is not a universal ranking of evidence strength. Additional supporting evidence may appear in the evidence table.

Assign `evidence_basis` at the scope of the complete strategy, not at the scope of its best-supported example. Strong evidence for one implementation does not upgrade unsupported implementations grouped into the same card.

Do not infer broad generality from one molecular pair, one chemical series, one biological target, one structural example, or one average matched-pair trend.

Merge candidate principles when:
- they manipulate the same major structural degree of freedom;
- they are alternative implementations or directions of the same principle;
- they pass every decision-equivalence test in Required level of concreteness;
- their applicability substantially overlaps;
- their preservation constraints substantially overlap;
- their major failure modes and trade-offs substantially overlap;
- keeping separate cards adds little decision value.

Split candidate principles when:
- they manipulate different structural degrees of freedom;
- topology differs fundamentally;
- they require independent primary edit decisions or different enumeration processes;
- the combined edit instruction becomes vague or internally inconsistent;
- differences in rationale, structural context, constraints, applicability, or failure modes require materially different medicinal chemistry decisions;
- a meaningful typical `risk_level` or `edit_size` cannot be assigned.

Do not split solely because the required motifs differ. Keep related motifs together when one design principle, edit instruction, applicability statement, and set of preservation constraints can describe them coherently.

Do not merge strategies merely because they affect the same property. Do not split strategies merely because their representative examples differ.

Normalize superficial wording differences before grouping. Treat reverse directions and close motif variants as implementations when they remain on the same design axis. Never use grouping solely to reduce the strategy count when it obscures chemically meaningful distinctions.

Freeze the final strategy ID set only after discovery, coverage auditing, grouping, splitting, evidence mapping, and deduplication are complete. Build the evidence table and JSON from the frozen set. If a late change is required, update the operation registry, refreeze the strategy set, and rerun all downstream checks.

Strategy field requirements:

- `required_motif`: define the structural situation needed to apply the principle. It may contain a bounded set of related motifs governed by the same design principle; motif variation alone does not require separate strategies. Keep it reusable but specific enough to prevent arbitrary application.
- `edit_instruction`: state which major structural degree of freedom may change, the permitted kinds of modification, and the important relationships that should be preserved. It must be actionable while remaining principle-level.
- `property_liability_or_mechanism`: state literature-supported medicinal chemistry problems or mechanisms that may motivate the transformation. Keep claims conditional. Use `[]` when no sufficiently general property-specific statement is needed or supported; cross-property coverage is not mandatory.
- `allowed_modification_scope`: use compact relevant terms such as `scaffold_core`, `ring_system`, `linker`, `side_chain`, `non_core_substituent`, or `whole_molecule_when_pharmacophore_allows`.
- `applicable_when`: state positive conditions under which application is chemically and medicinally reasonable.
- `preserve_constraints`: state only important features that normally should remain invariant, such as pharmacophoric groups, attachment identities, relative exit vectors, essential hydrogen-bonding atoms, formal charge, stereochemistry, or scaffold connectivity.
- `expected_directional_changes`: prioritize direct structural or physicochemical consequences. Use neutral descriptors for bidirectional strategies and do not add speculative downstream effects.
- `tradeoff_watchlist`: list only major strategy-specific risks.
- `strategy_tier`: assign exactly one of `core`, `exploratory`, or `special_case`. Tier reflects breadth of applicability, not evidence strength.
- `risk_level`: assign exactly one of `low`, `medium`, or `high` for a typical implementation.
- `edit_size`: assign exactly one of `small`, `medium`, or `large` based on typical graph impact, topology change, scaffold reorganization, and potential pharmacophore disruption.

Use `[]` rather than speculative or generic content when appropriate for:
- `property_liability_or_mechanism`;
- `expected_directional_changes`;
- `tradeoff_watchlist`;
- `enumeration_variants`.

Every strategy must contain at least one chemically meaningful `example_edit`. Use multiple examples only when needed to establish the coherent breadth of the principle. Every example must remain within the same major structural design axis.

Use `enumeration_variants` only for close variants of the same structural principle. Do not use it to hide a materially different operation that requires a separate strategy.

Before finalizing:
1. audit all 12 mandatory coverage areas;
2. assign a disposition to every registered operation family;
3. complete the operation-to-source map for every retained or represented operation;
4. inspect every retained strategy for missing adjacent concepts and incoherent grouping;
5. perform one final open-ended search using discovered terminology;
6. merge, split, add, or remove strategies as warranted;
7. freeze the strategy set only when `final_expansion_new_strategies=0`;
8. verify evidence scope, review depth, referential integrity, counts, and JSON validity.

Derive all reported counts from the completed operation table, evidence table, and frozen JSON strategy set.

Verify:
- every registered operation appears exactly once in Section 1;
- every operation with `retained_as_strategy` maps to one final strategy;
- every operation with `represented_as_implementation_of` maps to a final strategy whose scope genuinely contains it;
- every retained or represented operation has qualifying support in the internal operation-to-source map;
- multiple nonduplicate operations may map to one strategy only when the grouping criteria are satisfied;
- every grouped strategy has qualifying full-text support for its complete scope;
- every final strategy is represented by at least one retained or implementation row in Section 1;
- every final strategy appears in at least one qualifying Section 2 row;
- `union(non-none supported_strategy_ids) = JSON_strategy_ids`;
- `unsupported_final_strategy_ids=[]`;
- `unknown_supported_strategy_ids=[]`;
- `unsupported_mapped_operation_ids=[]`;
- no source limitation contradicts the scope credited to that source;
- each `evidence_basis` is justified at the scope of the complete strategy;
- strategy IDs and source IDs are unique;
- no redundant final principles remain;
- no final strategy is overly narrow, overly broad, or vague;
- examples remain within strategy scope;
- each strategy has a meaningful typical `risk_level` and `edit_size`;
- JSON is complete and parseable.

Correct every inconsistency before producing the final answer.


# Required output structure

The first non-whitespace line of the final answer must be exactly:

`## 1. Compact research and strategy audit`

Output only the following three sections. Do not add a report title, preamble, executive summary, separate strategy-summary table, or prose after the JSON block.

## 1. Compact research and strategy audit

Output a compact key-value block containing:

`search_scope:` major transformation concepts and source types

`sources:` sources_identified, sources_screened, sources_examined, sources_included, sources_used_directly, full_text_examined

`discovery:` open_discovery_completed=yes, seeded_gap_audit_completed=yes, open_ended_expansion_completed=yes

`coverage_audit:` areas_accounted=12/12, registered_seed_operations, registered_discovered_operations, all_gap_searches_completed=yes

`retained:` total_strategies, strategies_by_tier, strategies_by_evidence_basis

`disposition:` operations_examined, retained_as_strategy, represented_as_implementation_of, merged_into, excluded_too_narrow_or_series_specific, excluded_too_vague, excluded_out_of_scope, excluded_evidence_unverified

`compression:` operations_mapped_to_final_strategies, final_strategy_count, multiple_operations_may_share_strategy=yes

`final_expansion_new_strategies:` this must be 0 before finalization

`source_reconciliation:` evidence_table_rows, supported_strategy_id_union_count, final_strategy_count, unsupported_final_strategy_ids=[], unknown_supported_strategy_ids=[]

`evidence_coverage:` grouped_strategies_with_full_text_scope_support=X/Y, mapped_operations_with_qualifying_evidence=X/Y, unsupported_mapped_operation_ids=[], contradictory_source_support_rows=[]

`source_exclusion_audit:` blocked_sources=0; overlaps_detected=0; blocked_sources_used=0

`untracked_screening:` genuinely untracked exploration or none

`search_limitations:` one compact line

Then output the complete registered-operation disposition table:

| operation_id | discovered_operation | disposition | final_ref |
| ------------ | -------------------- | ----------- | --------- |

Use stable `GMCT-SEED-XX.YY` and `GMCT-DISC-XXX` identifiers. List each registered operation family exactly once.

Write `discovered_operation` as a compact, chemically meaningful transformation family or design-axis operation. It may be a bounded family and does not need to enumerate every atom-level variant.

Allowed `disposition` values:
- `retained_as_strategy`;
- `represented_as_implementation_of`;
- `merged_into`;
- `excluded_too_narrow_or_series_specific`;
- `excluded_too_vague`;
- `excluded_out_of_scope`;
- `excluded_evidence_unverified`.

For `retained_as_strategy` and `represented_as_implementation_of`, `final_ref` must be one final strategy ID. For `merged_into`, `final_ref` must identify the surviving registered operation or candidate principle. For exclusions, use a compact reason.

Do not create a separate final strategy merely to give every operation row a unique `final_ref`. Multiple coherent implementations should map to the same strategy.

## 2. Compact evidence

Output only this table:

| source_id | citation | evidence_and_supported_principle | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | -------------------------------- | ------------ | ---------------------- | ---------- |

Use stable source IDs such as `S01`, `S02`, and `S03`. Do not use ID ranges.

Every retained strategy must appear in at least one qualifying source row. The union of non-none `supported_strategy_ids` must exactly equal the final JSON strategy ID set.

State whether support applies to the complete grouped principle, a bounded transformation family, representative implementations, or only structural or mechanistic rationale. Do not imply that a narrow example validates every implementation in a grouped strategy.

For a source mapped to a grouped strategy, `evidence_and_supported_principle` must name the operation families it actually supports. If it supports only a subset, complementary rows must cover the remaining mapped operations. A limitation that disclaims the broader scope cannot coexist with credit for that unsupported scope.

Keep DOI and URL only in `citation`. Use `supported_strategy_ids=none` for metadata-only, secondary-citation-only, or background rows.

## 3. Final machine-readable JSON strategy library

End with exactly one complete valid 2-space-indented Markdown JSON block using this structure:

```json
{
  "target_property": "general_medicinal_chemistry_transformation",
  "library_name": "general_medicinal_chemistry_transformation_strategy_library",
  "library_version": "draft_v0.4",
  "description": "Compact literature-curated molecular transformation principles used in small-molecule medicinal chemistry during hit-to-lead and lead optimization.",
  "strategies": [
    {
      "strategy_id": "GMCT_001",
      "strategy_name": "",
      "strategy_tier": "core | exploratory | special_case",
      "evidence_basis": "matched_molecular_pair_statistical_evidence | cross_series_medicinal_chemistry_evidence | series_level_transformation_evidence | structural_rationale | medicinal_chemistry_review_precedent | mechanistic_rationale",
      "primary_edit_type": "",
      "required_motif": [],
      "edit_instruction": "",
      "property_liability_or_mechanism": [],
      "allowed_modification_scope": [],
      "applicable_when": [],
      "preserve_constraints": [],
      "expected_directional_changes": [],
      "tradeoff_watchlist": [],
      "risk_level": "low | medium | high",
      "edit_size": "small | medium | large",
      "example_edits": [
        {
          "from": "",
          "to": ""
        }
      ],
      "enumeration_variants": []
    }
  ]
}
```

Requirements:
- Do not add or remove JSON keys.
- Replace all placeholders.
- Each strategy must represent one coherent major structural design axis.
- Keep the final strategy set compact and nonredundant; do not generate one strategy per registered operation.
- Put close implementations and directions in `example_edits` or `enumeration_variants` when they satisfy the grouping criteria.
- Keep arrays concise and decision-relevant.
- `required_motif` must define meaningful structural prerequisites.
- `edit_instruction` must be actionable but principle-level.
- `applicable_when` must state positive applicability conditions.
- `preserve_constraints` must prevent unrelated or destructive edits.
- Use neutral expected-change descriptors for bidirectional strategies.
- Do not present context-dependent downstream effects as universal.
- Use empty arrays rather than speculative content where permitted.
- Do not fabricate strategies to increase count.
- Do not omit a materially distinct principle merely to decrease count.
- Output no prose after the JSON block.
