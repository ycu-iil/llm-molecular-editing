You are an expert in medicinal chemistry, particularly in ADME optimization, drug metabolism, CYP enzymology, microsomal stability, cheminformatics, and small-molecule hit-to-lead/lead optimization.

Important language requirement:
- Perform the search, reasoning, synthesis, and final output entirely in English.
- Use English search queries and English-language sources whenever possible.
- Do not output in any language other than English.

Your task is to conduct a literature-grounded deep research survey on molecular transformation strategies for improving human liver microsomal metabolic stability in small-molecule optimization.

# Mandatory source exclusions

The following 9 publications are blocked sources. This is a hard source-selection constraint and applies regardless of their relevance, evidence quality, or accessibility.

- Do not deliberately open, read, review, cite, quote, paraphrase, summarize, or rely on a blocked source. Bibliographic metadata may be inspected only as needed to determine that a search result is blocked.
- Do not include a blocked source in source counts, the evidence table, direct-evidence verification, strategy support, limitations, background discussion, or citation chaining.
- If a blocked source appears during discovery, discard it immediately and continue searching for independent, nonblocked evidence.
- If a permitted secondary source describes a result, molecular transformation, compound pair, table, figure, or conclusion originating from a blocked source, do not use that inherited material. The secondary source may be used only for claims independently supported by a nonblocked source.
- Do not treat a different URL, DOI resolver form, capitalization, punctuation, journal abbreviation, preprint, supplement, database record, or citation format as a different source. Match sources by normalized DOI and bibliographic identity.
- Before freezing the strategy library, normalize every included or cited DOI by removing resolver prefixes, converting to lowercase, and stripping surrounding whitespace or terminal punctuation. Compare the resulting identifiers against the blocklist.
- Any detected overlap invalidates finalization. Remove the source and every unsupported dependent claim or strategy, replace support only with genuinely independent evidence, then rerun all evidence mappings, counts, and consistency checks.
- The final source-exclusion audit must report exactly: `blocked_sources=9; overlaps_detected=0; blocked_sources_used=0`.

Blocked publications:
- `10.1016/j.bmcl.2008.09.048` — Moorjani et al., Bioorg. Med. Chem. Lett. 2008, 18, 5402–5405.
- `10.1016/j.bmcl.2014.08.008` — Robarge et al., Bioorg. Med. Chem. Lett. 2014, 24, 4714–4723.
- `10.1021/acs.jmedchem.5b01367` — Pennington et al., J. Med. Chem. 2015, 58, 9663–9679.
- `10.1021/acsmedchemlett.2c00055` — Sorrentino and Altman, ACS Med. Chem. Lett. 2022, 13, 707–713.
- `10.1021/jm070190p` — Doherty et al., J. Med. Chem. 2007, 50, 3515–3527.
- `10.1021/jm200893p` — Stepan et al., J. Med. Chem. 2011, 54, 7772–7783.
- `10.1021/jm3010724` — Cid et al., J. Med. Chem. 2012, 55, 8770–8789.
- `10.1021/jm4008642` — Stepan et al., J. Med. Chem. 2013, 56, 6985–6990.
- `10.1021/jm9005302` — Eldrup et al., J. Med. Chem. 2009, 52, 5880–5895.


# Target property

target_property: HLM_metabolic_stability

Focus on improving parent-compound stability in human liver microsomes, as reflected by increased compound remaining or half-life and reduced microsomal intrinsic clearance or metabolite formation.
Prioritize transformations that reduce CYP- or other microsomal-enzyme-mediated turnover under assay-relevant conditions.
Do not equate HLM stability with hepatocyte stability, plasma stability, CYP inhibition, in vivo clearance, or exposure. Distinguish intrinsic metabolic turnover from apparent stability affected by microsomal binding, solubility, precipitation, nonspecific adsorption, protein concentration, cofactors, incubation conditions, analytical recovery, or assay artifacts.


# Research objective

Conduct an evidence-based survey of medicinal chemistry strategies used to improve human liver microsomal metabolic stability.
The goal is to identify molecular transformation principles that are:
- supported by literature
- relevant to small-molecule hit-to-lead or lead optimization
- generalizable beyond a single narrow chemical series where possible
- expressible as concrete molecular modifications
- accompanied by known limitations and trade-offs

The final output will be used to construct a literature-curated molecular transformation strategy library. The resulting strategy cards may later be used to guide molecule-editing systems, so each strategy should be actionable as a molecular transformation. However, prioritize medicinal chemistry validity, evidence quality, practical usefulness, and context dependency over prompt-friendly generalities or overly simplified instructions.
Retain both useful higher-level medicinal chemistry strategies and concrete molecular transformations. A higher-level strategy may encompass multiple possible implementations, while a concrete strategy should describe one primary molecular-editing operation. Do not remove a useful higher-level strategy solely because one or more concrete implementations are also retained.


# Required level of concreteness

Avoid strategies that are only abstract property directions.
For example, the following are too abstract:
- "improve metabolic stability"
- "reduce clearance"
- "block metabolism"
- "avoid metabolic soft spots"
- "reduce CYP metabolism"
- "improve ADME"
- "reduce lipophilicity"

Translate abstract property directions into defensible molecular-transformation principles and concrete source-to-target operations derived from the literature search. Do not use a predetermined list of chemical examples as the strategy search space.

Distinguish operations that differ in what is changed, including deletion, masking, substitution, bioisosteric replacement, atom or bond editing, linker or ring editing, and conformational restriction. These operation types are non-exhaustive and must not be treated as a checklist of strategy families. In particular, treat functional-group deletion, masking, and replacement as distinct concrete operations when they produce different target motifs or materially different property changes, applicability conditions, or failure modes.

For every proposed strategy, include at least one concrete functional-group or substructure transformation in source-to-target form, with a concise statement of when it may help and when it may fail. A higher-level strategy may use representative, non-exhaustive implementations, but every independently applicable and mechanistically plausible concrete operation must also be considered for a standalone strategy card.


# Scope

Include medicinal chemistry strategies that improve HLM metabolic stability through changes in molecular structure, electronics, steric environment, physicochemical behavior, ionization state, topology, or conformation.
Cover strategies related to, but not limited to:
- metabolic soft-spot identification and modification
- aromatic, benzylic, allylic, aliphatic, and heteroatom-adjacent oxidation
- N- or O-dealkylation, oxidative deamination, N-oxidation, and S-oxidation
- hydrolysis of esters, amides, carbamates, lactones, lactams, and related motifs
- microsome-relevant conjugation when the assay conditions or cofactors support it
- steric shielding and electronic deactivation of labile sites
- functional-group and bioisosteric replacement
- fluorination, deuteration, branching, cyclization, and conformational restriction
- lipophilicity, pKa, flexibility, microsomal binding, and CYP-binding propensity
- reactive-metabolite risk, metabolic switching, and pathway-specific effects
- trade-offs with potency, permeability, solubility, safety, selectivity, CYP inhibition, hERG liability, and synthetic accessibility
- differences among HLM stability, recombinant CYP turnover, nonhuman microsomes, hepatocytes, plasma stability, in vivo clearance, and exposure

Prioritize human-liver-microsome-relevant mechanisms. Treat hepatocyte-specific, transporter-dependent, renal, biliary, plasma-stability, and exposure mechanisms as secondary context unless they directly support an HLM-relevant transformation.
The list above is intended to define the search space, not to predetermine the final strategy categories. The final strategy cards should be derived from the literature and may merge, split, rename, or add categories as appropriate.
Do not create strategy cards merely because a topic is listed in the Scope. Each final strategy must be supported by concrete molecular transformations and cited sources.


# Search sequence and open-ended discovery

Use three complementary search passes and build the candidate set from their union:
1. Open discovery: first perform broad, literature-led discovery without treating prompt-provided concepts, pathways, motifs, or operations as the candidate taxonomy. Extract the terminology, liability families, design principles, and transformations used by the literature itself.
2. Seeded gap audit: next use the non-exhaustive seeds below to identify omissions and perform targeted searches for uncovered areas.
3. Open-ended expansion: finally search beyond both the initial literature map and the prompt seeds using newly discovered terminology, metabolites, enzyme contexts, review references, citation chaining where available, related soft-spot families, and adjacent operation classes.

The prompt-provided seeds are a coverage floor, not a boundary, taxonomy, final-strategy list, or stopping rule. Do not infer that an unlisted pathway, motif, or operation is out of scope. Add relevant unlisted families discovered in any pass to the same coverage and operationalization audit as listed families.

Use the following higher-level design principles as mandatory, non-exhaustive search seeds:
- identify and delete, replace, shield, or electronically deactivate a metabolic soft spot
- reduce aromatic, benzylic, allylic, aliphatic, or heteroatom-adjacent oxidation
- reduce N-dealkylation, O-dealkylation, oxidative deamination, N-oxidation, or S-oxidation
- reduce hydrolysis of esters, amides, carbamates, lactones, or related motifs
- reduce microsome-relevant conjugation when the pathway and cofactors are supported
- reduce excessive CYP-binding propensity or lipophilicity without destroying target potency
- alter pKa, ionization, flexibility, or conformation to reduce productive metabolic binding
- block a rate-limiting soft spot with an isotope or substituent while checking metabolic switching

For each seed and each literature-discovered principle, search and decide whether to retain the higher-level strategy, concrete implementations, both, or neither. Retain both when broad generalization and an independently applicable edit are useful; do not retain either solely because it was seeded.

Use the following structural families as mandatory, non-exhaustive gap-audit seeds:
- electron-rich and oxidation-prone arenes or heteroarenes
- benzylic, allylic, aliphatic, and heteroatom-adjacent C-H sites
- O-alkyl ethers and N-alkyl amines
- primary, secondary, and tertiary amines
- esters, amides, carbamates, lactones, lactams, and other hydrolysis-prone motifs
- thioethers and other oxidizable sulfur motifs
- phenols, catechols, anilines, and other conjugation-prone motifs
- carbonyl groups susceptible to reductive or oxidative metabolism
- flexible side chains and linkers
- lipophilic or highly aromatic scaffolds associated with CYP binding

For each applicable listed or literature-discovered family, investigate distinct operation classes including deletion, masking, substituent modification, isotope substitution, atom replacement, functional-group or bioisosteric replacement, linker or ring editing, scaffold simplification, cyclization, and conformational restriction. Treat these as non-exhaustive search dimensions, not a Cartesian product or final taxonomy. Search plausible combinations, add discovered motifs and operations, retain weak-evidence candidates conservatively, reject only chemically or mechanistically indefensible combinations, and do not skip an applicable family.

At minimum, explicitly search and audit the following non-exhaustive concrete-operation seeds, while also adding operations discovered outside this list:
- [STAB-SEED-01] aryl H-to-F, H-to-Cl, H-to-CN, aryl CH-to-ring N, and electron-rich aryl-to-heteroaryl replacement, including all nonequivalent regiochemical implementations that preserve the required attachment vectors
- [STAB-SEED-02] benzylic CH2-to-CF2, CH2-to-CMe2, CH2-to-carbonyl, CH2-to-heteroatom, cyclopropyl replacement, and benzylic-center deletion
- [STAB-SEED-03] allylic or aliphatic soft-spot fluorination, deuteration, branching, methylation, cyclization, and carbon deletion
- [STAB-SEED-04] O-alkyl ether-to-carbon-linked analogue, fluoroalkyl ether, cycloalkyl ether, carbamate, heteroaryl ether, or other O-dealkylation-resistant replacement
- [STAB-SEED-05] N-alkyl amine-to-cyclic amine, sterically hindered amine, amide, carbamate, sulfonamide, or dealkylated analogue
- [STAB-SEED-06] oxidation-prone amine deletion, pKa attenuation, alpha-carbon substitution, and oxidative-deamination-resistant replacement
- [STAB-SEED-07] ester-to-amide, carbamate, ether, ketone, oxadiazole, triazole, or other hydrolysis-resistant isostere
- [STAB-SEED-08] hydrolysis-prone amide or carbamate steric shielding, electronic tuning, reverse amide, heterocycle replacement, or deletion
- [STAB-SEED-09] thioether-to-sulfone, sulfoxide, ether, carbon linker, or heteroaryl replacement
- [STAB-SEED-10] phenol, catechol, or aniline deletion, masking, steric shielding, electronic tuning, or bioisosteric replacement
- [STAB-SEED-11] flexible-side-chain or linker shortening, atom deletion, bond-order editing, cyclization, ring fusion, and conformational restriction
- [STAB-SEED-12] saturated carbocycle or heterocycle ring contraction, ring expansion, ring-atom replacement, and matched-pair ring replacement when these may remove or shield a metabolic soft spot or reduce lipophilicity while preserving required attachment identities and relative vectors
- [STAB-SEED-13] lipophilicity reduction by carbon-to-heteroatom replacement, aryl-to-heteroaryl replacement, alkyl trimming, or polar-group installation when permeability and binding permit

Before targeted seed searches, expand every parent alternative in textual order into atomic children such as STAB-SEED-01.01. Each child has one source motif, named target motif or tightly bounded class, and primary operation; split comma, semicolon, "and", "or", and slash alternatives unless bounded enumeration applies. Create a child before searching for every explicit or already bounded operation, regardless of whether evidence is later found. Assign each residual open-ended alternative a stable STAB-OPEN-001-style reference, search it, then instantiate named or bounded children. The no-atomic-child rule applies only to that residual directive, never an entire parent or explicit deletion, masking, isotope substitution, atom/functional-group replacement, linker/ring edit, or named target. Parent and STAB-OPEN IDs are invalid disposition rows.

Give discovered operations stable STAB-DISC-001-style IDs. Never renumber or delete finalized child or DISC IDs. Every atomic seed child and discovered operation appears exactly once in Section 1's disposition table.

Audit the four saturated-ring operations above as separate operation-level items; retaining one does not cover the others. For each of ring contraction, ring expansion, ring-atom replacement, and matched-ring replacement, perform a targeted literature search and assign either a retained standalone strategy_id, an exact_duplicate_of strategy_id, or one allowed exclusion reason. Distinguish endocyclic heterocycle ring-size editing from resizing an exocyclic cycloalkyl ether substituent. A five-to-four-membered saturated O-heterocycle contraction, a carbocycle-to-heterocycle atom replacement, and branching of a ring substituent are different operations and must not be merged.

Treat each different source motif, target motif, metabolic pathway, or primary operation as a separate candidate. Do not collapse alternatives into one concrete strategy. The list is a mandatory coverage floor, not an exhaustive search space; open discovery and expansion must continue to identify and retain additional plausible operations.

For steric-shielding operations, distinguish mono-substitution, geminal substitution, branching, and ring closure when they are materially different implementations. Use bounded enumeration only for close variants of the same operation at the same grounded site.

Do not promote a single-series transformation into a mandatory strategy merely because it reproduces one reported compound. In particular, do not treat installation of a hydroxyl group or a specific ring-to-ring replacement as intrinsically stabilizing; retain it only when the literature search supports a transferable HLM mechanism and encode context dependence and trade-offs conservatively.


# Important distinctions

Please explicitly distinguish:
1. Strategies likely to reduce intrinsic human-liver-microsomal turnover.
2. Strategies that may improve apparent compound remaining but are confounded by binding, solubility, precipitation, adsorption, cofactors, incubation conditions, analytical recovery, or nonenzymatic instability.
3. Strategies that reduce oxidative versus hydrolytic versus conjugative metabolism.
4. Strategies that reduce one pathway but may cause metabolic switching to another.
5. Strategies supported by direct HLM evidence versus recombinant CYP, nonhuman microsome, hepatocyte, in vivo, metabolite-identification, or physicochemical proxy evidence.
6. Strategies that affect HLM stability versus those affecting hepatocyte disposition, plasma stability, distribution, excretion, or exposure only.
7. Strategies that are context-dependent or risky.
8. Strategies that are better treated as design guardrails rather than direct transformation strategies.


# Exclusion criteria

Exclude a concrete molecular operation only when at least one of the following applies:
- it cannot be expressed as a chemically defined source-to-target transformation
- it has no plausible connection to HLM turnover through evidence, physicochemical rationale, medicinal chemistry precedent, or a literature-grounded mechanism
- it is an exact operational duplicate of a retained strategy
- it is chemically invalid or cannot produce a meaningful molecular structure
- it concerns formulation, synthesis-route optimization, or exposure-only advice rather than molecular structure optimization
- it is a prodrug operation that cannot be cleanly separated as a special case from intrinsic HLM stability of the parent compound
- it is only an assay-interpretation guardrail and does not itself define a molecular transformation
- it concerns plasma stability, distribution, renal or biliary clearance, or transporter effects without an HLM-relevant mechanism
- it applies only to peptides, cyclic peptides, macrocycles, PROTACs, or beyond-Rule-of-5 molecules and cannot be transferred to the intended small-molecule scope or retained as a clear special case
- after targeted searches for the exact operation, a chemically close operation or bounded family, and an applicable metabolic mechanism or medicinal-chemistry precedent, no qualifying source supports even mechanistic_hypothesis

Do not exclude a chemically defined operation merely because it is reported for one target or narrow series, lacks direct HLM evidence, is supported only by a proxy or computational result, risks metabolic switching, is context-dependent, has important trade-offs, or has uncertain success probability. Retain it with conservative evidence and priority labels. Vague claims remain excluded until translated into a specific higher-level molecular design principle or concrete molecular operation.

Assay interpretation alone is a guardrail, not a molecular-transformation strategy. Do not retain a card whose edit_instruction is to run or confirm an HLM assay, confirm microsomal binding or solubility, perform metabolite identification, adjust incubation conditions, or edit an unspecified assay liability. required_motif must be structural; put assay evidence in applicable_when only when it positively identifies a chemically defined edit.


# Literature search and screening transparency requirements

Report search breadth and source selection. Prospectively track identified, screened, examined, included, and excluded sources when practical. Report only directly tracked counts; never estimate or reconstruct them from results, memory, citations, or cited-source totals. Mark relevant untracked exploration, screening, or exclusions as "not prospectively tracked".

Use the following source-depth labels:
- "full-text examined": the full paper, review, or book chapter was examined sufficiently to extract detailed strategy evidence
- "abstract/figure examined": the abstract or an accessible figure or result excerpt was examined and explicitly supports the limited claim assigned to it
- "metadata screened": only the title, bibliographic metadata, search-result snippet, or similar discovery material was used
- "secondary citation only": the source was identified through another paper or review but not independently examined in detail

Do not overstate the depth of source review. If only an abstract or accessible figure was examined, use abstract/figure examined; if only discovery material was seen, use metadata screened.

The final report should make clear the difference between:
1. sources found during the search,
2. sources screened,
3. sources examined in detail,
4. sources included in the evidence table,
5. sources actually used to support final strategy cards.

Do not add rows for sources that were screened but not included. Record genuinely untracked early-stage screening only in the compact `untracked_screening:` line.


# Citation and local-reuse requirements

Cite every evidence claim in prose and human-readable tables with explicit source IDs such as [S01] or [S04, S07]; ranges such as [S01-S07] are forbidden. Platform citation tokens may supplement but never replace source IDs and need not be removed.
Every cited source_id must appear in the evidence table. Each supporting source needs stable source_id, citation, review_depth, and supported_strategy_ids. Section 1 is an uncited audit index: trace retained rows via final_ref to Section 2 supported_strategy_ids; narrative claims and Section 2 still require citations. Keep raw URLs out of prose; put DOI and URL only in the evidence table. Exclude source IDs, supporting IDs, DOI, URL, and citation text from JSON.


# Internal processing requirements

Extract principles and select strategies internally; output no separate extraction or candidate-selection tables. Distinguish direct HLM from proxy evidence, transformations from descriptor trends, general from context-dependent strategies, and intrinsic microsomal turnover from assay artifacts or non-HLM disposition.

Favor coverage: retain every defined, nonredundant operation with a plausible literature-grounded metabolic-stability mechanism across all evidence_basis levels. Use exploratory or special_case plus concise applicability, constraints, trade-off, and risk fields when success is uncertain. Keep useful higher-level principles and their concrete implementations; remove vague, non-actionable, guardrail-only, formulation, oral-only, and main-library prodrug advice. Prompt wording alone never justifies retention.

Do not merge concrete edits by shared rationale alone. Each concrete card has one primary operation; a coherent higher-level card may summarize representative implementations. Higher-level mention or examples never represent concrete edits: retain both levels. Merge concrete candidates only when source motif, target motif, and primary operation match and differences are merely wording or superficial substituent examples.

Deduplicate concrete candidates by normalized signature: source motif, target motif or bounded class, primary operation, attachment pattern, and applicability constraints. Normalize synonyms such as delete/remove/trim. Identical signatures are exact duplicates: retain one canonical ID and mark others exact_duplicate_of. Never merge different targets, attachments, sites, or applicability.

After initial selection, audit every retained higher-level strategy, included source, and transformation named in any card field or source principle. Enumerate each represented concrete operation and retain it with evidence_basis, merge only an exact duplicate, or apply an allowed exclusion. Higher-level containment never exempts review.

Apply the audit recursively to every discovered principle, family, operation, synonym, or adjacent family with targeted searches and concrete-implementation review. One implementation does not complete a family; continue until another targeted pass finds no materially new supported operation.

Retain an independent operation supported by direct HLM evidence, an experimental metabolism proxy, literature-grounded physicochemistry, medicinal chemistry precedent, or a defensible reviewed metabolic mechanism. Lack of direct HLM evidence, recurrence, or a matched pair alone is not exclusion; retain plausible weak or narrow operations as exploratory or special_case.

direct_HLM is an optional highest-confidence label, not a retention requirement, search priority, or coverage criterion. Do not sacrifice candidate discovery, family coverage, or strategy retention to obtain or verify direct_HLM. A final library with direct_HLM=0 is valid.

Assign the strongest qualifying evidence_basis at its permitted granularity. direct_HLM requires a detailed primary exact-edit result with comparable parent/child HLM compound remaining, half-life, or intrinsic clearance, plus endpoint, units, values, conditions, and direction. Reviews, abstracts, metadata, recombinant CYP, nonhuman microsomes, hepatocytes, in vivo clearance, or metabolite identification cannot establish direct_HLM. metabolism_proxy may use an exact or chemically close experimental metabolism result from those proxy systems. physicochemical_rationale may use measured or established property evidence for a bounded family; medicinal_chemistry_heuristic may use a review-supported bounded family; mechanistic_hypothesis may use an applicable reviewed metabolic mechanism. Related edits never upgrade this one.

Reviews cannot support direct_HLM but may support lower labels at family or mechanism level. Verify the exact edit and HLM endpoint in the primary article; otherwise downgrade and record the failed verification in Section 2 limitation.

Absence of exact-operation evidence alone is never an exclusion reason. If any qualifying source supports the bounded transformation family or an applicable mechanism, retain the operation as exploratory or special_case at the lowest defensible evidence_basis.

Separate deletion, masking, and replacement when target, property effect, applicability, or failure mode differs materially. Split chemically distinct targets joined by "or" unless they are true close variants of one operation.

For concrete cards, strategy_name and primary_edit_type each denote one operation without "or" or slash alternatives; every example_edit instantiates that source-to-target class. Shared rationale or source motif does not justify combining targets.

Open-ended targets such as `metabolically stable analogue`, `blocked soft spot`, `hydrolysis-resistant replacement`, or unspecified `heterocycle` are search directives, not valid atomic targets. Perform targeted literature searches to replace each with a named target motif or tightly bounded chemically coherent class; split multiple resulting motifs into separate atomic operations and cards. Target broadness is an unfinished search/atomization problem, never by itself excluded_mechanistically_indefensible. Do not finalize until every such target is either concretized and split as needed or resolved by the following no-atomic-child rule. If the required exact, close/family, and mechanism/precedent searches yield no named or tightly bounded target, record the residual directive in `search_limitations` as resolved with no atomic child generated; exclude only that directive from atomic counts and do not let it block completion. Lack of qualifying evidence never permits this shortcut for a chemically defined operation: register that operation and apply an allowed disposition after the required searches.

Apply the following atomicity failure rules to every concrete strategy before finalization; higher-level strategies are exempt only where explicitly stated:
- A concrete strategy_name must not join alternative source motifs, target motifs, or primary operations with "or", a slash, or an open-ended phrase such as "and related replacements".
- required_motif must describe one source motif plus only the smallest local environment needed for site selection. A phrase such as "C-H or methyl", "substituent or scaffold", or "side chain or linker" is not one source motif.
- edit_instruction must specify one source-to-target operation. Substituent pruning and ring contraction, linker shortening and heteroatom replacement, H-to-substituent installation and alkyl-to-fluoroalkyl replacement, and donor installation and acceptor repositioning are distinct operations.
- Every concrete example_edit instantiates the same operation. Do not use vague targets such as "metabolically stable analogue", "blocked soft spot", or "optimized heterocycle" without a named motif or bounded class.
- A concrete strategy_id may be the retained disposition for multiple registry rows only when those rows are exact operational duplicates with the same source motif, target motif, primary operation, attachment pattern, and applicability constraints. Otherwise split the strategy.

Validate source/target valence and attachments. Preserve atom and attachment counts unless intentionally changed; define every attachment-sensitive isostere and ring/linker edit without over-substitution or ambiguous R-group placement.

Cross-check atomic dispositions and JSON one-to-one: every concrete card maps to one canonical retained operation and vice versa. If nonduplicate rows map to one card, or one card spans nonduplicate operations, split it.

Before rendering evidence or JSON, finalize and deduplicate higher_level_ids and atomic dispositions, then freeze `frozen_strategy_ids = set(higher_level_ids) union set(final_ref for rows with disposition=retained_strategy_id)`. Render JSON only for this set; never add, rename, split, or merge during JSON writing. For late changes, update the registry, refreeze, and rerun downstream checks.

Assess saturation per Scope-, literature-, and higher-level-derived family, never globally. For each, track search, evidence, retained abstraction levels, and evidence-based merges or exclusions.

Expansion requires new targeted searches for uncovered families and higher-level strategies lacking concrete cards; reclassification or rereading alone is insufficient.

Continue until another family-by-family pass finds no materially new independent strategy supported by evidence, precedent, or defensible mechanism. Maximize useful coverage, not count; reject redundancy, vagueness, and indefensible mechanisms.

Mandatory completion gate:
- Maintain a registry of every seed child, discovered operation, concrete implementation inside higher-level cards, and gap-derived family. Each ends as retained_strategy_id, exact_duplicate_of, excluded_chemically_invalid, excluded_mechanistically_indefensible, excluded_evidence_unverified, or excluded_out_of_scope; output it compactly in Section 1.
- Reconcile all 13 seed parents and every textual alternative before completion. Every explicit named or bounded alternative maps to at least one atomic child, every STAB-OPEN directive maps to one or more atomic children or a valid no-atomic-child resolution, and every parent prefix STAB-SEED-01 through STAB-SEED-13 appears in the atomic table. A missing parent, alternative, or directive fails completion.
- No STAB regression-anchor set is defined for this version; report regression_anchors_accounted=0/0 and do not invent anchors.
- A family is incomplete while any entry is unsearched, unreviewed, or undisposed; family cards or examples do not cover other operations.
- A broad target class is incomplete until targeted search yields named or tightly bounded target motifs and each is separately dispositioned, or the no-atomic-child resolution rule above is satisfied. Do not use excluded_mechanistically_indefensible solely because a target is broad.
- An excluded_evidence_unverified entry is incomplete unless targeted searches were completed for the exact operation, a chemically close operation or bounded family, and an applicable physicochemical mechanism or medicinal-chemistry precedent. Absence of exact-operation evidence alone is invalid.
- After discovery, target-search every seed family. Also target-search each uncovered operation and higher-level card lacking a concrete implementation, using operation terms and citation chaining where available.
- For uncovered gaps, never retain a single example edit merely to match; target-search its generalized family and disposition transferable operations. Rejecting only the example edit is insufficient.
- For a strategy labeled direct_HLM, complete every verification field from a primary result. If inaccessible or unverified, downgrade and record the failure in the supporting Section 2 limitation; do not continue primary-result verification at the expense of candidate discovery or family coverage. Empty or uncertain fields forbid direct_HLM, and direct_HLM=0 is acceptable.
- Before freezing, ensure every proposed strategy has a qualifying mapped source and no evidence_basis exceeds its support.
- After all dispositions, run one more open-ended pass with discovered terms; register new families/operations and repeat applicable work.
- Freeze only after signature deduplication and complete dispositions. Build evidence and JSON from the frozen registry; JSON-only strategies fail completion.
- Completion requires all dispositions and targeted searches, zero new operations in the final pass, complete parseable JSON, and all referential/arithmetic checks. Counts, time, sources, length, or one representative card never substitute.
- Under context limits, compress prose and evidence cells; never skip searches, leave entries undisposed, or discard retained distinct strategies.
- After freezing, internally render both tables and complete JSON, parse it, and regenerate until every cross-artifact check passes.
- Render the final answer or claim saturation only after complete internal artifacts pass search, disposition, evidence, deduplication, parse, and cross-artifact checks.

Perform selection, splitting, abstraction, and deduplication internally and apply them directly to the registry and JSON; output no separate tables or sections. Merge higher-level conceptual duplicates, but retain higher-level and concrete cards together when they serve different abstraction levels. Concrete strategies remain separate when transformation, motif, mechanism, endpoint type, applicability, failure mode, or major trade-off differs. In particular, do not merge conformational restriction, linker shortening, linker heteroatom replacement, side-chain cyclization, or scaffold trimming merely because they share a rationale.

Internal evidence-grounding audit:
Before freezing or generating JSON, audit each retained strategy's evidence_basis against qualifying support at its permitted granularity, and map every proposed ID to sources.
Do not output this map separately. Every strategy needs a qualifying source whose Section 2 supported_strategy_ids includes it and supports the exact operation, close operation, bounded family, or applicable metabolic mechanism at the assigned basis. A review may support multiple operations only when its family/mechanism applies; label this limitation and never imply exact matched-pair evidence. Generic metabolism background is insufficient.

Qualifying support may be full-text examined or abstract/figure examined. The latter must explicitly identify the operation or bounded principle and claimed evidence type, cannot support absent details, and must state abstract/figure only in limitation. Metadata screened and secondary citation only aid discovery but cannot support strategies:
- direct_HLM requires the exact-operation primary-result verification specified below.
- metabolism_proxy requires experimental recombinant-CYP, nonhuman-microsome, hepatocyte, in vivo-clearance, or metabolite-identification evidence for the exact or chemically close operation.
- physicochemical_rationale requires measured or established property evidence connecting the bounded transformation family or defined source-to-target property change to metabolic-stability-relevant physicochemistry.
- medicinal_chemistry_heuristic requires an examined review or source that supports the bounded operation family as recognized medicinal-chemistry practice.
- mechanistic_hypothesis requires an examined source connecting the bounded family to an applicable metabolic mechanism; the exact edit need not be reported and limitation must say mechanistic support.

If support fails the current evidence_basis, seek accessible support and downgrade only when a lower basis is met. Use excluded_evidence_unverified only after the exact-operation, close/bounded-family, and mechanism/precedent searches all fail to support even mechanistic_hypothesis. `no exact examined support` alone is never valid. If any level provides qualifying support, retain the strategy at the lowest defensible basis. Never assign unrelated support to satisfy set equality.

When material, encode weak/indirect or non-HLM support, assay confounding, metabolic switching, exploratory status, and prompt-example dependence in the evidence limitation or relevant JSON fields.

Before finalizing, perform a referential-integrity and count audit over the completed atomic disposition table, evidence table, and JSON library:
- Every cited source_id exists exactly once in the evidence table; every non-none supported_strategy_id exists in the final JSON. Qualifying support uses only full-text examined or abstract/figure examined rows.
- Enumerate IDs explicitly; ranges such as [S01-S07], HLM_STAB_020-023, or STAB-SEED-01.01-.03 are invalid.
- Verify `union(non-none supported_strategy_ids) = frozen_strategy_ids` and report `unsupported_frozen_strategy_ids=[]` and `unknown_supported_strategy_ids=[]`.
- Derive every count from the final artifacts. Verify sources_included=evidence rows, sources_used_directly=rows with non-none support, and review_depth subtotals=sources_included.
- Verify `concrete_candidates_examined = concrete_retained + exact_operational_duplicates_merged + excluded_chemically_invalid + excluded_mechanistically_indefensible + excluded_evidence_unverified + excluded_out_of_scope`; exclude higher-level cards.
- Verify evidence_basis concrete subtotals=concrete_retained and retained_higher_level+concrete_retained=total JSON strategies.
- Verify `JSON_strategy_ids = frozen_strategy_ids = higher_level_ids union retained_atomic_final_refs`; every retained atomic row maps to JSON and every concrete JSON card maps back to one retained atomic row.
- Require unique source IDs, strategy IDs, and concrete operation signatures; `duplicate_final_operation_signatures=[]`. Every enumerated field uses one allowed value.
- Verify the seed reconciliation independently of strategy counts: the atomic table contains all 13 STAB-SEED parent prefixes, every explicit seed alternative is represented by an atomic child, every expanded STAB-OPEN directive maps to its generated children, and every valid no-child STAB-OPEN directive is listed in the `operations:` line. Do not infer seed completeness from `all_prompt_seed_targeted_searches_completed=yes` alone.
- Verify `regression_anchors_accounted=0/0`; no separate STAB regression-anchor set is defined.
- Platform citation tokens are allowed in the human-readable report and ignored by these checks.
- Fail if an excluded_evidence_unverified row lacks all three searches, or any atomic operation/card retains an unspecified target. If any equality, uniqueness, or JSON parse check fails, correct the artifacts and rerun the whole audit; never patch only aggregate counts.

Correct every inconsistency before producing the final answer.

# Required output structure

The first non-whitespace line of the final answer must be exactly `## 1. Compact research and operation audit`. Do not output a report title, preamble, or any text before it.

Output only these three sections; omit executive summary, strategy-summary table, and separate risk/trade-off section.

## 1. Compact research and operation audit

Output only the compact key-value block and atomic disposition table; omit search narrative, family ledger, source-screening table, and qualitative exclusion bullets.

The key-value block must contain no more than 11 compact lines and must include:
- `search_scope:` major concepts and source types in one line
- `sources:` sources_included, sources_used_directly, and full_primary_results_examined
- `operations:` seed_parents_accounted=13/13, regression_anchors_accounted=0/0, prompt_seed_children_audited, discovered_operations_audited, explicit_seed_alternatives_registered=yes, resolved_no_atomic_child_directives=[every valid STAB-OPEN reference or none], and all_prompt_seed_targeted_searches_completed=yes
- `retained:` higher_level_ids=[every higher-level strategy ID], retained_higher_level, concrete_retained, and concrete_retained_by_evidence_basis
  Enumerate higher_level_ids without ranges; use `higher_level_ids=[]`. Its length equals retained_higher_level, and concrete_retained equals the evidence_basis subtotal. All unlisted JSON strategies are concrete; no implicit or post hoc exemption.
- `disposition:` concrete_candidates_examined, exact_operational_duplicates_merged, excluded_chemically_invalid, excluded_mechanistically_indefensible, excluded_evidence_unverified, and excluded_out_of_scope
- `higher_level_without_concrete:` count
- `final_expansion_new_operations:` count; this must be 0 before finalization
- `candidate_equation:` concrete_candidates_examined = concrete_retained + exact_operational_duplicates_merged + excluded_chemically_invalid + excluded_mechanistically_indefensible + excluded_evidence_unverified + excluded_out_of_scope
- `source_reconciliation:` sources_included, sources_used_directly, evidence-table row count, supported_strategy_id union count, frozen_strategy_id count, unsupported_frozen_strategy_ids=[], and unknown_supported_strategy_ids=[]
- `source_exclusion_audit:` blocked_sources=9; overlaps_detected=0; blocked_sources_used=0
- `untracked_screening:` only genuinely untracked screening stages, or none
- `search_limitations:` one compact line

Then output the complete atomic operation disposition table:
| operation_id | atomic_operation | disposition | final_ref |
| ------------ | ---------------- | ----------- | --------- |

Write atomic_operation as `source_motif -> named_target_motif_or_tightly_bounded_class; primary_operation`, one operation per row. disposition is only retained_strategy_id, exact_duplicate_of, excluded_chemically_invalid, excluded_mechanistically_indefensible, excluded_evidence_unverified, or excluded_out_of_scope. final_ref is the retained/duplicate ID or compact exclusion reason. For excluded_evidence_unverified, use `exact+family+mechanism searched; no qualifying support`; `no exact examined support` is forbidden.
Do not add source IDs to atomic-table rows; use final_ref and the Section 2 supported_strategy_ids mapping for evidence traceability.

List every finalized atomic STAB-SEED child and STAB-DISC ID exactly once; parents, provisional directives, aggregates, higher-level cards, or examples do not substitute. Derive counts and candidate equation from this table. Finalize only with all seed searches complete and `all_prompt_seed_targeted_searches_completed=yes`.

## 2. Compact evidence

Output only the compact source table and, when applicable, the direct-evidence verification table. Do not add narrative source summaries.

Use stable source_id values such as S01, S02, and S03:
| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | ---------------------- | ------------ | ---------------------- | ---------- |

endpoint_and_support compactly states source type, endpoint class, and exact supported operation/principle, e.g. `primary article; direct HLM; amide N-methylation`. review_depth is full-text examined, abstract/figure examined, metadata screened, or secondary citation only. The last two require supported_strategy_ids=none and support no strategy. Enumerate IDs without ranges; use none for background.

Populate supported_strategy_ids only from the completed support map. Each ID asserts support for its evidence_basis. For abstract/figure evidence, limitation states abstract/figure only and claims no absent detail; state all indirect, family-level, mechanistic, or other limits without implying exact or direct evidence. Every frozen higher-level and concrete ID appears in at least one row, and the union equals frozen_strategy_ids exactly with no missing, unknown, rejected, or duplicate-candidate IDs.

Recompute the union from final cells. For missing frozen IDs, return to search and evidence_basis; provide qualifying support or remove the strategy before refreezing, never patch with unrelated citations.

If one or more final strategies are assigned direct_HLM, output one verification row per such strategy:
| strategy_id | exact_operation | primary_source_and_location | HLM_endpoint_units_and_conditions | parent_to_child_values | direction_verified | full_primary_result_examined |
| ----------- | --------------- | --------------------------- | --------------------------------- | ---------------------- | ------------------ | ---------------------------- |

primary_source_and_location gives source_id and a precise result location; the endpoint cell gives compound remaining, half-life, or intrinsic clearance with units and comparable assay conditions; parent_to_child_values gives both values. direction_verified and full_primary_result_examined are yes. Unknown, unverified, review/abstract-only, or proxy evidence requires downgrade. Row count and ID set exactly match JSON direct_HLM strategies.

If no final strategy qualifies as direct_HLM, do not output an empty verification table. Output exactly one line: `direct_HLM: 0; no strategy met the primary-result verification criteria.`

Never invent references. Mark uncertain DOI/bibliography as needs verification only in this table; write no DOI found when absent. Keep useful DOI/URL in citation only, and exclude DOI, source IDs, URLs, and citation text from JSON.

## 3. Final machine-readable JSON strategy library

End Section 3 with exactly one Markdown json block containing only one complete, valid, 2-space-indented JSON object; no minification or sentinel lines. Include only final actionable strategies after deduplication, splitting, and evidence audit.

Exclude guardrails, assay advice, non-HLM disposition-only or formulation/prodrug approaches, vague or rejected candidates, citation/evidence metadata other than evidence_basis, and required_input_context.

Use the following structure:
```json
{
  "target_property": "HLM_metabolic_stability",
  "library_name": "HLM_metabolic_stability_strategy_library",
  "library_version": "draft_v0.3",
  "description": "LLM-ready molecular transformation strategy library for improving human liver microsomal metabolic stability of small molecules in hit-to-lead and lead optimization.",
  "strategies": [
    {
      "strategy_id": "HLM_STAB_001",
      "strategy_name": "",
      "strategy_tier": "core | exploratory | special_case",
      "evidence_basis": "direct_HLM | metabolism_proxy | physicochemical_rationale | medicinal_chemistry_heuristic | mechanistic_hypothesis",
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
- Output exactly one complete, valid, 2-space-indented Markdown json block, with no prose immediately around it and no non-JSON content inside.
- Build the most comprehensive nonredundant supported or mechanistically motivated library; counts are never targets or stopping rules. Finalize only after all dispositions, regression checks, and a zero-new-operation expansion pass.
- Retain useful higher-level cards and every distinct plausible concrete operation across allowed evidence_basis levels. Higher-level containment or shared rationale never replaces or merges concrete operations.
- Enforce the canonical atomicity, signature-deduplication, registry-freeze, evidence, and one-to-one Section 1 mapping rules above. Correct and refreeze before rendering if drafting exposes an error.
- Use one representative example_edit per strategy unless a second example is essential to define the strategy. Higher-level strategies may use a non-exhaustive implementation; concrete strategies must use an example of their single primary operation.
- Example edits must be concrete functional-group, substructure, scaffold, linker, ring-system, stereochemical, or substituent transformations.
- Do not include vague example edits such as "improve the property", "optimize the molecule", "add favorable groups", or "reduce liability".
- Keep each non-example array to the smallest decision-relevant set, normally one or two items. Use compact phrases and do not repeat the same rationale, applicability condition, or caution across multiple fields.
- strategy_tier is editing priority, not evidence strength. strategy_tier, evidence_basis, and required_motif are mandatory; evidence_basis contains no citation metadata.
- Higher-level required_motif may name a verifiable class. Concrete required_motif names the source motif plus the smallest distinguishing local environment; do not select the strategy when the motif is absent.
- Use applicable_when to state the positive site-selection rule when the required motif can match more than one site. Ground the selection in property-relevant evidence or a defensible local structural feature; do not use an arbitrary atom-order or first-match rule.
- If multiple matched sites remain indistinguishable under the stated applicable_when conditions, do not emit the strategy; never silently choose one site.
- Keep target_property only at the root. Exclude source/support IDs, endpoint_evidence_type, URLs, citations/tokens, DOI, evidence summaries/strength, context_dependency, medicinal_chemistry_usage, usage_rationale, and required_input_context; evidence_basis is the only evidence-type exception.
- Use property_liability_or_mechanism as the common field for the liability, mechanism, or design problem addressed by the strategy.
- allowed_modification_scope must describe where the edit may be applied, such as side_chain_only, solvent_exposed_region, non-core_substituent, scaffold_core, linker, or whole_molecule_when_pharmacophore_allows.
- preserve_constraints must summarize pharmacophore, attachment-point, exit-vector, regiochemical, charge, stereochemical, and scaffold constraints that should be preserved during editing. For ring and linker edits, explicitly preserve the attachment identities and relative vectors that define the intended local transformation.
- expected_directional_changes uses directions such as increase_HLM_half_life, decrease_intrinsic_clearance, block_soft_spot, reduce_CYP_binding_lipophilicity, or preserve_vector_geometry.
- tradeoff_watchlist must list risks the editing LLM should monitor, such as potency_loss, selectivity_loss, solubility_loss, permeability_loss, hERG_risk, metabolic_instability, synthetic_complexity_increase, or novelty_loss.
- example_edits must contain only from and to.
- enumeration_variants is optional for concrete strategies only and normally has two to five compact values sharing source motif, operation, attachment pattern, constraints, and rationale. Allow only close targets at one grounded site or a named nonequivalent-position scan on one ring with fixed attachments. Omit it from higher-level strategies.
- Do not move a mapped site, mix operations, use an open fragment list, or group variants that materially change topology, heteroatom count, ionization, or vectors; split or omit the key.
- risk_level must be exactly one of: low, medium, high.
- edit_size must be exactly one of: small, medium, large.
- Do not use intermediate labels such as medium-high, moderate-to-high, very high, or widely used.
- Do not include placeholder values such as "...", "TBD", "needs verification", or "unknown".
- In the schema above, empty strings are illustrative placeholders only. Replace every empty string with a concrete value in the final JSON.
- Pipe-separated strings indicate allowed values. Replace each with exactly one allowed value in the final JSON.
- Do not fabricate or pad strategies to increase the count.
- If output length is constrained, compress the human-readable report and strategy-card wording rather than discarding distinct strategies that survived the audit. Sections 1 and 2 must not restate full JSON-card detail.
- Never start the final JSON unless it can be completed.
- Never output a truncated or partial JSON object.

Critical output-format clarification:
- The final answer must include Sections 1, 2, and 3 in that order.
- Do not output JSON only.
- A response containing only the JSON strategy library is invalid.
- The instruction "output the final JSON as exactly one Markdown json code block" applies only to the JSON block inside the final machine-readable JSON section, not to the entire final answer.
- If output budget is constrained, compress key-value lines, table-cell wording, and strategy-card wording, but never omit an atomic disposition row, an included-source row, a required direct-evidence field, either human-readable section, or a distinct audited strategy.
