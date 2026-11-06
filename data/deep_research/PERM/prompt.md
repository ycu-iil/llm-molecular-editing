You are an expert in medicinal chemistry, particularly in ADME optimization, cellular permeability, intestinal permeability, cheminformatics, and small-molecule hit-to-lead/lead optimization.

Important language requirement:
- Perform the search, reasoning, synthesis, and final output entirely in English.
- Use English search queries and English-language sources whenever possible.
- Do not output in any language other than English.

Your task is to conduct a literature-grounded deep research survey on molecular transformation strategies for improving Caco-2 A-to-B apparent permeability in small-molecule optimization.

# Mandatory source exclusions

The following 10 publications are blocked sources. This is a hard source-selection constraint and applies regardless of their relevance, evidence quality, or accessibility.

- Do not deliberately open, read, review, cite, quote, paraphrase, summarize, or rely on a blocked source. Bibliographic metadata may be inspected only as needed to determine that a search result is blocked.
- Do not include a blocked source in source counts, the evidence table, direct-evidence verification, strategy support, limitations, background discussion, or citation chaining.
- If a blocked source appears during discovery, discard it immediately and continue searching for independent, nonblocked evidence.
- If a permitted secondary source describes a result, molecular transformation, compound pair, table, figure, or conclusion originating from a blocked source, do not use that inherited material. The secondary source may be used only for claims independently supported by a nonblocked source.
- Do not treat a different URL, DOI resolver form, capitalization, punctuation, journal abbreviation, preprint, supplement, database record, or citation format as a different source. Match sources by normalized DOI and bibliographic identity.
- Before freezing the strategy library, normalize every included or cited DOI by removing resolver prefixes, converting to lowercase, and stripping surrounding whitespace or terminal punctuation. Compare the resulting identifiers against the blocklist.
- Any detected overlap invalidates finalization. Remove the source and every unsupported dependent claim or strategy, replace support only with genuinely independent evidence, then rerun all evidence mappings, counts, and consistency checks.
- The final source-exclusion audit must report exactly: `blocked_sources=10; overlaps_detected=0; blocked_sources_used=0`.

Blocked publications:
- `10.1016/j.bmc.2003.10.016` — Poindexter et al., Bioorg. Med. Chem. 2004, 12, 507–521.
- `10.1016/j.bmcl.2011.01.074` — Ettorre et al., Bioorg. Med. Chem. Lett. 2011, 21, 1807–1809.
- `10.1016/j.bmcl.2016.08.030` — Gu et al., Bioorg. Med. Chem. Lett. 2016, 26, 4775–4780.
- `10.1016/j.bmcl.2022.128891` — Leit et al., Bioorg. Med. Chem. Lett. 2022, 73, 128891.
- `10.1016/j.ijpharm.2008.09.023` — Tian et al., Int. J. Pharm. 2009, 367, 58–64.
- `10.1021/acs.jmedchem.3c02308` — González-Álvarez et al., J. Med. Chem. 2024, 67, 4707–4725.
- `10.1021/acs.jmedchem.6b01156` — Ebiike et al., J. Med. Chem. 2016, 59, 10586–10600.
- `10.1021/acsmedchemlett.9b00035` — Liu et al., ACS Med. Chem. Lett. 2019, 10, 383–388.
- `10.1021/jm000409z` — Pinto et al., J. Med. Chem. 2001, 44, 566–578.
- `10.1021/jm3009025` — Swahn et al., J. Med. Chem. 2012, 55, 9346–9361.


# Target property

target_property: Caco2_AtoB_apparent_permeability

Focus on small-molecule cellular permeability, especially the downstream endpoint Caco-2 absorptive Papp A-to-B, without overinterpreting assay effects.
Caco-2 A-to-B is not pure passive diffusion. Distinguish intrinsic permeability from apparent permeability affected by ionization, solubility, transporters, paracellular transport, conditions, or artifacts.


# Research objective

Conduct an evidence-based survey of medicinal chemistry strategies used to improve Caco-2 A-to-B apparent permeability.
The goal is to identify molecular transformation principles that are:
- supported by literature
- relevant to small-molecule hit-to-lead or lead optimization
- generalizable beyond a single narrow chemical series where possible
- expressible as concrete molecular modifications
- accompanied by known limitations and trade-offs

The output will form a literature-curated transformation library for molecule-editing systems. Each strategy must be actionable; prioritize medicinal chemistry validity, evidence, utility, and context over general or simplified instructions.
Retain useful higher-level strategies and concrete transformations together. Higher-level strategies may cover multiple implementations; each concrete strategy must describe one primary edit. Concrete implementations do not replace a useful higher-level strategy.


# Required level of concreteness

Avoid strategies that are only abstract property directions.
For example, the following are too abstract:
- "reduce TPSA"
- "increase lipophilicity"
- "reduce polarity"
- "improve permeability"
- "reduce efflux"
- "improve oral absorption"
- "optimize pKa"

Translate abstract directions into literature-derived, defensible principles and concrete source-to-target operations. Do not predetermine the search space from chemical examples.

Distinguish deletion, masking, substitution, bioisosteric replacement, atom/bond, linker/ring, and conformational edits. This non-exhaustive list is not a strategy-family checklist. Keep deletion, masking, and replacement separate when target motifs, property effects, applicability, or failure modes differ materially.

For every strategy, give a concrete functional-group or substructure source-to-target edit and concise success/failure conditions. Higher-level cards may use representative implementations, but consider every independently applicable, mechanistically plausible operation for its own card.


# Scope

Include medicinal chemistry strategies that improve cellular permeability through changes in molecular structure, physicochemical behavior, ionization state, or conformation.
Cover strategies related to, but not limited to:
- hydrogen-bond donor and acceptor modulation
- exposed polarity and polar surface area
- ionization state, pKa, charge state, and zwitterionic character
- lipophilicity, logP, logD, and polarity–lipophilicity balance
- molecular size, shape, three-dimensionality, and conformational flexibility
- intramolecular hydrogen bonding, polarity shielding, and chameleonic behavior
- desolvation penalty and exposure or burial of polar functionality
- functional-group and bioisosteric replacement
- linker, scaffold, ring-system, and substituent modification
- conformational restriction and rotatable-bond reduction
- passive transcellular permeability
- apparent Caco-2 A-to-B permeability
- transporter-associated effects, including efflux and uptake, when clearly distinguished from intrinsic passive permeability
- paracellular permeability when structurally relevant
- permeability-related trade-offs with solubility, potency, metabolic stability, safety, selectivity, and synthetic accessibility
- differences among Caco-2 permeability, intrinsic permeability, PAMPA permeability, MDCK permeability, oral absorption, and other related endpoints

Prioritize small-molecule Caco-2 A-to-B. Treat oral absorption, bioavailability, formulation, and intestinal exposure as secondary context, and do not infer oral absorption from Caco-2 alone because other limitations may dominate. Keep transporter-specific optimization separate or special-case unless literature supports a generalizable Caco-2-relevant transformation.
The list defines search space, not final categories. Derive cards from literature; merge, split, rename, or add categories as warranted. A listed topic alone does not justify a card; every final strategy needs a concrete transformation and cited support.


# Search sequence and open-ended discovery

Use three complementary search passes and build the candidate set from their union:
1. Open discovery: search broadly without using prompt concepts, motifs, or operations as the taxonomy; extract literature terminology, principles, motif families, and transformations.
2. Seeded gap audit: use the non-exhaustive seeds below to find omissions and target uncovered areas.
3. Open-ended expansion: go beyond the initial map and seeds using discovered terms, review references, citation chaining where available, related motifs, and adjacent operations.

Seeds are a coverage floor, not a boundary, taxonomy, final list, or stopping rule. Unlisted concepts remain in scope; audit relevant discovered families like listed ones.

Use the following higher-level design principles as mandatory, non-exhaustive search seeds:
- reduce exposed hydrogen-bond donation
- reduce exposed hydrogen-bond acceptance
- reduce exposed polarity or polar surface area
- improve the polarity-lipophilicity balance
- increase the neutral molecular fraction through pKa modulation
- reduce permanent charge or zwitterionic character
- reduce desolvation penalty
- shield polar functionality through intramolecular hydrogen bonding
- use conformational polarity shielding or chameleonic behavior
- reduce molecular size while preserving the pharmacophore
- reduce conformational flexibility or rotatable bonds
- alter molecular shape or three-dimensionality
- improve passive transcellular permeability
- reduce transporter-mediated efflux liability as a distinct special-case objective

Target-search every listed or discovered higher-level principle and retain the higher-level card, concrete implementations, both, or neither as evidence warrants. These abstraction levels are not duplicates when one generalizes and the other provides an independent edit. Listing alone is insufficient.

Use the following structural families as mandatory, non-exhaustive gap-audit seeds:
- aliphatic alcohols
- phenols
- amides and carbamates
- sulfonamides and related sulfur-containing polar groups
- ureas and thioureas
- amines, amidines, guanidines, and other basic nitrogen motifs
- carboxylic acids and other acidic motifs
- ethers and heteroatom-rich linkers
- permanently charged and zwitterionic motifs
- polar aromatic heterocycles
- flexible linkers, rings, and side chains
- large, highly polar, or heteroatom-rich scaffolds

For each applicable listed or discovered family, investigate deletion, masking, substituent/atom/functional-group/bioisosteric replacement, alkylation/acylation, linker/ring editing, scaffold simplification, cyclization, and conformational restriction. These are non-exhaustive dimensions, not a Cartesian product or taxonomy. Search plausible combinations, add discoveries, retain plausible weak-evidence operations conservatively, and exclude chemically inappropriate or mechanistically indefensible ones. Search every applicable family.

At minimum, explicitly search and audit the following non-exhaustive concrete-operation seeds, while also adding operations discovered outside this list:
- [PERM-SEED-01] aliphatic alcohol OH deletion, OH-to-F replacement, and O-alkyl masking
- [PERM-SEED-02] phenol OH deletion, OH-to-F replacement, O-alkyl masking, and donor-to-azaaryl bioisosteric replacement
- [PERM-SEED-03] secondary amide N-alkylation and distinct amide-to-heterocycle or other lower-polarity bioisosteric replacements
- [PERM-SEED-04] secondary cyclic and acyclic amine N-alkylation
- [PERM-SEED-05] piperidine, piperazine, and morpholine ring interconversions; ring-heteroatom deletion or replacement; and morpholine O-to-CH2 or O-to-CF2 replacement
- [PERM-SEED-06] sulfonamide N-alkylation and sulfonamide-to-sulfone, methylsulfone, amide, or heterocycle replacement
- [PERM-SEED-07] urea and thiourea N-alkylation and replacement with amide, carbamate, or heterocyclic bioisosteres
- [PERM-SEED-08] ether O-to-CH2, O-to-CF2, O-to-S, and complete ether-oxygen or linker deletion
- [PERM-SEED-09] carboxylic-acid deletion where multiple acidic groups are present, charge attenuation, and chemically distinct neutral or acidic bioisosteric replacements
- [PERM-SEED-10] amidine and guanidine replacement with less basic amines, heterocycles, or neutral bioisosteres
- [PERM-SEED-11] neutralization of zwitterionic or permanently charged motifs by editing either charge center when pharmacology permits
- [PERM-SEED-12] linker shortening, linker-atom deletion, bond-order editing, cyclization, ring fusion, conformational restriction, and nonessential spacer deletion
- [PERM-SEED-13] basic-amine pKa attenuation by amine-class conversion, proximal electron-withdrawing substitution, carbon-to-heteroatom replacement, or replacement with a less basic saturated or aromatic nitrogen heterocycle
- [PERM-SEED-14] acidic-group pKa modulation by substituent electronic tuning, heteroatom editing, or replacement with a chemically distinct acidic bioisostere while preserving the required charge state at the intended assay pH
- [PERM-SEED-15] intramolecular-hydrogen-bond enablement by donor or acceptor installation, repositioning, linker editing, or conformational restriction when a defensible folded geometry can shield otherwise exposed polarity
- [PERM-SEED-16] nonessential substituent trimming, scaffold or ring contraction, stereochemical inversion, partial saturation, and rigidification when these alter molecular size, three-dimensional shape, or polar-group exposure while preserving the pharmacophore
- [PERM-SEED-17] bounded hydrophobe installation, deletion, contraction, or replacement, including alkyl and halogen edits, when used to search the permeability-solubility optimum rather than assuming that increased lipophilicity is intrinsically beneficial
- [PERM-SEED-18] installation of an ortho or otherwise geometrically proximal azaaryl or heteroatom hydrogen-bond acceptor to enable a supported intramolecular donor-acceptor interaction. The installation child must preserve the existing donor and external ring attachments and edit only the selected acceptor-installation site; audit acceptor relocation and whole-ring replacement that deletes another functional group as separate operations
- [PERM-SEED-19] carbon-skeleton-preserving alkyl methylene CH2-to-CF2 replacement, including ethyl-to-1,1-difluoroethyl conversion, audited separately from H-to-fluoroalkyl installation and methyl-to-trifluoromethyl replacement; separately audit isopropyl-to-1,1-difluoroethyl as a whole-substituent replacement that changes the carbon skeleton
- [PERM-SEED-20] aryl H-to-F substitution adjacent to a basic, acidic, or strongly polar motif when used for local electronic, pKa, or hydrogen-bond-strength tuning, audited separately from generic hydrophobe installation and phenol OH-to-F replacement
- [PERM-SEED-21] urea replacement with cyanoguanidine or another chemically defined noncyclic isostere that changes donor count, acceptor strength, or basicity, audited separately from urea-to-amide, urea-to-carbamate, and urea-to-heterocycle replacement

Use the following 29 previously literature-supported concrete operations as regression-audit anchors. They are mandatory search and disposition checks, not automatic strategies, a closed taxonomy, or a target strategy count. Map an anchor to an existing atomic seed/discovery row when its normalized signature is identical; do not create a duplicate row merely because it is listed here. If it is not already represented, register it as a discovered atomic operation. Reverify support at the evidence_basis granularity required by this prompt. Failure to rediscover an earlier source in the current pass is not itself contrary evidence and does not justify silently dropping the anchor; continue targeted search and citation chaining, then retain, merge as an exact duplicate, or give an allowed evidence-based exclusion.
- [PERM-REG-001] aliphatic alcohol OH -> F
- [PERM-REG-002] phenol OH -> F
- [PERM-REG-003] phenol -> aryl-CF2H
- [PERM-REG-004] phenol -> pyridyl
- [PERM-REG-005] phenol -> 2-aminopyridinyl
- [PERM-REG-006] phenol -> 2-aminopyrimidinyl
- [PERM-REG-007] secondary amide -> N-alkyl amide
- [PERM-REG-008] secondary amide -> ester
- [PERM-REG-009] secondary amide -> carbamate
- [PERM-REG-010] secondary amide -> 1,2,4-oxadiazole
- [PERM-REG-011] secondary amide -> alpha-trifluoromethylamine
- [PERM-REG-012] secondary sulfonamide -> N-alkyl sulfonamide
- [PERM-REG-013] urea -> N-alkyl urea
- [PERM-REG-014] urea -> cyanoguanidine
- [PERM-REG-015] delete one redundant carboxylic acid
- [PERM-REG-016] carboxylic acid -> 1,3,4-oxadiazolone
- [PERM-REG-017] carboxylic acid -> oxazolidinedione
- [PERM-REG-018] alpha-methylene carboxylic acid -> alpha,alpha-dimethyl carboxylic acid
- [PERM-REG-019] secondary cyclic amine -> N-alkyl cyclic amine
- [PERM-REG-020] amine-adjacent methylene -> difluoromethylene
- [PERM-REG-021] install a proximal azaaryl acceptor beside an existing aryl NH donor
- [PERM-REG-022] aryl ortho-H -> F beside an existing aryl NH donor
- [PERM-REG-023] delete one nonbinding linker atom
- [PERM-REG-024] cyclize a flexible linker
- [PERM-REG-025] contract a saturated ring
- [PERM-REG-026] methoxy -> difluoromethoxy
- [PERM-REG-027] methyl sulfone -> difluoromethyl sulfone
- [PERM-REG-028] monosubstituted phenyl -> 2-pyrimidinyl
- [PERM-REG-029] monosubstituted phenyl -> 3-pyridazinyl

Before the targeted seed audit, expand each explicit parent alternative in textual order into atomic children such as PERM-SEED-01.01. Each child has one source motif, named target motif or tightly bounded class, and primary operation; split comma, semicolon, "and", "or", and slash alternatives unless bounded enumeration applies. Create a child before searching for every explicitly named or already tightly bounded operation, regardless of whether evidence is later found. Assign each residual open-ended alternative a stable PERM-OPEN-001-style directive reference in textual order, run its targeted search, then instantiate named or tightly bounded children and assign their sequential PERM-SEED child IDs. The no-atomic-child rule applies only to the residual open-ended alternative itself; it never applies to an entire seed parent or to an explicit deletion, masking, alkylation, atom replacement, linker/ring edit, named target, or other chemically bounded operation. Only finalized atomic children receive IDs or dispositions; parent IDs and PERM-OPEN directive references are invalid disposition entries.

Give discovered atomic operations stable PERM-DISC-001-style IDs; never renumber or delete them. Every finalized atomic seed child and discovered operation must appear in Section 1's atomic disposition table.

Audit ring CH-to-N insertion, N-to-CH deletion, and N relocation separately. For positional isomers, examine every nonequivalent position while preserving external attachment identities. Name the target ring in multi-ring molecules; editing one ring does not cover another.

Audit fluoroalkyl edits by exact source, target carbon skeleton, and fluorination. H-to-CF2H, H-to-CF3, CH3-to-CF3, and skeleton-preserving alkyl CH2-to-CF2 are distinct. Ethyl-to-1,1-difluoroethyl preserves the skeleton; isopropyl-to-1,1-difluoroethyl is a skeleton-changing whole-substituent replacement. Neither is covered by aryl-H-to-fluoroalkyl or aryl-CH3-to-fluoroalkyl. Retain each applicable operation, use only valid bounded enumeration, or record an allowed exclusion.

Treat every distinct seed source, target, or primary operation as a separate candidate; never collapse slash-like alternatives. Seeds are a coverage floor, so discovery and expansion must add further plausible operations.


# Important distinctions

Please explicitly distinguish:
1. Strategies likely to improve intrinsic passive transcellular membrane permeability.
2. Strategies likely to improve Caco-2 A-to-B apparent permeability through changes in molecular structure, ionization state, or physicochemical behavior.
3. Strategies that may alter Caco-2 A-to-B permeability but are confounded by efflux transporters, uptake transporters, solubility, precipitation, paracellular transport, cell-monolayer integrity, incubation conditions, analytical recovery, or other assay-specific factors.
4. Strategies that may improve oral absorption but should not be treated as direct cellular-permeability strategies.
5. Strategies that are relevant only to transporter-specific optimization and should be separated from general permeability strategies.
6. Strategies that are context-dependent or risky.
7. Strategies that are better treated as design guardrails rather than direct transformation strategies.


# Exclusion criteria

Exclude a concrete molecular operation only when at least one of the following applies:
- it cannot be expressed as a chemically defined source-to-target transformation
- it has no plausible connection to permeability through evidence, physicochemical rationale, medicinal chemistry precedent, or a literature-grounded mechanism
- it is an exact operational duplicate of a retained strategy
- it is chemically invalid or cannot produce a meaningful molecular structure
- it concerns formulation, synthesis-route optimization, or broad oral-absorption advice rather than molecular structure optimization
- it is a prodrug operation that cannot be cleanly separated as a special case from intrinsic permeability of the parent compound
- it is only an assay-interpretation guardrail and does not itself define a molecular transformation
- it is transporter-specific and cannot be clearly separated as a special-case molecular strategy
- it applies only to peptides, cyclic peptides, macrocycles, PROTACs, or beyond-Rule-of-5 molecules and cannot be transferred to the intended small-molecule scope or retained as a clear special case
- after targeted searches at all three levels—exact operation, chemically close or bounded family, and applicable physicochemical mechanism or medicinal-chemistry precedent—no qualifying source supports even mechanistic_hypothesis

Do not exclude a defined operation solely for narrow-series, non-direct, proxy/computational, context-dependent, trade-off, or uncertain evidence. Retain it with conservative evidence and priority labels. Exclude vague claims until converted to a specific principle or operation.

Transporter/efflux interpretation alone is a guardrail. Reject cards that only confirm efflux, separate passive from apparent permeability, request a bidirectional assay, or edit unspecified recognition motifs. A transporter special-case still needs a verifiable source motif, one concrete target motif or coherent higher-level principle, and a defensible edit. Put asymmetry, efflux ratio, or inhibitor evidence in applicable_when, never required_motif; vague less-efflux-prone analogues are invalid.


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

Extract principles and select strategies internally; do not output separate extraction or candidate-selection tables. Distinguish direct from indirect evidence, transformations from descriptor trends, general from context-dependent strategies, and permeability from assay-confounded, transporter-only, oral-absorption-only, formulation, or prodrug effects.

Favor coverage: retain every defined, nonredundant operation with a plausible literature-grounded permeability mechanism across all evidence_basis levels. Use exploratory or special_case plus concise applicability, constraints, trade-off, and risk fields when success is uncertain. Keep useful higher-level principles and their concrete implementations; remove vague, non-actionable, guardrail-only, formulation, oral-only, and main-library prodrug advice. Prompt wording alone never justifies retention.

Do not merge concrete edits by shared rationale alone. Each concrete card has one primary operation; a coherent higher-level card may summarize representative implementations. Higher-level mention or examples never represent concrete edits: retain both levels. Merge concrete candidates only when source motif, target motif, and primary operation match and differences are merely wording or superficial substituent examples.

Deduplicate concrete candidates by normalized signature: source motif, target motif or bounded class, primary operation, attachment pattern, and applicability constraints. Normalize synonyms such as delete/remove/trim. Identical signatures are exact duplicates: retain one canonical ID and mark others exact_duplicate_of. Never merge different targets, attachments, sites, or applicability.

After initial selection, audit every retained higher-level strategy, included source, and transformation named in any card field or source principle. Enumerate each represented concrete operation and retain it with evidence_basis, merge only an exact duplicate, or apply an allowed exclusion. Higher-level containment never exempts review.

Apply the audit recursively to every discovered principle, family, operation, synonym, or adjacent family with targeted searches and concrete-implementation review. One implementation does not complete a family; continue until another targeted pass finds no materially new supported operation.

Retain an independent operation supported by direct Caco-2, a permeability proxy, literature-grounded physicochemistry, medicinal chemistry precedent, or a defensible reviewed mechanism. Lack of direct evidence, recurrence, or a matched pair alone is not exclusion. Express weakness through evidence_basis and retain narrow or weak but plausible operations as exploratory or special_case.

direct_Caco2 is an optional highest-confidence label, not a retention requirement, search priority, or coverage criterion. Do not sacrifice candidate discovery, family coverage, or strategy retention to obtain or verify direct_Caco2. A final library with direct_Caco2=0 is valid.

Assign evidence_basis from the strongest qualifying support at the granularity allowed below, not necessarily exact-operation evidence. direct_Caco2 requires a detailed primary result for the exact edit, explicit Caco-2 A-to-B Papp, and recoverable direction, units, and improvement; never infer it from efflux ratio, oral absorption, PAMPA, another cell line, reviews, abstracts, or metadata. permeability_proxy may use the exact or a chemically close experimental non-Caco-2 permeability or exposed-polarity operation. physicochemical_rationale may use measured or established property evidence for the bounded transformation family or defined source-to-target property change. medicinal_chemistry_heuristic may use a review-supported bounded operation family. mechanistic_hypothesis may use an applicable general literature-grounded mechanism. Direct evidence for a related edit does not upgrade this one.

Reviews cannot alone support direct_Caco2, but may support lower evidence_basis labels at the family or mechanism level. Verify the exact edit and A-to-B endpoint in the cited primary article for direct_Caco2; otherwise downgrade and record the failed verification in the supporting Section 2 limitation cell.

Absence of exact-operation evidence alone is never an exclusion reason. If any qualifying source supports the bounded transformation family or an applicable mechanism, retain the operation as exploratory or special_case at the lowest defensible evidence_basis.

Separate deletion, masking, and replacement when target, property effect, applicability, or failure mode differs materially. Split chemically distinct targets joined by "or" unless they are true close variants of one operation.

For concrete cards, strategy_name and primary_edit_type each denote one operation without "or" or slash alternatives; every example_edit instantiates that source-to-target class. Shared rationale or source motif does not justify combining targets.

Open-ended targets such as `heterocycle`, `neutral bioisostere`, `less basic analogue`, or `lower-polarity surrogate` are search directives, not valid atomic targets. Perform targeted literature searches to replace each with a named target motif or tightly bounded chemically coherent class; split multiple resulting motifs into separate atomic operations and cards. Target broadness is an unfinished search/atomization problem, never by itself excluded_mechanistically_indefensible. Do not finalize until every such target is either concretized and split as needed or resolved by the following no-atomic-child rule. If the required exact, close/family, and mechanism/precedent searches yield no named or tightly bounded target, record the residual directive in `search_limitations` as resolved with no atomic child generated; exclude only that directive from atomic counts and do not let it block completion. Lack of qualifying evidence never permits this shortcut for a chemically defined operation: register that operation and apply an allowed disposition after the required searches.

Apply the following atomicity failure rules to every concrete strategy before finalization; higher-level strategies are exempt only where explicitly stated:
- A concrete strategy_name must not join alternative source motifs, target motifs, or primary operations with "or", a slash, or an open-ended phrase such as "and related replacements".
- required_motif must describe one source motif plus only the smallest local environment needed for site selection. A phrase such as "C-H or methyl", "substituent or scaffold", or "side chain or linker" is not one source motif.
- edit_instruction must specify one source-to-target operation. Substituent pruning and ring contraction, linker shortening and heteroatom replacement, H-to-substituent installation and alkyl-to-fluoroalkyl replacement, and donor installation and acceptor repositioning are distinct operations.
- Every example_edit in a concrete card must instantiate the same single operation. Do not use vague targets such as "less efflux-prone analogue", "lower-polarity surrogate", or "optimized heterocycle" without naming the resulting motif or bounded close-variant class.
- A concrete strategy_id may be the retained disposition for multiple registry rows only when those rows are exact operational duplicates with the same source motif, target motif, primary operation, attachment pattern, and applicability constraints. Otherwise split the strategy.

Validate source/target valence and unambiguous attachments. Preserve atom and attachment counts unless the operation changes them. Generic R groups must attach to valid atoms; for cyanoguanidine and other attachment-sensitive isosteres, identify both terminal attachments without over-substituting a saturated-valence or nitrile carbon. Correct all ambiguous or invalid examples.

Cross-check atomic dispositions and JSON one-to-one: every concrete card maps to one canonical retained operation and vice versa. If nonduplicate rows map to one card, or one card spans nonduplicate operations, split it.

Before rendering evidence or JSON, finalize and deduplicate higher_level_ids and atomic dispositions, then freeze `frozen_strategy_ids = set(higher_level_ids) union set(final_ref for rows with disposition=retained_strategy_id)`. Render JSON only for this set; never add, rename, split, or merge during JSON writing. For late changes, update the registry, refreeze, and rerun downstream checks.

Assess saturation per Scope-, literature-, and higher-level-derived family, never globally. For each, track search, evidence, retained abstraction levels, and evidence-based merges or exclusions.

Expansion requires new targeted searches for uncovered families and higher-level strategies lacking concrete cards; reclassification or rereading alone is insufficient.

Continue until another family-by-family pass finds no materially new independent strategy supported by evidence, precedent, or defensible mechanism. Maximize useful coverage, not count; reject redundancy, vagueness, and indefensible mechanisms.

Mandatory completion gate:
- Maintain a registry of every seed child, discovered operation, concrete implementation inside higher-level cards, and gap-derived family. Each ends as retained_strategy_id, exact_duplicate_of, excluded_chemically_invalid, excluded_mechanistically_indefensible, excluded_evidence_unverified, or excluded_out_of_scope; output it compactly in Section 1.
- Reconcile all 21 seed parents and every textual alternative before completion. Every explicit named or bounded alternative maps to at least one atomic child, every PERM-OPEN directive maps to one or more atomic children or a valid no-atomic-child resolution, and every parent prefix PERM-SEED-01 through PERM-SEED-21 appears in the atomic table. A missing parent, alternative, or directive fails completion.
- Reconcile all 29 regression anchors against the atomic registry. Each maps to a retained_strategy_id, an exact_duplicate_of row, or an allowed exclusion supported by the completed searches; an unregistered, silently dropped, or merely unrediscovered anchor fails completion. This is an operation-coverage regression check, not a minimum final strategy count.
- A family is incomplete while any entry is unsearched, unreviewed, or undisposed; family cards or examples do not cover other operations.
- A broad target class is incomplete until targeted search yields named or tightly bounded target motifs and each is separately dispositioned, or the no-atomic-child resolution rule above is satisfied. Do not use excluded_mechanistically_indefensible solely because a target is broad.
- An excluded_evidence_unverified entry is incomplete unless targeted searches were completed for the exact operation, a chemically close operation or bounded family, and an applicable physicochemical mechanism or medicinal-chemistry precedent. Absence of exact-operation evidence alone is invalid.
- After discovery, target-search every seed family. Also target-search each uncovered operation and higher-level card lacking a concrete implementation, using operation terms and citation chaining where available.
- For uncovered gaps, never retain a single example edit merely to match; target-search its generalized family and disposition transferable operations. Rejecting only the example edit is insufficient.
- For a strategy labeled direct_Caco2, complete every verification field from a primary result. If inaccessible or unverified, downgrade and record the failure in the supporting Section 2 limitation; do not continue primary-result verification at the expense of candidate discovery or family coverage. Empty or uncertain fields forbid direct_Caco2, and direct_Caco2=0 is acceptable.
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
Do not output this map separately. Every proposed strategy needs a qualifying source whose Section 2 supported_strategy_ids includes it and supports the exact operation, a chemically close operation, a bounded transformation family, or an applicable mechanism at the assigned basis. One review may support multiple concrete operations when its bounded family or mechanism genuinely applies to each; mark family-level support or mechanistic support in limitation and never imply exact matched-pair evidence. Generic permeability background is insufficient.

Qualifying support may be full-text examined or abstract/figure examined. The latter must explicitly identify the operation or bounded principle and claimed evidence type, cannot support absent details, and must state abstract/figure only in limitation. Metadata screened and secondary citation only aid discovery but cannot support strategies:
- direct_Caco2 requires the exact-operation primary-result verification specified below.
- permeability_proxy requires experimental non-Caco-2 permeability or exposed-polarity evidence relevant to the exact operation or a chemically close matched operation.
- physicochemical_rationale requires measured or established property evidence connecting the bounded transformation family or defined source-to-target property change to permeability-relevant physicochemistry.
- medicinal_chemistry_heuristic requires an examined review or source that supports the bounded operation family as recognized medicinal-chemistry practice.
- mechanistic_hypothesis requires an examined source supporting an applicable mechanism connecting the bounded family to permeability; the exact edit need not be reported, and limitation must state mechanistic support rather than operation-specific evidence.

If support fails the current evidence_basis, seek accessible support and downgrade only when a lower basis is met. Use excluded_evidence_unverified only after the exact-operation, close/bounded-family, and mechanism/precedent searches all fail to support even mechanistic_hypothesis. `no exact examined support` alone is never valid. If any level provides qualifying support, retain the strategy at the lowest defensible basis. Never assign unrelated support to satisfy set equality.

When material, encode weak/indirect or mostly non-Caco-2 support, assay/transporter confounding, exploratory status, and prompt-example dependence only in the evidence limitation or relevant JSON fields. Apply the audit to evidence_basis, strategy_tier, examples, expected changes, and trade-offs.

Before finalizing, perform a referential-integrity and count audit over the completed atomic disposition table, evidence table, and JSON library:
- Every cited source_id exists exactly once in the evidence table; every non-none supported_strategy_id exists in the final JSON. Qualifying support uses only full-text examined or abstract/figure examined rows.
- Enumerate IDs explicitly; ranges such as [S01-S07], CACO2_PERM_020-023, or PERM-SEED-01.01-.03 are invalid.
- Verify `union(non-none supported_strategy_ids) = frozen_strategy_ids` and report `unsupported_frozen_strategy_ids=[]` and `unknown_supported_strategy_ids=[]`.
- Derive every count from the final artifacts. Verify sources_included=evidence rows, sources_used_directly=rows with non-none support, and review_depth subtotals=sources_included.
- Verify `concrete_candidates_examined = concrete_retained + exact_operational_duplicates_merged + excluded_chemically_invalid + excluded_mechanistically_indefensible + excluded_evidence_unverified + excluded_out_of_scope`; exclude higher-level cards.
- Verify evidence_basis concrete subtotals=concrete_retained and retained_higher_level+concrete_retained=total JSON strategies.
- Verify `JSON_strategy_ids = frozen_strategy_ids = higher_level_ids union retained_atomic_final_refs`; every retained atomic row maps to JSON and every concrete JSON card maps back to one retained atomic row.
- Require unique source IDs, strategy IDs, and concrete operation signatures; `duplicate_final_operation_signatures=[]`. Every enumerated field uses one allowed value.
- Verify the seed reconciliation independently of strategy counts: the atomic table contains all 21 PERM-SEED parent prefixes, every explicit seed alternative is represented by an atomic child, every expanded PERM-OPEN directive maps to its generated children, and every valid no-child PERM-OPEN directive is listed in the `operations:` line. Do not infer seed completeness from `all_prompt_seed_targeted_searches_completed=yes` alone.
- Verify that the 29 regression anchors are all accounted for by normalized operation signature and report `regression_anchors_accounted=29/29`. An exact duplicate counts once in the candidate registry but may satisfy both its seed and regression-anchor checks.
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
- `operations:` seed_parents_accounted=21/21, regression_anchors_accounted=29/29, prompt_seed_children_audited, discovered_operations_audited, explicit_seed_alternatives_registered=yes, resolved_no_atomic_child_directives=[every valid PERM-OPEN reference or none], and all_prompt_seed_targeted_searches_completed=yes
- `retained:` higher_level_ids=[every higher-level strategy ID], retained_higher_level, concrete_retained, and concrete_retained_by_evidence_basis
  Enumerate higher_level_ids without ranges; use `higher_level_ids=[]`. Its length equals retained_higher_level, and concrete_retained equals the evidence_basis subtotal. All unlisted JSON strategies are concrete; no implicit or post hoc exemption.
- `disposition:` concrete_candidates_examined, exact_operational_duplicates_merged, excluded_chemically_invalid, excluded_mechanistically_indefensible, excluded_evidence_unverified, and excluded_out_of_scope
- `higher_level_without_concrete:` count
- `final_expansion_new_operations:` count; this must be 0 before finalization
- `candidate_equation:` concrete_candidates_examined = concrete_retained + exact_operational_duplicates_merged + excluded_chemically_invalid + excluded_mechanistically_indefensible + excluded_evidence_unverified + excluded_out_of_scope
- `source_reconciliation:` sources_included, sources_used_directly, evidence-table row count, supported_strategy_id union count, frozen_strategy_id count, unsupported_frozen_strategy_ids=[], and unknown_supported_strategy_ids=[]
- `source_exclusion_audit:` blocked_sources=10; overlaps_detected=0; blocked_sources_used=0
- `untracked_screening:` only genuinely untracked screening stages, or none
- `search_limitations:` one compact line

Then output the complete atomic operation disposition table:
| operation_id | atomic_operation | disposition | final_ref |
| ------------ | ---------------- | ----------- | --------- |

Write atomic_operation as `source_motif -> named_target_motif_or_tightly_bounded_class; primary_operation`, one operation per row. disposition is only retained_strategy_id, exact_duplicate_of, excluded_chemically_invalid, excluded_mechanistically_indefensible, excluded_evidence_unverified, or excluded_out_of_scope. final_ref is the retained/duplicate ID or compact exclusion reason. For excluded_evidence_unverified, use `exact+family+mechanism searched; no qualifying support`; `no exact examined support` is forbidden.
Do not add source IDs to atomic-table rows; use final_ref and the Section 2 supported_strategy_ids mapping for evidence traceability.

List every finalized atomic PERM-SEED child and PERM-DISC ID exactly once; parents, provisional directives, aggregates, higher-level cards, or examples do not substitute. Derive counts and candidate equation from this table. Finalize only with all seed searches complete and `all_prompt_seed_targeted_searches_completed=yes`.

## 2. Compact evidence

Output only the compact source table and, when applicable, the direct-evidence verification table. Do not add narrative source summaries.

Use stable source_id values such as S01, S02, and S03:
| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | ---------------------- | ------------ | ---------------------- | ---------- |

endpoint_and_support compactly states source type, endpoint class, and exact supported operation/principle, e.g. `primary article; direct Caco-2 A-to-B; amide N-methylation`. review_depth is full-text examined, abstract/figure examined, metadata screened, or secondary citation only. The last two require supported_strategy_ids=none and support no strategy. Enumerate IDs without ranges; use none for background.

Populate supported_strategy_ids only from the completed support map. Each ID asserts support for its evidence_basis. For abstract/figure evidence, limitation states abstract/figure only and claims no absent detail; state all indirect, family-level, mechanistic, or other limits without implying exact or direct evidence. Every frozen higher-level and concrete ID appears in at least one row, and the union equals frozen_strategy_ids exactly with no missing, unknown, rejected, or duplicate-candidate IDs.

Recompute the union from final cells. For missing frozen IDs, return to search and evidence_basis; provide qualifying support or remove the strategy before refreezing, never patch with unrelated citations.

If one or more final strategies are assigned direct_Caco2, output one verification row per such strategy:
| strategy_id | exact_operation | primary_source_and_location | endpoint_units_and_conditions | parent_to_child_values | direction_verified | full_primary_result_examined |
| ----------- | --------------- | --------------------------- | ----------------------------- | ---------------------- | ------------------ | ---------------------------- |

primary_source_and_location gives source_id and precise result location; endpoint_units_and_conditions gives Caco-2 A-to-B Papp, units, and comparison conditions; parent_to_child_values gives both verified values. direction_verified and full_primary_result_examined are yes. Unknown, untracked, unverified, review/abstract-only, or inferred evidence requires downgrade. Row count and ID set exactly match JSON direct_Caco2 strategies.

If no final strategy qualifies as direct_Caco2, do not output an empty verification table. Output exactly one line: `direct_Caco2: 0; no strategy met the primary-result verification criteria.`

Never invent references. Mark uncertain DOI/bibliography as needs verification only in this table; write no DOI found when absent. Keep useful DOI/URL in citation only, and exclude DOI, source IDs, URLs, and citation text from JSON.

## 3. Final machine-readable JSON strategy library

End Section 3 with exactly one Markdown json block containing only one complete, valid, 2-space-indented JSON object; no minification or sentinel lines. Include only final actionable strategies after deduplication, splitting, and evidence audit.

Exclude guardrails, assay advice, non-special-case transporter strategies, oral-only/formulation/prodrug approaches, vague or rejected candidates, citation/evidence metadata other than evidence_basis, and required_input_context.

Use the following structure:
```json
{
  "target_property": "Caco2_AtoB_apparent_permeability",
  "library_name": "Caco2_AtoB_apparent_permeability_strategy_library",
  "library_version": "draft_v0.3",
  "description": "LLM-ready molecular transformation strategy library for improving Caco-2 apical-to-basolateral apparent permeability of small molecules in hit-to-lead and lead optimization.",
  "strategies": [
    {
      "strategy_id": "CACO2_PERM_001",
      "strategy_name": "",
      "strategy_tier": "core | exploratory | special_case",
      "evidence_basis": "direct_Caco2 | permeability_proxy | physicochemical_rationale | medicinal_chemistry_heuristic | mechanistic_hypothesis",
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
- expected_directional_changes must use directional property or descriptor language where applicable, such as decrease_cLogP, reduce_HBD_count, reduce_rotatable_bonds, remove_soft_spot, preserve_vector_geometry, or improve_synthetic_modularity.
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
