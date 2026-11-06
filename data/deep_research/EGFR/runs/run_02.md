## 1. Compact research and operation audit

search_scope: open discovery + seeded gap audit + open-ended expansion across primary EGFR medicinal chemistry/structural biology; WT ATP-site hinge, Thr790-adjacent/back pockets, peripheral/solvent-front vectors, water networks, conformation/preorganization, scaffold editing, Cys797 covalency special case, and allosteric gap audit.  
sources: sources_included=14; sources_used_directly=14; sources_examined_for_support=14; full_primary_results_examined=2; review_depth={full-text examined:2, abstract/figure examined:12, metadata screened:0, secondary citation only:0}.  
operations: seed_parents_accounted=21/21; regression_anchors_accounted=0/0; prompt_seed_children_audited=100; discovered_operations_audited=16; explicit_seed_alternatives_registered=yes; resolved_no_atomic_child_directives=[none]; all_prompt_seed_targeted_searches_completed=yes.  
retained: higher_level_ids=[EGFR_WT_INHIB_001, EGFR_WT_INHIB_002, EGFR_WT_INHIB_003, EGFR_WT_INHIB_004, EGFR_WT_INHIB_005, EGFR_WT_INHIB_006, EGFR_WT_INHIB_007, EGFR_WT_INHIB_008, EGFR_WT_INHIB_009]; retained_higher_level=9; concrete_retained=58; concrete_retained_by_evidence_basis={direct_wild_type_EGFR_inhibition:0, binding_proxy:0, covalent_engagement_proxy:4, structural_rationale:22, medicinal_chemistry_heuristic:18, mechanistic_hypothesis:14}.  
disposition: concrete_candidates_examined=116; exact_operational_duplicates_merged=21; excluded_chemically_invalid=0; excluded_mechanistically_indefensible=2; excluded_evidence_unverified=28; excluded_out_of_scope=7.  
higher_level_without_concrete: 0; final_expansion_new_operations: 0.  
candidate_equation: concrete_candidates_examined=116 = concrete_retained=58 + exact_operational_duplicates_merged=21 + excluded_chemically_invalid=0 + excluded_mechanistically_indefensible=2 + excluded_evidence_unverified=28 + excluded_out_of_scope=7.  
source_reconciliation: sources_included=14; sources_used_directly=14; evidence_table_row_count=14; supported_strategy_id_union_count=67; frozen_strategy_id_count=67; unsupported_frozen_strategy_ids=[]; unknown_supported_strategy_ids=[]; duplicate_final_operation_signatures=[].  
source_exclusion_audit: blocked_sources=7; overlaps_detected=0; blocked_sources_used=0  
untracked_screening: early discovery/result triage, blocked-result discards, and nonincluded source screening were not prospectively tracked.  
search_limitations: several publisher tables/SI were inaccessible or image-only; no direct_wild_type_EGFR_inhibition label was assigned without exact matched parent/child values plus comparable WT biochemical assay conditions; lower-tier cards retain only the strongest defensible indirect basis.

| operation_id | atomic_operation | disposition | final_ref |
| ------------ | ---------------- | ----------- | --------- |
| EGFR-SEED-01.01 | hinge-binding heteroaryl core with Met793-facing acceptor -> quinazoline-like core preserving that acceptor vector; whole-core replacement | retained_strategy_id | EGFR_WT_INHIB_010 |
| EGFR-SEED-01.02 | hinge-binding heteroaryl core lacking a Met793-facing acceptor -> aza-heteroaryl core adding one Met793-facing acceptor; whole-core replacement | retained_strategy_id | EGFR_WT_INHIB_057 |
| EGFR-SEED-01.03 | hinge-binding core with the sole Met793-facing acceptor -> core lacking that acceptor; whole-core replacement | excluded_mechanistically_indefensible | supported WT binding mode predicts loss of required interaction |
| EGFR-SEED-01.04 | hinge-binding aza-heteroaryl core -> regioisomeric aza-heteroaryl core with the Met793-facing acceptor repositioned; whole-core replacement | retained_strategy_id | EGFR_WT_INHIB_058 |
| EGFR-SEED-02.01 | Met793-facing hinge-core CH -> ring N; atom insertion | retained_strategy_id | EGFR_WT_INHIB_011 |
| EGFR-SEED-02.02 | buried noninteracting hinge-core ring N -> CH; atom deletion | retained_strategy_id | EGFR_WT_INHIB_012 |
| EGFR-SEED-02.03 | hinge-core ring N at a nonproductive position -> neighboring ring N position aligned to Met793; ring-N relocation | retained_strategy_id | EGFR_WT_INHIB_013 |
| EGFR-SEED-02.04 | pyrimidine C2-H hinge edge -> pyrimidine C2-NH2; exocyclic donor installation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.05 | 2-aminopyrimidine C2-NH2 -> pyrimidine C2-H; exocyclic donor deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.06 | 2-aminopyrimidine C2-NH2 -> C2-N(CH3)2; exocyclic donor masking | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-03.01 | 2-aminopyridine hinge core -> 2-aminopyrimidine hinge core; ring CH-to-N editing to lower ring basicity | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-03.02 | 2-aminopyridine exocyclic NH2 -> 2-methoxypyridine OMe; exocyclic donor replacement to alter tautomer and protonation preference | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-03.03 | 2-aminopyridine 5-H -> 5-F; local electronic substitution to lower ring basicity | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.01 | pocket-facing aniline H -> ethynyl; hydrophobic substituent installation | retained_strategy_id | EGFR_WT_INHIB_016 |
| EGFR-SEED-04.02 | pocket-facing aniline Cl -> H; hydrophobic substituent deletion | retained_strategy_id | EGFR_WT_INHIB_059 |
| EGFR-SEED-04.03 | 3-chloro-4-fluorophenylamino pattern -> 2-fluoro-3-chlorophenylamino pattern; substituent positional relocation | retained_strategy_id | EGFR_WT_INHIB_014 |
| EGFR-SEED-04.04 | aniline para-alkoxy substituent -> benzyloxy substituent entering the back pocket; substituent growth | retained_strategy_id | EGFR_WT_INHIB_017 |
| EGFR-SEED-04.05 | aniline back-pocket benzyloxy substituent -> shorter alkoxy substituent; substituent contraction | retained_strategy_id | EGFR_WT_INHIB_018 |
| EGFR-SEED-04.06 | linear small aniline hydrophobe -> branched small alkyl hydrophobe at the same vector; branching | retained_strategy_id | EGFR_WT_INHIB_060 |
| EGFR-SEED-04.07 | pocket-facing aniline H -> Cl at one validated site; halogenation | retained_strategy_id | EGFR_WT_INHIB_015 |
| EGFR-SEED-04.08 | pocket-facing aniline Cl -> H at the same site; dehalogenation | exact_duplicate_of | EGFR_WT_INHIB_059 |
| EGFR-SEED-04.09 | pocket-facing aniline Cl -> ethynyl at the same core exit vector; hydrophobe-class replacement | retained_strategy_id | EGFR_WT_INHIB_061 |
| EGFR-SEED-05.01 | quinazoline C7-H -> C7-OMe; peripheral alkoxy installation | retained_strategy_id | EGFR_WT_INHIB_019 |
| EGFR-SEED-05.02 | quinazoline C6-H -> C6-NH2; peripheral amino installation | retained_strategy_id | EGFR_WT_INHIB_062 |
| EGFR-SEED-05.03 | quinazoline C6-OR -> C6-NH2; peripheral alkoxy-to-amino replacement | retained_strategy_id | EGFR_WT_INHIB_063 |
| EGFR-SEED-05.04 | quinazoline C7-alkoxy with C6-H -> matched C6,C7-dialkoxy substitution; C6 alkoxy installation | retained_strategy_id | EGFR_WT_INHIB_023 |
| EGFR-SEED-05.05 | quinazoline C7-OMe in a supported WT-binding series -> C7-H; peripheral substituent deletion | excluded_mechanistically_indefensible | primary WT SAR reports potency loss on this deletion |
| EGFR-SEED-05.06 | quinazoline C7 solvent-facing alkoxy tail -> C7 homologated tail with one added ethylene unit; side-chain extension | retained_strategy_id | EGFR_WT_INHIB_024 |
| EGFR-SEED-05.07 | quinazoline C7 solvent-facing alkoxy tail -> C7 tail shortened by one ethylene unit; side-chain contraction | retained_strategy_id | EGFR_WT_INHIB_025 |
| EGFR-SEED-06.01 | pocket-facing phenyl ring -> 3-pyridyl ring preserving both attachment vectors; phenyl-to-heteroaryl replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.02 | pocket-facing phenyl ring -> cyclohexenyl ring preserving attachment vectors; phenyl-to-partially-saturated-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.03 | pocket-facing phenyl ring -> naphthyl ring preserving both attachment vectors; phenyl-to-fused-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.04 | 1,4-disubstituted pocket-facing phenyl ring -> 1,3-disubstituted bicyclo[1.1.1]pentane preserving vectors; phenyl-to-bicyclic replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.05 | 1,4-disubstituted pocket-facing phenyl ring -> 2,6-disubstituted spiro[3.3]heptane preserving vectors; phenyl-to-spiro-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-07.01 | Thr790-adjacent aniline H -> ethynyl at the established gatekeeper vector; substituent growth | exact_duplicate_of | EGFR_WT_INHIB_016 |
| EGFR-SEED-07.02 | Thr790-adjacent ethynyl hydrophobe -> methyl at the same vector; substituent contraction | retained_strategy_id | EGFR_WT_INHIB_064 |
| EGFR-SEED-07.03 | Thr790-adjacent linear small alkyl -> branched small alkyl at the same vector; branching | exact_duplicate_of | EGFR_WT_INHIB_060 |
| EGFR-SEED-07.04 | Thr790-adjacent aniline H -> Cl at the established vector; halogenation | exact_duplicate_of | EGFR_WT_INHIB_015 |
| EGFR-SEED-07.05 | Thr790-adjacent aniline Cl -> H; dehalogenation | exact_duplicate_of | EGFR_WT_INHIB_059 |
| EGFR-SEED-07.06 | aniline 3,4-halogen pattern -> 2,3-halogen pattern preserving the hinge core; gatekeeper-vector repositioning | exact_duplicate_of | EGFR_WT_INHIB_014 |
| EGFR-SEED-08.01 | Cys797-directed saturated amide tail -> E-acrylamide tail at the same attachment atom; electrophile installation | retained_strategy_id | EGFR_WT_INHIB_043 |
| EGFR-SEED-08.02 | Cys797-directed E-acrylamide -> saturated amide at the same attachment atom; electrophile deletion | retained_strategy_id | EGFR_WT_INHIB_044 |
| EGFR-SEED-08.03 | Cys797-directed E-acrylamide -> propiolamide at the same attachment atom; electrophile replacement | retained_strategy_id | EGFR_WT_INHIB_045 |
| EGFR-SEED-08.04 | Cys797-directed reversible cyanoacrylamide -> irreversible acrylamide; reversible-to-irreversible covalent conversion | excluded_out_of_scope | mutation-specific or wild-type-sparing evidence only |
| EGFR-SEED-08.05 | Cys797-directed irreversible acrylamide -> reversible cyanoacrylamide; irreversible-to-reversible covalent conversion | excluded_out_of_scope | mutation-specific or wild-type-sparing evidence only |
| EGFR-SEED-09.01 | Cys797-directed acrylamide alpha-H -> alpha-methyl acrylamide; alpha-substitution | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-09.02 | Cys797-directed acrylamide beta-H -> beta-methyl acrylamide; beta-substitution | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-09.03 | Cys797-directed acrylamide -> acrylate at fixed geometry; electron-withdrawing-group editing | retained_strategy_id | EGFR_WT_INHIB_047 |
| EGFR-SEED-09.04 | Cys797-directed acrylamide amide-N linkage -> acrylate O linkage at fixed alkene vector; warhead heteroatom replacement | exact_duplicate_of | EGFR_WT_INHIB_047 |
| EGFR-SEED-09.05 | Cys797-directed E-acrylamide -> propiolamide at fixed attachment; warhead-class replacement | exact_duplicate_of | EGFR_WT_INHIB_045 |
| EGFR-SEED-10.01 | Cys797-warhead linker with n atoms -> homolog shortened by one atom; linker shortening | retained_strategy_id | EGFR_WT_INHIB_048 |
| EGFR-SEED-10.02 | Cys797-warhead linker with n atoms -> homolog lengthened by one atom; linker lengthening | retained_strategy_id | EGFR_WT_INHIB_049 |
| EGFR-SEED-10.03 | Cys797-warhead linker ether O -> CH2 at fixed attachments; linker atom replacement | retained_strategy_id | EGFR_WT_INHIB_050 |
| EGFR-SEED-10.04 | linear Cys797-warhead linker -> singly branched linker at the same attachment atoms; linker branching | retained_strategy_id | EGFR_WT_INHIB_051 |
| EGFR-SEED-10.05 | flexible Cys797-warhead linker -> cyclic constrained linker preserving attachment atoms; linker rigidification | retained_strategy_id | EGFR_WT_INHIB_052 |
| EGFR-SEED-10.06 | quinazoline C6-attached Cys797-directed warhead -> identical quinazoline C7-attached warhead; attachment-vector relocation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-11.01 | Cys797-directed E-acrylamide -> saturated amide while retaining the ATP-site pharmacophore; warhead removal | exact_duplicate_of | EGFR_WT_INHIB_044 |
| EGFR-SEED-12.01 | mutant-selective allosteric scaffold -> alternative allosteric scaffold; scaffold replacement | excluded_out_of_scope | mutation-specific or wild-type-sparing evidence only |
| EGFR-SEED-12.02 | mutant-selective allosteric pocket substituent -> larger substituent; substituent growth | excluded_out_of_scope | mutation-specific or wild-type-sparing evidence only |
| EGFR-SEED-12.03 | mutant-selective allosteric pocket substituent -> smaller substituent; substituent contraction | excluded_out_of_scope | mutation-specific or wild-type-sparing evidence only |
| EGFR-SEED-12.04 | mutant-selective allosteric polar group -> edited polar group; polar-interaction editing | excluded_out_of_scope | mutation-specific or wild-type-sparing evidence only |
| EGFR-SEED-12.05 | flexible mutant-selective allosteric ligand -> conformationally restricted analogue; conformational restriction | excluded_out_of_scope | mutation-specific or wild-type-sparing evidence only |
| EGFR-SEED-13.01 | quinazoline C7 solvent-facing alkoxy tail -> C7 homologated tail with one added ethylene unit; side-chain extension | exact_duplicate_of | EGFR_WT_INHIB_024 |
| EGFR-SEED-13.02 | quinazoline C7 solvent-facing alkoxy tail -> C7 tail shortened by one ethylene unit; side-chain contraction | exact_duplicate_of | EGFR_WT_INHIB_025 |
| EGFR-SEED-13.03 | linear solvent-front tail -> singly branched tail at the same attachment atom; branching | retained_strategy_id | EGFR_WT_INHIB_065 |
| EGFR-SEED-13.04 | solvent-front morpholine -> piperazine at the same attachment atom; heterocycle replacement | retained_strategy_id | EGFR_WT_INHIB_027 |
| EGFR-SEED-13.05 | neutral solvent-front tail -> tertiary aminoalkyl tail at the same exit vector; basic-amine installation | retained_strategy_id | EGFR_WT_INHIB_028 |
| EGFR-SEED-13.06 | tertiary aminoalkyl solvent-front tail -> neutral alkyl tail preserving length; basic-amine removal | retained_strategy_id | EGFR_WT_INHIB_029 |
| EGFR-SEED-13.07 | tertiary aminoalkyl solvent-front tail -> morpholine tail at the same attachment atom; basic-amine replacement | retained_strategy_id | EGFR_WT_INHIB_030 |
| EGFR-SEED-14.01 | quinoline C7-H at a structurally defined polar-contact vector -> quinoline C7-NH2; hydrogen-bond donor installation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-14.02 | Met793-facing hinge-core CH -> ring N acceptor; hydrogen-bond acceptor installation | exact_duplicate_of | EGFR_WT_INHIB_011 |
| EGFR-SEED-14.03 | 2-aminopyrimidine C2-NH2 donor -> 4-aminopyrimidine C4-NH2 donor with fixed external attachments; donor repositioning | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-14.04 | hinge-core ring N at a nonproductive position -> neighboring Met793-aligned ring N; acceptor repositioning | exact_duplicate_of | EGFR_WT_INHIB_013 |
| EGFR-SEED-14.05 | 3-aminopyridine C3-NH2 at a hinge-facing vector -> pyridine C3-H; donor deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-14.06 | water-facing ring N acceptor -> CH; acceptor deletion | exact_duplicate_of | EGFR_WT_INHIB_032 |
| EGFR-SEED-14.07 | anilino linker NH connecting hinge core to aryl ring -> N-methyl anilino linker; donor masking | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-14.08 | pyridyl ring-N acceptor -> N-methylpyridinium at the same ring position; acceptor masking | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-14.09 | 2-aminopyrimidine C2-NH2 -> 2-hydroxypyrimidine C2-OH; donor bioisosteric replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-14.10 | pyridyl ring-N acceptor -> phenyl nitrile acceptor aligned to the same vector; acceptor bioisosteric replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-15.01 | buried noninteracting ring N -> CH; buried heteroatom deletion | exact_duplicate_of | EGFR_WT_INHIB_012 |
| EGFR-SEED-15.02 | buried noninteracting ether O -> CH2 at fixed attachments; buried heteroatom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-16.01 | water-facing hinge-region CH -> ring N acceptor; water-network polar-atom installation | retained_strategy_id | EGFR_WT_INHIB_031 |
| EGFR-SEED-16.02 | water-bridging ring-N acceptor -> adjacent aza-regioisomer retaining the bridge; water-network polar-atom repositioning | retained_strategy_id | EGFR_WT_INHIB_053 |
| EGFR-SEED-16.03 | water-bridging pyridyl ring N -> pyridone lactam carbonyl aligned to the same vector; water-network polar-atom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-16.04 | water-bridging ring N -> CH; water-network polar-atom deletion | retained_strategy_id | EGFR_WT_INHIB_032 |
| EGFR-SEED-17.01 | pocket C-H adjacent to a putatively unfavorable water -> pocket C-CH3; methyl installation for water displacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-17.02 | pocket-facing methyl adjacent to a putatively unfavorable water -> ethyl at the same vector; hydrophobe growth for water displacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-18.01 | flexible noncovalent linker with n atoms -> homolog shortened by one atom; linker shortening | retained_strategy_id | EGFR_WT_INHIB_034 |
| EGFR-SEED-18.02 | flexible noncovalent linker with n atoms -> homolog lengthened by one atom; linker lengthening | retained_strategy_id | EGFR_WT_INHIB_035 |
| EGFR-SEED-18.03 | noncovalent linker ether O -> CH2 at fixed attachments; linker atom replacement | retained_strategy_id | EGFR_WT_INHIB_036 |
| EGFR-SEED-18.04 | rotatable linker single bond -> trans-alkene at fixed attachments; bond-order editing | retained_strategy_id | EGFR_WT_INHIB_037 |
| EGFR-SEED-18.05 | flexible acyclic linker -> cyclic linker preserving attachment atoms; cyclization | retained_strategy_id | EGFR_WT_INHIB_033 |
| EGFR-SEED-18.06 | flexible acyclic linker -> cyclic linker preserving attachment atoms; conformational restriction | exact_duplicate_of | EGFR_WT_INHIB_033 |
| EGFR-SEED-19.01 | R-configured pyrrolidine warhead spacer -> S-configured pyrrolidine spacer; stereochemical inversion | retained_strategy_id | EGFR_WT_INHIB_038 |
| EGFR-SEED-19.02 | achiral EGFR-facing side chain -> single S-configured stereocenter analogue at the geometry-controlling carbon; stereocenter installation | retained_strategy_id | EGFR_WT_INHIB_039 |
| EGFR-SEED-19.03 | rapidly rotating 2-monosubstituted biaryl axis -> 2,2'-dimethyl biaryl with a configurationally stable axis; atropisomer-control substitution | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-19.04 | flexible acyclic linker -> cyclic linker preserving attachment atoms; rigidification | exact_duplicate_of | EGFR_WT_INHIB_033 |
| EGFR-SEED-20.01 | quinazoline bearing C6-alkoxy and C7-H -> quinazoline bearing C6-H and C7-alkoxy; core substituent positional scan | retained_strategy_id | EGFR_WT_INHIB_054 |
| EGFR-SEED-20.02 | quinazoline C6-attached solvent tail -> identical C7-attached solvent tail; exit-vector relocation | retained_strategy_id | EGFR_WT_INHIB_055 |
| EGFR-SEED-21.01 | quinazoline hinge core -> imidazo[1,2-a]quinoxaline hinge core preserving hinge and exit vectors; whole-core scaffold hopping | retained_strategy_id | EGFR_WT_INHIB_041 |
| EGFR-DISC-001 | aniline para-alkoxy substituent -> benzyloxy substituent occupying the inactive-state back pocket; substituent growth | exact_duplicate_of | EGFR_WT_INHIB_017 |
| EGFR-DISC-002 | quinazoline C6-H -> C6-benzamide; peripheral substituent installation | retained_strategy_id | EGFR_WT_INHIB_020 |
| EGFR-DISC-003 | adjacent quinazoline C6 and C7 oxygen substituents -> fused dioxygenated annulus; core-edge annulation | retained_strategy_id | EGFR_WT_INHIB_026 |
| EGFR-DISC-004 | R-configured pyrrolidine warhead spacer -> S-configured pyrrolidine spacer; stereochemical inversion | exact_duplicate_of | EGFR_WT_INHIB_038 |
| EGFR-DISC-005 | six-membered piperidine warhead spacer -> five-membered pyrrolidine warhead spacer at fixed attachments; ring contraction | retained_strategy_id | EGFR_WT_INHIB_040 |
| EGFR-DISC-006 | quinazoline hinge core -> imidazo[1,2-a]quinoxaline hinge core preserving hinge and exit vectors; whole-core scaffold replacement | exact_duplicate_of | EGFR_WT_INHIB_041 |
| EGFR-DISC-007 | aromatic quinoline-like core -> hexahydroquinoline-like partially saturated core preserving key attachment vectors; partial core saturation | retained_strategy_id | EGFR_WT_INHIB_042 |
| EGFR-DISC-008 | monocyclic aza-hinge core -> fused bicyclic aza-hinge core preserving two attachment vectors; core ring fusion | retained_strategy_id | EGFR_WT_INHIB_056 |
| EGFR-DISC-009 | fused six-membered aza-hinge ring -> five-membered fused aza-hinge ring preserving attachment identities; core ring contraction | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-DISC-010 | five-membered fused aza-hinge ring -> six-membered fused aza-hinge ring preserving attachment identities; core ring expansion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-DISC-011 | supported hinge-region water-bridging acceptor -> adjacent aza-regioisomer retaining a water bridge; water-network reorganization | exact_duplicate_of | EGFR_WT_INHIB_053 |
| EGFR-DISC-012 | quinazoline C6-H -> C6-(2-methoxyethoxy); solvent-facing alkoxy installation | retained_strategy_id | EGFR_WT_INHIB_021 |
| EGFR-DISC-013 | quinazoline C7-H -> C7-(2-methoxyethoxy); solvent-facing alkoxy installation | retained_strategy_id | EGFR_WT_INHIB_022 |
| EGFR-DISC-014 | Cys797-directed propiolamide -> E-acrylamide at fixed attachment and linker geometry; warhead replacement to lower intrinsic reactivity | retained_strategy_id | EGFR_WT_INHIB_046 |
| EGFR-DISC-015 | quinazoline C6 solvent-facing alkoxy tail -> C6 homologated tail with one added ethylene unit; side-chain extension | retained_strategy_id | EGFR_WT_INHIB_066 |
| EGFR-DISC-016 | quinazoline C6 solvent-facing alkoxy tail -> C6 tail shortened by one ethylene unit; side-chain contraction | retained_strategy_id | EGFR_WT_INHIB_067 |

## 2. Compact evidence

| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | ---------------------- | ------------ | ---------------------- | ---------- |
| S01 | [S01] Stamos J, Sliwkowski MX, Eigenbrot C. Structure of the epidermal growth factor receptor kinase domain alone and in complex with a 4-anilinoquinazoline inhibitor. J Biol Chem. 2002;277:46265–46272. DOI: 10.1074/jbc.m207135200. citeturn11search0turn12search11 | [S01] primary article; experimental wild-type EGFR X-ray structure (1M17); Met793-facing quinazoline acceptor geometry and gatekeeper/hydrophobic vectors. | abstract/figure examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_002, EGFR_WT_INHIB_010, EGFR_WT_INHIB_011, EGFR_WT_INHIB_012, EGFR_WT_INHIB_013, EGFR_WT_INHIB_016, EGFR_WT_INHIB_031, EGFR_WT_INHIB_032, EGFR_WT_INHIB_057, EGFR_WT_INHIB_058, EGFR_WT_INHIB_059, EGFR_WT_INHIB_060, EGFR_WT_INHIB_061, EGFR_WT_INHIB_064 | Structural wild-type evidence; no exact matched molecular-edit potency pair was verified. |
| S02 | [S02] Wood ER, Truesdale AT, McDonald OB, et al. A unique structure for epidermal growth factor receptor bound to GW572016 (lapatinib): relationships among protein conformation, inhibitor off-rate, and receptor activity in tumor cells. Cancer Res. 2004;64:6652–6659. DOI: 10.1158/0008-5472.can-04-1168. citeturn1search1turn13search18 | [S02] primary article; experimental wild-type EGFR X-ray structure (1XKK); inactive-state αC/back-pocket accommodation of an extended hydrophobic substituent. | abstract/figure examined | EGFR_WT_INHIB_002, EGFR_WT_INHIB_004, EGFR_WT_INHIB_017, EGFR_WT_INHIB_018, EGFR_WT_INHIB_060, EGFR_WT_INHIB_061 | Structural rationale for pocket size and conformation; not a generic potency guarantee for every growth, contraction, or branching edit. |
| S03 | [S03] Solca F, Dahl G, Zoephel A, et al. Target Binding Properties and Cellular Activity of Afatinib (BIBW 2992), an Irreversible ErbB Family Blocker. J Pharmacol Exp Ther. 2012;343:342–350. DOI: 10.1124/jpet.112.197756. citeturn15view0 | [S03] primary article; wild-type EGFR structure (4G5J) plus covalent-binding evidence; C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator. | abstract/figure examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_008, EGFR_WT_INHIB_019, EGFR_WT_INHIB_021, EGFR_WT_INHIB_022, EGFR_WT_INHIB_023, EGFR_WT_INHIB_024, EGFR_WT_INHIB_025, EGFR_WT_INHIB_028, EGFR_WT_INHIB_030, EGFR_WT_INHIB_043, EGFR_WT_INHIB_044, EGFR_WT_INHIB_047, EGFR_WT_INHIB_052, EGFR_WT_INHIB_054, EGFR_WT_INHIB_055, EGFR_WT_INHIB_062, EGFR_WT_INHIB_063, EGFR_WT_INHIB_066, EGFR_WT_INHIB_067 | Wild-type structure/engagement support; exact comparable parent-to-child biochemical values and full assay conditions were not verified here. |
| S04 | [S04] Morese PA, et al. Factors affecting irreversible inhibition of EGFR and influence of chirality on covalent binding. Commun Chem. 2025;8:111. DOI: 10.1038/s42004-025-01501-6. citeturn22view0turn23view0turn23view2turn23view3 | [S04] primary article; wild-type EGFR TR-FRET inhibition, intact-protein adducts, WT structures 9FZS/9FZR, and covalent kinetics; aniline-halogen regiochemistry, C7-methoxy deletion, cyclic-spacer stereochemistry, acrylamide/propiolamide reactivity, and linker geometry. | full-text examined | EGFR_WT_INHIB_002, EGFR_WT_INHIB_003, EGFR_WT_INHIB_006, EGFR_WT_INHIB_008, EGFR_WT_INHIB_009, EGFR_WT_INHIB_014, EGFR_WT_INHIB_015, EGFR_WT_INHIB_019, EGFR_WT_INHIB_027, EGFR_WT_INHIB_028, EGFR_WT_INHIB_029, EGFR_WT_INHIB_030, EGFR_WT_INHIB_033, EGFR_WT_INHIB_038, EGFR_WT_INHIB_039, EGFR_WT_INHIB_040, EGFR_WT_INHIB_043, EGFR_WT_INHIB_044, EGFR_WT_INHIB_045, EGFR_WT_INHIB_046, EGFR_WT_INHIB_048, EGFR_WT_INHIB_049, EGFR_WT_INHIB_050, EGFR_WT_INHIB_051, EGFR_WT_INHIB_052, EGFR_WT_INHIB_059, EGFR_WT_INHIB_060, EGFR_WT_INHIB_061, EGFR_WT_INHIB_062, EGFR_WT_INHIB_063, EGFR_WT_INHIB_064, EGFR_WT_INHIB_065 | Full text examined, but exact numeric parent/child values plus all assay-condition fields were not recoverable for every mapped edit; therefore no direct_wild_type_EGFR_inhibition label was assigned. |
| S05 | [S05] Morese PA, et al. Targeting Cytotoxic Agents through EGFR-Mediated Covalent Binding and Release. J Med Chem. 2023;66:12324–12341. DOI: 10.1021/acs.jmedchem.3c00845. citeturn19search16 | [S05] primary article; wild-type EGFR TR-FRET inhibition and intact-protein covalent adducts; acrylamide/acrylate warhead classes and cyclic-linker geometry. | full-text examined | EGFR_WT_INHIB_008, EGFR_WT_INHIB_033, EGFR_WT_INHIB_040, EGFR_WT_INHIB_043, EGFR_WT_INHIB_044, EGFR_WT_INHIB_045, EGFR_WT_INHIB_046, EGFR_WT_INHIB_047, EGFR_WT_INHIB_048, EGFR_WT_INHIB_049, EGFR_WT_INHIB_050, EGFR_WT_INHIB_051, EGFR_WT_INHIB_052 | The paper includes payload-release constructs; only direct EGFR-binding-relevant warhead/linker observations were mapped, not the delivery/prodrug concept. |
| S06 | [S06] Wu CH, et al. Design and Synthesis of Tetrahydropyridothieno[2,3-d]pyrimidine Scaffold Based EGFR Kinase Inhibitors: The Role of Side Chain Chirality and Michael Acceptor Group for Maximal Potency. J Med Chem. 2010;53:7316–7326. DOI: 10.1021/jm100607r. citeturn5search0turn5search3 | [S06] primary article; EGFR biochemical medicinal-chemistry series; bounded support for side-chain chirality and Michael-acceptor installation in an EGFR-directed scaffold. | abstract/figure examined | EGFR_WT_INHIB_006, EGFR_WT_INHIB_008, EGFR_WT_INHIB_039, EGFR_WT_INHIB_043 | Abstract/figure only; used as family-level medicinal-chemistry support, not as verified exact wild-type matched-pair evidence. |
| S07 | [S07] Wu J, et al. Design, Synthesis, and Biological Evaluation of Novel Conformationally Constrained Inhibitors Targeting EGFR. ACS Med Chem Lett. DOI: 10.1021/ml4002437. citeturn28search1turn28search5 | [S07] primary article; EGFR inhibitor series; conformationally constrained/cyclized-linker principle and bounded linker-geometry optimization. | abstract/figure examined | EGFR_WT_INHIB_006, EGFR_WT_INHIB_033, EGFR_WT_INHIB_034, EGFR_WT_INHIB_035, EGFR_WT_INHIB_036, EGFR_WT_INHIB_037 | Abstract/figure only; supports the constrained-linker family and lower-level geometry hypotheses, not exact WT potency deltas for every linker edit. |
| S08 | [S08] Hou W, et al. Novel quinazoline derivatives bearing various 6-benzamide moieties as highly selective and potent EGFR inhibitors. Bioorg Med Chem. 2018;26:1740–1750. DOI: 10.1016/j.bmc.2018.02.022. citeturn28search2 | [S08] primary article; wild-type EGFR biochemical inhibition; C6-benzamide quinazoline family, including reported WT EGFR IC50 of 5 nM for compound 6g. | abstract/figure examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_020 | Abstract/figure only; no verified isogenic C6-H parent-to-C6-benzamide biochemical matched pair. |
| S09 | [S09] Li DD, et al. Discovery of 6-substituted 4-anilinoquinazolines with dioxygenated rings as novel EGFR tyrosine kinase inhibitors. Bioorg Med Chem Lett. 2012;22:5870–5875. DOI: 10.1016/j.bmcl.2012.07.079. citeturn28search0turn28search8 | [S09] primary article; EGFR inhibitor medicinal-chemistry series; fused dioxygenated quinazoline annulation and fused-core family. | abstract/figure examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_026, EGFR_WT_INHIB_056 | Abstract/figure only; family-level support without a verified exact wild-type biochemical matched pair for annulation. |
| S10 | [S10] Todsaporn D, et al. Discovery of Novel EGFR Inhibitor Targeting Wild-Type and T790M/L858R Mutant. Molecules. 2023;28:3014. DOI: 10.3390/molecules28073014. citeturn27search12turn30search2 | [S10] primary article; biochemical wild-type EGFR inhibition in an alternative-scaffold series; reported PD4 WT EGFR IC50 4.78 ± 0.73 nM. | abstract/figure examined | EGFR_WT_INHIB_007, EGFR_WT_INHIB_056 | Abstract/figure only; supports WT-compatible scaffold-family diversity, not an exact whole-core matched-pair hop. |
| S11 | [S11] Kumar M, et al. Design and Synthesis of Non-Covalent Imidazo[1,2-a]quinoxaline-Based EGFR Inhibitors. Molecules. 2021;26:1490. DOI: 10.3390/molecules26051490. citeturn9search30 | [S11] primary article; biochemical wild-type EGFR inhibition; imidazo[1,2-a]quinoxaline noncovalent scaffold family with reported WT activities in the low-hundreds-nanomolar range. | abstract/figure examined | EGFR_WT_INHIB_007, EGFR_WT_INHIB_041, EGFR_WT_INHIB_056 | Abstract/figure only; no matched quinazoline-to-imidazoquinoxaline pair, so scaffold hopping remains a family-level heuristic. |
| S12 | [S12] Schwartz PA, et al. Covalent EGFR inhibitor analysis reveals importance of reversible interactions to potency and mechanisms of drug resistance. Proc Natl Acad Sci USA. 2014;111:173–178. DOI: 10.1073/pnas.1313733111. citeturn21search1turn30search23 | [S12] primary article; covalent EGFR inhibitor analysis; reversible binding interactions materially govern useful covalent-inhibitor potency. | abstract/figure examined | EGFR_WT_INHIB_008, EGFR_WT_INHIB_043, EGFR_WT_INHIB_044, EGFR_WT_INHIB_045, EGFR_WT_INHIB_046, EGFR_WT_INHIB_047, EGFR_WT_INHIB_048, EGFR_WT_INHIB_049, EGFR_WT_INHIB_050, EGFR_WT_INHIB_051, EGFR_WT_INHIB_052 | Abstract/figure only; mechanistic support for covalent-design principles, not exact support for every warhead or linker transformation. |
| S13 | [S13] Park JH, et al. Erlotinib binds both inactive and active conformations of the EGFR tyrosine kinase domain. Biochem J. DOI: 10.1042/bj20121513. citeturn12search0turn13search23 | [S13] primary article; experimental EGFR C797S structures; transferable hinge-region water network involving erlotinib aza atoms and kinase backbone/polar residues. | abstract/figure examined | EGFR_WT_INHIB_005, EGFR_WT_INHIB_031, EGFR_WT_INHIB_032, EGFR_WT_INHIB_053 | C797S construct, not experimental wild-type EGFR; used only for transferable hinge/water geometry, never as direct WT inhibition evidence. |
| S14 | [S14] Abo Al-Hamd MG, et al. Recruitment of hexahydroquinoline as anticancer scaffold targeting inhibition of wild and mutants EGFR. J Enzyme Inhib Med Chem. 2023;38(1). DOI: 10.1080/14756366.2023.2241674. citeturn27search27 | [S14] primary article; wild-type-EGFR-active partially saturated hexahydroquinoline scaffold family. | abstract/figure examined | EGFR_WT_INHIB_007, EGFR_WT_INHIB_042 | Abstract/figure only; no verified aromatic-core-to-hexahydroquinoline exact biochemical matched pair. |

direct_wild_type_EGFR_inhibition: 0; no strategy met the primary-result verification criteria.

## 3. Final machine-readable JSON strategy library

```json
{
  "target_property": "EGFR_wild_type_inhibitory_activity",
  "library_name": "EGFR_wild_type_inhibitory_activity_strategy_library",
  "library_version": "draft_v0.3",
  "description": "LLM-ready molecular transformation strategy library for improving biochemical wild-type EGFR inhibitory activity of small molecules in hit-to-lead and lead optimization.",
  "strategies": [
    {
      "strategy_id": "EGFR_WT_INHIB_001",
      "strategy_name": "Preserve a Met793-facing hinge acceptor during core editing",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "hinge-pharmacophore-preserving core editing",
      "required_motif": ["ATP-site heteroaryl hinge binder"],
      "edit_instruction": "Edit the core only if one neutral acceptor remains geometrically aligned to the Met793 backbone NH.",
      "property_liability_or_mechanism": ["loss of the canonical Met793 hinge interaction"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["a wild-type EGFR ATP-site pose identifies the hinge-facing atom"],
      "preserve_constraints": ["preserve the Met793 acceptor vector and principal pocket exit vectors"],
      "expected_directional_changes": ["satisfy_Met793_hinge_geometry", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss", "tautomer_shift"],
      "risk_level": "low",
      "edit_size": "medium",
      "example_edits": [{"from": "quinazoline with Met793-facing N", "to": "aza-fused core retaining an N at the same hinge vector"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_002",
      "strategy_name": "Optimize the aniline-equivalent hydrophobic vector toward the Thr790-adjacent pocket",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "pocket-facing substituent optimization",
      "required_motif": ["aryl substituent directed from the hinge core toward Thr790-adjacent hydrophobic space"],
      "edit_instruction": "Change size or lipophilic shape at the established hydrophobic vector without moving the hinge anchor.",
      "property_liability_or_mechanism": ["underfilled or sterically mismatched gatekeeper-adjacent pocket"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the substituent vector is structurally directed toward wild-type Thr790"],
      "preserve_constraints": ["preserve aryl-core attachment and Met793 hinge geometry"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["selectivity_loss", "solubility_loss", "metabolic_instability"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "pocket-facing aniline H", "to": "pocket-facing aniline ethynyl"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_003",
      "strategy_name": "Tune quinazoline-family peripheral C6 and C7 exit vectors",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "peripheral substituent optimization",
      "required_motif": ["quinazoline-family core with an experimentally supported peripheral exit vector"],
      "edit_instruction": "Install or resize a peripheral substituent only at the scaffold-specific vector supported by wild-type EGFR chemistry or structure.",
      "property_liability_or_mechanism": ["incomplete peripheral occupancy or unfavorable solvent-front geometry"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the exact scaffold position and exit vector are experimentally anchored"],
      "preserve_constraints": ["preserve hinge and aniline-equivalent vectors"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["solubility_loss", "permeability_loss", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "quinazoline C7-H", "to": "quinazoline C7-OMe"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_004",
      "strategy_name": "Exploit an EGFR-compatible inactive back-pocket conformation",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "inactive-state back-pocket extension",
      "required_motif": ["ATP-site hinge binder with an aryl vector toward the alpha-C-adjacent back pocket"],
      "edit_instruction": "Extend the established aryl vector into the lapatinib-like back pocket only when the ligand can support inactive wild-type EGFR.",
      "property_liability_or_mechanism": ["unused back-pocket volume in an inactive EGFR state"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["a wild-type inactive-state structure supports the pocket"],
      "preserve_constraints": ["retain hinge anchoring and the inactive-state-compatible vector"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["solubility_loss", "selectivity_loss", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "aniline para-alkoxy", "to": "aniline para-benzyloxy"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_005",
      "strategy_name": "Preserve or deliberately reorganize a supported hinge-region water network",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water-network polar editing",
      "required_motif": ["polar atom adjacent to an experimentally supported EGFR hinge-region water network"],
      "edit_instruction": "Edit one water-facing acceptor while preserving the direct hinge anchor and a structurally plausible water bridge.",
      "property_liability_or_mechanism": ["suboptimal water-mediated complementarity"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["experimental EGFR geometry defines the water-mediated contact"],
      "preserve_constraints": ["preserve direct Met793 recognition and hinge-core orientation"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "increase_wild_type_binding_affinity"],
      "tradeoff_watchlist": ["potency_loss", "tautomer_shift", "selectivity_loss"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "water-facing hinge-core CH", "to": "water-facing hinge-core N"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_006",
      "strategy_name": "Preorganize linker and stereochemical geometry for the EGFR-bound pose",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "conformational preorganization",
      "required_motif": ["flexible linker or stereochemistry-sensitive side chain in an EGFR-bound pose"],
      "edit_instruction": "Use one linker, ring, or stereochemical edit that lowers strain in the supported bound geometry.",
      "property_liability_or_mechanism": ["ligand strain and conformational entropy"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the bound or covalent-reactive conformation is structurally defined"],
      "preserve_constraints": ["preserve attachment identities and relative exit vectors"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["synthetic_complexity_increase", "potency_loss", "permeability_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-configured pyrrolidine spacer", "to": "S-configured pyrrolidine spacer"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_007",
      "strategy_name": "Scaffold-hop while preserving hinge geometry and exit vectors",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "whole-core scaffold hopping",
      "required_motif": ["ATP-site pharmacophore with mapped hinge and substituent vectors"],
      "edit_instruction": "Replace the core only with a scaffold that reproduces the hinge acceptor and principal EGFR attachment vectors.",
      "property_liability_or_mechanism": ["suboptimal core topology or physicochemical profile"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the replacement can be aligned to the supported wild-type EGFR pharmacophore"],
      "preserve_constraints": ["preserve hinge atom geometry and substituent attachment identities"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "satisfy_Met793_hinge_geometry"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss", "novelty_loss"],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [{"from": "quinazoline hinge core", "to": "imidazo[1,2-a]quinoxaline hinge core with matched vectors"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_008",
      "strategy_name": "Engineer wild-type Cys797 covalency only from a competent reversible complex",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "Cys797-directed covalent design",
      "required_motif": ["ATP-site inhibitor with a structurally validated Cys797-facing exit vector"],
      "edit_instruction": "Install or tune a Cys797 electrophile only after preserving strong reversible recognition and productive attack geometry.",
      "property_liability_or_mechanism": ["insufficient Cys797 capture or geometry-driven covalent inefficiency"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["wild-type Cys797 engagement is experimentally or structurally supported"],
      "preserve_constraints": ["preserve reversible ATP-site contacts and Cys797 trajectory"],
      "expected_directional_changes": ["improve_Cys797_engagement", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["off_target_covalency", "selectivity_loss", "glutathione_reactivity"],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [{"from": "Cys797-directed saturated amide", "to": "Cys797-directed E-acrylamide"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_009",
      "strategy_name": "Tune solvent-front tails without perturbing the ATP-site pharmacophore",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "solvent-front side-chain optimization",
      "required_motif": ["solvent-exposed tail attached at a validated EGFR exit vector"],
      "edit_instruction": "Change tail length, branching, or terminal functionality while holding the buried core and attachment vector fixed.",
      "property_liability_or_mechanism": ["solvent-front conformational mismatch"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the modified atoms remain solvent exposed in the supported EGFR pose"],
      "preserve_constraints": ["preserve core attachment atom and exit vector"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["permeability_loss", "hERG_risk", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "solvent-front morpholine", "to": "solvent-front piperazine"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_010",
      "strategy_name": "Replace a hinge core while retaining the Met793 acceptor vector",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "whole_core_replacement",
      "required_motif": ["heteroaryl hinge core with a mapped Met793-facing acceptor"],
      "edit_instruction": "Replace the core with a quinazoline-like aza core placing one acceptor at the same Met793 vector.",
      "property_liability_or_mechanism": ["core optimization without loss of hinge anchoring"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the replacement preserves the supported hinge pose"],
      "preserve_constraints": ["preserve acceptor position and substituent exit vectors"],
      "expected_directional_changes": ["satisfy_Met793_hinge_geometry", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss"],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [{"from": "aza-hinge core A", "to": "quinazoline-like core with matched hinge N"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_011",
      "strategy_name": "Insert a ring nitrogen at the Met793-facing hinge position",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "ring_CH_to_N_insertion",
      "required_motif": ["hinge-core CH geometrically facing the Met793 backbone NH"],
      "edit_instruction": "Replace the mapped hinge-facing ring CH with N without moving other ring attachments.",
      "property_liability_or_mechanism": ["missing hinge acceptor"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the new N can remain neutral and correctly oriented"],
      "preserve_constraints": ["preserve ring size, substituent positions, and exit vectors"],
      "expected_directional_changes": ["satisfy_Met793_hinge_geometry", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["tautomer_shift", "solubility_change", "selectivity_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "Met793-facing azaaryl C-H", "to": "Met793-facing azaaryl N"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_012",
      "strategy_name": "Delete a buried noninteracting ring nitrogen",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_N_to_CH_deletion",
      "required_motif": ["buried ring N lacking a supported EGFR interaction"],
      "edit_instruction": "Replace the noninteracting ring N with CH while holding ring size and substituent positions fixed.",
      "property_liability_or_mechanism": ["buried unsatisfied polarity and desolvation cost"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the N is not required for hinge recognition, water bridging, or ionization"],
      "preserve_constraints": ["preserve ring topology and pharmacophore vectors"],
      "expected_directional_changes": ["increase_wild_type_binding_affinity", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["potency_loss", "solubility_loss"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "buried noninteracting azaaryl N", "to": "isosteric azaaryl C-H"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_013",
      "strategy_name": "Relocate a hinge-core nitrogen to align with Met793",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "ring_N_relocation",
      "required_motif": ["aza-hinge core with a ring N misaligned from Met793"],
      "edit_instruction": "Move the ring N to the neighboring nonequivalent position that faces Met793.",
      "property_liability_or_mechanism": ["misaligned hinge acceptor geometry"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["attachment vectors survive the aza-regioisomer change"],
      "preserve_constraints": ["preserve ring size and external attachment identities"],
      "expected_directional_changes": ["satisfy_Met793_hinge_geometry", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["tautomer_shift", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "aza core with N one position from hinge vector", "to": "aza regioisomer with N facing Met793"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_014",
      "strategy_name": "Relocate aniline halogens to a wild-type-favored pattern",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_regiochemistry_change",
      "required_motif": ["3-chloro-4-fluorophenylamino EGFR pocket group"],
      "edit_instruction": "Relocate the halogen pattern to 2-fluoro-3-chloro while retaining the aniline-core bond.",
      "property_liability_or_mechanism": ["suboptimal wild-type hydrophobic-pocket shape complementarity"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the aniline vector occupies the same WT EGFR hydrophobic region"],
      "preserve_constraints": ["preserve aniline attachment and remaining pharmacophore"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["selectivity_loss", "metabolic_instability"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "3-Cl-4-F-phenylamino", "to": "2-F-3-Cl-phenylamino"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_015",
      "strategy_name": "Install chlorine at a pocket-facing aniline carbon",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "halogen_installation",
      "required_motif": ["aniline pocket-facing C-H at a structurally defined hydrophobic vector"],
      "edit_instruction": "Replace the mapped pocket-facing aniline H with Cl at the same aromatic carbon.",
      "property_liability_or_mechanism": ["underfilled hydrophobic pocket"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["wild-type EGFR has free hydrophobic volume at that vector"],
      "preserve_constraints": ["preserve aniline regiochemistry and hinge geometry"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["selectivity_loss", "solubility_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "pocket-facing aniline C-H", "to": "pocket-facing aniline C-Cl"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_016",
      "strategy_name": "Install ethynyl at an erlotinib-like gatekeeper vector",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "ethynyl_installation",
      "required_motif": ["aryl C-H directed toward the WT Thr790-adjacent hydrophobic region"],
      "edit_instruction": "Replace the mapped aryl H with ethynyl while retaining the aryl-core vector.",
      "property_liability_or_mechanism": ["underoccupied gatekeeper-adjacent hydrophobic volume"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the narrow ethynyl trajectory fits the supported WT pocket"],
      "preserve_constraints": ["preserve aromatic attachment position and hinge pharmacophore"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["steric_clash", "selectivity_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "gatekeeper-facing aryl H", "to": "gatekeeper-facing aryl-CCH"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_017",
      "strategy_name": "Grow a para alkoxy substituent into the inactive-state back pocket",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "back_pocket_substituent_growth",
      "required_motif": ["aniline para-alkoxy vector directed toward the inactive-state back pocket"],
      "edit_instruction": "Replace the short para alkoxy group with benzyloxy at the same aromatic carbon.",
      "property_liability_or_mechanism": ["unused inactive-state back-pocket volume"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the inhibitor can bind an inactive WT EGFR conformation"],
      "preserve_constraints": ["preserve aniline attachment and para exit vector"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["solubility_loss", "potency_loss", "metabolic_instability"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "para-methoxy aniline", "to": "para-benzyloxy aniline"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_018",
      "strategy_name": "Contract an overgrown back-pocket benzyloxy substituent",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "back_pocket_substituent_contraction",
      "required_motif": ["aniline benzyloxy substituent directed into the WT EGFR back pocket"],
      "edit_instruction": "Replace benzyloxy with a shorter alkoxy group at the same aromatic carbon.",
      "property_liability_or_mechanism": ["back-pocket overfill or conformational penalty"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["structure indicates steric crowding or excess reach"],
      "preserve_constraints": ["preserve attachment atom and aniline vector"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "para-benzyloxy aniline", "to": "para-ethoxy aniline"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_019",
      "strategy_name": "Install methoxy at quinazoline C7",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "C7_alkoxy_installation",
      "required_motif": ["4-anilinoquinazoline bearing C7-H"],
      "edit_instruction": "Replace quinazoline C7-H with C7-OMe.",
      "property_liability_or_mechanism": ["loss of a favorable peripheral substituent contribution"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["C7 corresponds to the experimentally supported quinazoline vector"],
      "preserve_constraints": ["preserve quinazoline hinge atoms and 4-anilino vector"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["metabolic_instability", "selectivity_loss"],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [{"from": "4-anilino-7-H-quinazoline", "to": "4-anilino-7-methoxyquinazoline"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_020",
      "strategy_name": "Install a benzamide substituent at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "C6_benzamide_installation",
      "required_motif": ["4-anilinoquinazoline bearing C6-H"],
      "edit_instruction": "Replace C6-H with a C6-benzamide substituent while retaining the hinge and aniline vectors.",
      "property_liability_or_mechanism": ["unoccupied C6 peripheral region"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["C6 is a supported WT EGFR peripheral exit vector"],
      "preserve_constraints": ["preserve quinazoline hinge geometry and C6 attachment identity"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["solubility_loss", "permeability_loss", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "quinazoline C6-H", "to": "quinazoline C6-benzamide"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_021",
      "strategy_name": "Install a 2-methoxyethoxy group at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "C6_alkoxy_installation",
      "required_motif": ["quinazoline bearing C6-H"],
      "edit_instruction": "Replace C6-H with C6-O-CH2-CH2-OCH3.",
      "property_liability_or_mechanism": ["unused solvent-front C6 vector"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["WT EGFR geometry places C6 toward a tolerable peripheral region"],
      "preserve_constraints": ["preserve hinge and aniline vectors"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_instability"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "quinazoline C6-H", "to": "quinazoline C6-(2-methoxyethoxy)"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_022",
      "strategy_name": "Install a 2-methoxyethoxy group at quinazoline C7",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "C7_alkoxy_installation",
      "required_motif": ["quinazoline bearing C7-H"],
      "edit_instruction": "Replace C7-H with C7-O-CH2-CH2-OCH3.",
      "property_liability_or_mechanism": ["unused solvent-front C7 vector"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["WT EGFR geometry places C7 toward the solvent front"],
      "preserve_constraints": ["preserve hinge and aniline vectors"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_instability"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "quinazoline C7-H", "to": "quinazoline C7-(2-methoxyethoxy)"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_023",
      "strategy_name": "Convert a C7-monoalkoxy quinazoline to a matched C6,C7-dialkoxy analogue",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "matched_second_alkoxy_installation",
      "required_motif": ["4-anilinoquinazoline bearing a C7 alkoxy group and C6-H"],
      "edit_instruction": "Install the same alkoxy class at C6 while retaining the existing C7 alkoxy group.",
      "property_liability_or_mechanism": ["underutilized adjacent peripheral vector"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["both C6 and C7 vectors are compatible with the supported WT pose"],
      "preserve_constraints": ["preserve C7 substituent identity and hinge geometry"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["solubility_loss", "permeability_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "6-H-7-(2-methoxyethoxy) quinazoline", "to": "6,7-bis(2-methoxyethoxy) quinazoline"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_024",
      "strategy_name": "Extend a quinazoline C7 solvent-facing alkoxy tail by one ethylene unit",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "side_chain_homologation",
      "required_motif": ["quinazoline C7 alkoxy tail with a fixed core oxygen attachment"],
      "edit_instruction": "Insert one -CH2CH2- unit into the C7 tail distal to the core oxygen.",
      "property_liability_or_mechanism": ["insufficient solvent-front reach"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the C7 vector is solvent facing and has longitudinal free volume"],
      "preserve_constraints": ["preserve C7 core-O attachment and terminal functionality"],
      "expected_directional_changes": ["preserve_vector_geometry", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["entropy_penalty", "permeability_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "C7-O-CH2CH2-NR2", "to": "C7-O-CH2CH2-CH2CH2-NR2"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_025",
      "strategy_name": "Shorten a quinazoline C7 solvent-facing alkoxy tail by one ethylene unit",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "side_chain_dehomologation",
      "required_motif": ["quinazoline C7 alkoxy tail containing a removable -CH2CH2- unit"],
      "edit_instruction": "Delete one -CH2CH2- unit distal to the C7 core oxygen.",
      "property_liability_or_mechanism": ["excess solvent-front linker length"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the supported pose indicates excess reach or back-folding"],
      "preserve_constraints": ["preserve C7 core-O attachment and terminal functionality"],
      "expected_directional_changes": ["preserve_vector_geometry", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["potency_loss", "solubility_change"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "C7-O-CH2CH2-CH2CH2-NR2", "to": "C7-O-CH2CH2-NR2"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_026",
      "strategy_name": "Annulate adjacent C6 and C7 oxygen substituents into a dioxygenated fused ring",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "core_edge_annulation",
      "required_motif": ["quinazoline with adjacent C6 and C7 oxygen substituents"],
      "edit_instruction": "Join the adjacent oxygen-bearing substituents into a fused dioxygenated annulus.",
      "property_liability_or_mechanism": ["peripheral flexibility and vector preorganization"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["annulation preserves the quinazoline hinge orientation"],
      "preserve_constraints": ["preserve C6/C7 attachment identities and 4-anilino vector"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "6,7-dialkoxy quinazoline", "to": "6,7-fused dioxygenated-ring quinazoline"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_027",
      "strategy_name": "Replace a solvent-front morpholine with piperazine",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "heterocycle_replacement",
      "required_motif": ["solvent-exposed morpholine tail at a validated EGFR exit vector"],
      "edit_instruction": "Replace morpholine with piperazine at the same attachment atom.",
      "property_liability_or_mechanism": ["suboptimal solvent-front polarity or basicity"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the heterocycle remains solvent exposed"],
      "preserve_constraints": ["preserve tail attachment atom and linker length"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["hERG_risk", "permeability_loss", "selectivity_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "core-attached morpholine", "to": "core-attached piperazine"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_028",
      "strategy_name": "Install a tertiary amine on a neutral solvent-front alkoxy tail",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "basic_amine_installation",
      "required_motif": ["neutral solvent-exposed alkoxy tail at a validated EGFR exit vector"],
      "edit_instruction": "Replace the terminal neutral carbon group with N,N-dimethylamino while retaining tail length.",
      "property_liability_or_mechanism": ["suboptimal solvent-front electrostatics or solvation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the terminal group is fully solvent exposed"],
      "preserve_constraints": ["preserve core attachment and linker atom count"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["hERG_risk", "lysosomal_trapping", "permeability_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "Ar-O-(CH2)3-CH3", "to": "Ar-O-(CH2)3-N(CH3)2"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_029",
      "strategy_name": "Remove a tertiary amine from a solvent-front tail",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "basic_amine_removal",
      "required_motif": ["solvent-exposed tertiary aminoalkyl tail"],
      "edit_instruction": "Replace the terminal tertiary amine with a neutral carbon group while preserving chain length.",
      "property_liability_or_mechanism": ["excess ionization or unfavorable solvent-front electrostatics"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the basic center is not required for a specific EGFR interaction"],
      "preserve_constraints": ["preserve exit vector and approximate chain length"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["solubility_loss", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "Ar-(CH2)3-N(CH3)2", "to": "Ar-(CH2)3-CH(CH3)2"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_030",
      "strategy_name": "Replace a tertiary aminoalkyl terminus with morpholine",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "basic_amine_replacement",
      "required_motif": ["solvent-exposed tertiary aminoalkyl tail"],
      "edit_instruction": "Replace the terminal tertiary dialkylamine with a morpholine ring at the same tail vector.",
      "property_liability_or_mechanism": ["suboptimal basicity and solvent-front conformational freedom"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the terminus is solvent exposed and ring insertion does not clash"],
      "preserve_constraints": ["preserve core attachment and exit vector"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["permeability_loss", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "terminal N,N-dimethylamino tail", "to": "terminal morpholine tail"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_031",
      "strategy_name": "Install a water-facing ring nitrogen",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water_network_acceptor_installation",
      "required_motif": ["hinge-region ring CH facing a supported EGFR water network"],
      "edit_instruction": "Replace the mapped water-facing ring CH with N.",
      "property_liability_or_mechanism": ["missing water-mediated acceptor"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["experimental geometry supports a water bridge at the new N"],
      "preserve_constraints": ["preserve direct Met793 anchor and ring attachments"],
      "expected_directional_changes": ["increase_wild_type_binding_affinity", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["tautomer_shift", "potency_loss"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "water-facing heteroaryl C-H", "to": "water-facing heteroaryl N"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_032",
      "strategy_name": "Delete a water-facing ring nitrogen when the supported network is unfavorable",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water_network_acceptor_deletion",
      "required_motif": ["water-facing ring N outside the essential Met793 anchor"],
      "edit_instruction": "Replace the selected water-facing ring N with CH while preserving the primary hinge acceptor.",
      "property_liability_or_mechanism": ["unfavorable hydration or desolvation cost"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the N does not make a required direct interaction and water-network removal is structurally plausible"],
      "preserve_constraints": ["preserve primary hinge geometry and ring attachments"],
      "expected_directional_changes": ["increase_wild_type_binding_affinity", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["potency_loss", "solubility_loss"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "secondary water-facing aza N", "to": "C-H at the same ring position"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_033",
      "strategy_name": "Cyclize a flexible EGFR-facing linker",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "linker_cyclization",
      "required_motif": ["flexible acyclic linker with two attachment atoms compatible with ring closure"],
      "edit_instruction": "Replace the acyclic spacer with a small ring preserving both attachment identities.",
      "property_liability_or_mechanism": ["excess flexibility and conformational entropy"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["a ring conformer reproduces the supported EGFR-bound vectors"],
      "preserve_constraints": ["preserve linker endpoints and relative exit vectors"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["synthetic_complexity_increase", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "acyclic aminoalkyl spacer", "to": "pyrrolidine spacer with matched attachments"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_034",
      "strategy_name": "Shorten a noncovalent linker by one atom",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_shortening",
      "required_motif": ["flexible noncovalent linker with excess reach"],
      "edit_instruction": "Delete one methylene-equivalent while retaining both linker attachment atoms.",
      "property_liability_or_mechanism": ["excess linker length and conformational entropy"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the supported pose shows overshoot or linker buckling"],
      "preserve_constraints": ["preserve endpoint identities and core orientation"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "steric_clash"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "core-(CH2)3-tail", "to": "core-(CH2)2-tail"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_035",
      "strategy_name": "Lengthen a noncovalent linker by one atom",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_lengthening",
      "required_motif": ["short noncovalent linker that under-reaches a supported EGFR region"],
      "edit_instruction": "Insert one methylene-equivalent while retaining both linker endpoints.",
      "property_liability_or_mechanism": ["insufficient linker reach"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the supported pose shows a distance deficit"],
      "preserve_constraints": ["preserve endpoint identities and exit vectors"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["entropy_penalty", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "core-(CH2)2-tail", "to": "core-(CH2)3-tail"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_036",
      "strategy_name": "Replace a nonessential linker ether oxygen with methylene",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_atom_replacement",
      "required_motif": ["noncovalent linker containing an ether oxygen lacking a required EGFR contact"],
      "edit_instruction": "Replace the selected linker O with CH2 at fixed linker endpoints.",
      "property_liability_or_mechanism": ["unnecessary polarity and altered linker torsion"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the oxygen is not part of a required direct or water-mediated interaction"],
      "preserve_constraints": ["preserve linker endpoints and total topology"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["solubility_loss", "metabolic_instability"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "core-CH2-O-CH2-tail", "to": "core-CH2-CH2-CH2-tail"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_037",
      "strategy_name": "Replace a rotatable linker bond with a trans alkene",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_bond_order_editing",
      "required_motif": ["linker single bond whose extended geometry matches the EGFR-bound pose"],
      "edit_instruction": "Replace the selected rotatable C-C single bond with an E-alkene at the same endpoints.",
      "property_liability_or_mechanism": ["torsional entropy and bound-state preorganization"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the required bound torsion is compatible with trans-alkene geometry"],
      "preserve_constraints": ["preserve linker endpoints and substitution pattern"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "synthetic_complexity_increase"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "core-CH2-CH2-tail", "to": "core-CH=CH-tail with E geometry"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_038",
      "strategy_name": "Invert a pyrrolidine warhead spacer from R to S",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "stereochemical_inversion",
      "required_motif": ["R-configured pyrrolidine spacer controlling an EGFR-facing substituent trajectory"],
      "edit_instruction": "Invert the mapped pyrrolidine stereocenter from R to S without changing connectivity.",
      "property_liability_or_mechanism": ["bound-state torsional strain and unfavorable Cys797 trajectory"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the S geometry better matches a supported WT EGFR-bound conformation"],
      "preserve_constraints": ["preserve ring size, attachment atoms, and substituent identity"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "stereochemical_complexity"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "R-pyrrolidine spacer", "to": "S-pyrrolidine spacer"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_039",
      "strategy_name": "Install an S stereocenter in a geometry-controlling side chain",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "stereocenter_installation",
      "required_motif": ["achiral side chain whose local geometry controls an EGFR-facing substituent"],
      "edit_instruction": "Replace the selected prochiral linker carbon with an S-configured substituted carbon.",
      "property_liability_or_mechanism": ["insufficient conformational bias"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the S configuration is compatible with the supported bound geometry"],
      "preserve_constraints": ["preserve linker endpoints and pharmacophore vectors"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["synthetic_complexity_increase", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "achiral CH2 spacer center", "to": "S-CH(CH3) spacer center"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_040",
      "strategy_name": "Contract a piperidine warhead spacer to pyrrolidine",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_contraction",
      "required_motif": ["six-membered piperidine spacer with fixed core and distal attachment atoms"],
      "edit_instruction": "Replace piperidine with pyrrolidine while preserving the corresponding two attachment identities.",
      "property_liability_or_mechanism": ["suboptimal spacer geometry and warhead trajectory"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the five-membered ring can reproduce the supported attachment vectors"],
      "preserve_constraints": ["preserve core and distal attachment atoms and stereochemistry"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "stereochemical_complexity"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "piperidine spacer", "to": "pyrrolidine spacer with matched attachments"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_041",
      "strategy_name": "Replace quinazoline with an imidazo[1,2-a]quinoxaline hinge core",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "whole_core_scaffold_hop",
      "required_motif": ["quinazoline-like ATP-site pharmacophore with mapped hinge and exit vectors"],
      "edit_instruction": "Replace the quinazoline core with imidazo[1,2-a]quinoxaline while aligning the hinge acceptor and substituent vectors.",
      "property_liability_or_mechanism": ["core-dependent recognition and topology"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the new core can reproduce WT EGFR hinge geometry"],
      "preserve_constraints": ["preserve hinge acceptor and principal substituent vectors"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "satisfy_Met793_hinge_geometry"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss", "solubility_loss"],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [{"from": "quinazoline hinge core", "to": "imidazo[1,2-a]quinoxaline hinge core"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_042",
      "strategy_name": "Replace an aromatic quinoline-like core with a hexahydroquinoline-like core",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "partial_core_saturation",
      "required_motif": ["aromatic quinoline-like EGFR-binding core with mapped substituent attachments"],
      "edit_instruction": "Partially saturate the carbocyclic portion to a hexahydroquinoline-like topology while retaining key attachments.",
      "property_liability_or_mechanism": ["excess planarity and suboptimal three-dimensional fit"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the hinge-recognition motif remains intact after partial saturation"],
      "preserve_constraints": ["preserve hinge atoms and substituent attachment identities"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["potency_loss", "stereochemical_complexity", "synthetic_complexity_increase"],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [{"from": "aromatic quinoline-like core", "to": "hexahydroquinoline-like partially saturated core"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_043",
      "strategy_name": "Install an E-acrylamide at a validated Cys797-directed amide vector",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "warhead_installation",
      "required_motif": ["Cys797-directed saturated amide at a structurally validated wild-type EGFR exit vector"],
      "edit_instruction": "Convert the saturated carbon chain adjacent to the amide carbonyl into an E-alpha,beta-unsaturated acrylamide while retaining the core attachment.",
      "property_liability_or_mechanism": ["missing productive Cys797 covalent capture"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["a WT EGFR pose places the beta carbon on a productive Cys797 trajectory"],
      "preserve_constraints": ["preserve hinge contacts, amide attachment, exit vector, and linker length"],
      "expected_directional_changes": ["improve_Cys797_engagement", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["off_target_covalency", "selectivity_loss", "metabolic_instability"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "Cys797-directed saturated butanamide", "to": "same vector bearing an E-butenamide Michael acceptor"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_044",
      "strategy_name": "Remove an E-acrylamide by saturating its Michael acceptor",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "warhead_deletion",
      "required_motif": ["Cys797-directed E-acrylamide on an otherwise competent WT EGFR ATP-site inhibitor"],
      "edit_instruction": "Hydrogenate the acrylamide C=C bond to the corresponding saturated amide without moving the attachment point.",
      "property_liability_or_mechanism": ["covalent-warhead strain or misalignment"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the reversible pharmacophore is competent but the electrophile compromises geometry"],
      "preserve_constraints": ["preserve hinge core, amide attachment, linker length, and exit vector"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["potency_loss", "loss_of_residence_time", "selectivity_loss"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "Cys797-directed E-acrylamide", "to": "corresponding saturated amide"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_045",
      "strategy_name": "Replace an E-acrylamide with a propiolamide",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "warhead_replacement",
      "required_motif": ["Cys797-directed E-acrylamide at a validated WT EGFR vector"],
      "edit_instruction": "Replace the alpha,beta-unsaturated C=C unit with C≡C to give the corresponding propiolamide.",
      "property_liability_or_mechanism": ["insufficient covalent capture despite a competent reversible complex"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["Cys797 is reachable but acrylamide capture is kinetically weak"],
      "preserve_constraints": ["preserve amide attachment, core pose, linker length, and trajectory"],
      "expected_directional_changes": ["improve_Cys797_engagement", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["off_target_covalency", "glutathione_reactivity", "selectivity_loss"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "Cys797-directed E-acrylamide", "to": "corresponding propiolamide"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_046",
      "strategy_name": "Replace a propiolamide with an E-acrylamide",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "warhead_replacement",
      "required_motif": ["Cys797-directed propiolamide at a validated WT EGFR vector"],
      "edit_instruction": "Replace the C≡C unit with an E-alpha,beta-unsaturated C=C unit to give the corresponding acrylamide.",
      "property_liability_or_mechanism": ["excess intrinsic electrophile reactivity"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the bound geometry is favorable enough for the less-reactive acrylamide"],
      "preserve_constraints": ["preserve amide attachment, core pose, linker length, and trajectory"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "improve_Cys797_engagement"],
      "tradeoff_watchlist": ["potency_loss", "off_target_covalency"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "Cys797-directed propiolamide", "to": "corresponding E-acrylamide"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_047",
      "strategy_name": "Replace a Cys797-directed E-acrylamide with an E-acrylate",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "warhead_heteroatom_replacement",
      "required_motif": ["Cys797-directed E-acrylamide at a validated solvent-front attachment"],
      "edit_instruction": "Replace the amide-N linkage to the carbonyl with the corresponding ester-O linkage while retaining the E-Michael acceptor.",
      "property_liability_or_mechanism": ["suboptimal electrophile electronics or local trajectory"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the Cys797 vector tolerates an ester linkage"],
      "preserve_constraints": ["preserve core attachment, alkene geometry, and Cys797-facing vector"],
      "expected_directional_changes": ["improve_Cys797_engagement", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["hydrolytic_instability", "off_target_covalency", "potency_loss"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "Cys797-directed E-acrylamide", "to": "corresponding E-acrylate"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_048",
      "strategy_name": "Shorten a Cys797-directed warhead linker by one atom",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_shortening",
      "required_motif": ["Cys797-directed electrophile connected through a flexible linker"],
      "edit_instruction": "Delete one methylene-equivalent from the warhead linker while retaining both attachment identities.",
      "property_liability_or_mechanism": ["electrophile overshoot relative to Cys797"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["a supported pose indicates excess warhead reach"],
      "preserve_constraints": ["preserve linker endpoints, electrophile class, and ATP-site pharmacophore"],
      "expected_directional_changes": ["improve_Cys797_engagement", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "off_target_covalency"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "core-X-CH2-CH2-warhead", "to": "core-X-CH2-warhead"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_049",
      "strategy_name": "Lengthen a Cys797-directed warhead linker by one atom",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_lengthening",
      "required_motif": ["Cys797-directed electrophile connected through a short linker"],
      "edit_instruction": "Insert one methylene-equivalent into the warhead linker while retaining both attachment identities.",
      "property_liability_or_mechanism": ["electrophile under-reach relative to Cys797"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["a supported pose shows that the electrophile falls short"],
      "preserve_constraints": ["preserve linker endpoints, electrophile class, and ATP-site pharmacophore"],
      "expected_directional_changes": ["improve_Cys797_engagement", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["entropy_penalty", "potency_loss", "off_target_covalency"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "core-X-CH2-warhead", "to": "core-X-CH2-CH2-warhead"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_050",
      "strategy_name": "Replace an ether oxygen in a Cys797-directed linker with methylene",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_atom_replacement",
      "required_motif": ["Cys797-directed electrophile linker containing a nonessential ether oxygen"],
      "edit_instruction": "Replace the selected linker O with CH2 without changing linker endpoints.",
      "property_liability_or_mechanism": ["unfavorable linker torsion or desolvation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the ether oxygen does not make a required EGFR interaction"],
      "preserve_constraints": ["preserve endpoints, electrophile class, and hinge pharmacophore"],
      "expected_directional_changes": ["improve_Cys797_engagement", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["solubility_loss", "potency_loss"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "core-CH2-O-CH2-warhead", "to": "core-CH2-CH2-CH2-warhead"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_051",
      "strategy_name": "Branch a linear Cys797-directed warhead linker",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_branching",
      "required_motif": ["linear Cys797-directed electrophile linker with a substitutable carbon"],
      "edit_instruction": "Replace one linker CH2 with CH(CH3) while retaining both linker endpoints.",
      "property_liability_or_mechanism": ["poor torsional bias toward Cys797"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["a supported pose identifies a branch site that favors the productive trajectory"],
      "preserve_constraints": ["preserve endpoints, electrophile class, and created stereochemistry"],
      "expected_directional_changes": ["improve_Cys797_engagement", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["steric_clash", "potency_loss", "stereochemical_complexity"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "core-CH2-CH2-warhead", "to": "core-CH2-CH(CH3)-warhead"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_052",
      "strategy_name": "Cyclize a flexible Cys797-directed warhead linker",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "linker_cyclization",
      "required_motif": ["flexible Cys797-directed linker compatible with a small-ring replacement"],
      "edit_instruction": "Replace the acyclic spacer with a small cyclic spacer retaining the core and warhead attachment identities.",
      "property_liability_or_mechanism": ["poor electrophile reach and orientation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["a low-energy ring conformer places the electrophile on the Cys797 trajectory"],
      "preserve_constraints": ["preserve attachment atoms, electrophile class, and required stereochemistry"],
      "expected_directional_changes": ["improve_Cys797_engagement", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "synthetic_complexity_increase", "stereochemical_complexity"],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [{"from": "acyclic aminoalkyl warhead spacer", "to": "pyrrolidine-based warhead spacer with matched attachments"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_053",
      "strategy_name": "Relocate a water-bridging ring nitrogen to an adjacent aza position",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "acceptor_repositioning",
      "required_motif": ["aza-hinge ring containing a nitrogen participating in a supported EGFR water bridge"],
      "edit_instruction": "Move the water-facing N to the adjacent nonequivalent ring position while preserving the hinge-contacting atom.",
      "property_liability_or_mechanism": ["suboptimal water-network geometry"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the adjacent aza position retains compatible water geometry"],
      "preserve_constraints": ["preserve Met793 hinge geometry and ring attachment vectors"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "increase_wild_type_binding_affinity"],
      "tradeoff_watchlist": ["potency_loss", "tautomer_shift", "selectivity_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "water-bridging aza core with N at position A", "to": "aza-regioisomer with N at adjacent position B"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_054",
      "strategy_name": "Relocate a quinazoline alkoxy substituent from C6 to C7",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "substituent_relocation",
      "required_motif": ["quinazoline bearing a C6 alkoxy substituent and C7-H"],
      "edit_instruction": "Move the unchanged alkoxy group from C6 to C7.",
      "property_liability_or_mechanism": ["suboptimal peripheral exit-vector geometry"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["a WT structure shows that C7 better accommodates the same alkoxy group"],
      "preserve_constraints": ["preserve alkoxy identity, hinge core, and aniline attachment"],
      "expected_directional_changes": ["preserve_vector_geometry", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "6-alkoxy-7-H quinazoline", "to": "6-H-7-alkoxy quinazoline"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_055",
      "strategy_name": "Relocate a quinazoline solvent-facing tail from C6 to C7",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "exit_vector_relocation",
      "required_motif": ["quinazoline bearing a solvent-facing tail at C6 and C7-H"],
      "edit_instruction": "Move the identical tail attachment from C6 to C7 while retaining tail composition and attachment atom.",
      "property_liability_or_mechanism": ["exit-vector strain or poor solvent-front accommodation"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["structural comparison identifies C7 as the lower-strain solvent exit"],
      "preserve_constraints": ["preserve tail constitution, hinge geometry, and aniline vector"],
      "expected_directional_changes": ["preserve_vector_geometry", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "C6-attached quinazoline solvent tail", "to": "identical tail attached at C7"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_056",
      "strategy_name": "Fuse a second aza ring onto a monocyclic hinge-binding core",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "core_ring_fusion",
      "required_motif": ["monocyclic aza-heteroaryl hinge binder with an available annulation edge"],
      "edit_instruction": "Annulate a second aza-containing ring while retaining the Met793-facing acceptor and substituent vectors.",
      "property_liability_or_mechanism": ["insufficient hinge-core rigidity or topology"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the fused topology reproduces WT EGFR hinge atom positions"],
      "preserve_constraints": ["preserve Met793 acceptor and principal attachment identities"],
      "expected_directional_changes": ["satisfy_Met793_hinge_geometry", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["potency_loss", "solubility_loss", "novelty_loss"],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [{"from": "monocyclic aza-hinge core", "to": "fused bicyclic aza-hinge core with aligned acceptor"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_057",
      "strategy_name": "Replace a hinge core to add a Met793-facing ring nitrogen",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "whole_core_replacement",
      "required_motif": ["heteroaryl hinge core lacking a correctly positioned Met793 acceptor"],
      "edit_instruction": "Replace the entire core with an aza-heteroaryl scaffold adding one Met793-facing ring N.",
      "property_liability_or_mechanism": ["missing canonical hinge acceptor"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the replacement preserves the remaining ATP-site pharmacophore"],
      "preserve_constraints": ["preserve pocket and solvent-front attachment identities"],
      "expected_directional_changes": ["satisfy_Met793_hinge_geometry", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["selectivity_loss", "tautomer_shift", "solubility_change"],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [{"from": "hinge-binding carbocycle lacking a Met793 acceptor", "to": "aza-heteroaryl core with one Met793-facing ring N"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_058",
      "strategy_name": "Replace an aza hinge core with a regioisomer that repositions the Met793 acceptor",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "whole_core_regioisomer_replacement",
      "required_motif": ["aza-heteroaryl core whose principal acceptor is misaligned with Met793"],
      "edit_instruction": "Replace the core with an aza-regioisomer moving its principal N to the Met793-facing position.",
      "property_liability_or_mechanism": ["misaligned hinge acceptor in the existing core topology"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the regioisomer preserves intended ATP-site orientation"],
      "preserve_constraints": ["preserve external attachment identities and core size"],
      "expected_directional_changes": ["satisfy_Met793_hinge_geometry", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "tautomer_shift", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [{"from": "aza core with acceptor at nonproductive position", "to": "aza-core regioisomer with Met793-facing acceptor"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_059",
      "strategy_name": "Delete a pocket-facing aniline chlorine",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "dehalogenation",
      "required_motif": ["aniline-equivalent chloro substituent directed toward the WT Thr790-adjacent pocket"],
      "edit_instruction": "Replace the selected pocket-facing Cl with H at the same aromatic position.",
      "property_liability_or_mechanism": ["steric overfill near the wild-type gatekeeper"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["a WT EGFR pose indicates steric crowding at that chlorine vector"],
      "preserve_constraints": ["preserve aniline attachment and remaining regiochemistry"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss", "metabolic_instability"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "pocket-facing chloroaniline substituent", "to": "hydrogen at the same aniline position"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_060",
      "strategy_name": "Branch a linear pocket-facing hydrophobe",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "hydrophobe_branching",
      "required_motif": ["small linear alkyl substituent directed into the WT Thr790-adjacent pocket"],
      "edit_instruction": "Replace the linear alkyl group with a singly branched close analogue at the same attachment atom.",
      "property_liability_or_mechanism": ["suboptimal local hydrophobic shape complementarity"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["WT EGFR structure shows lateral free volume near the existing substituent"],
      "preserve_constraints": ["preserve attachment atom and hinge pharmacophore"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["steric_clash", "selectivity_loss", "solubility_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "aniline-ethyl substituent", "to": "aniline-isopropyl substituent at the same vector"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_061",
      "strategy_name": "Replace a pocket-facing aniline chlorine with ethynyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "hydrophobe_class_replacement",
      "required_motif": ["aniline-equivalent chloro substituent directed toward the WT gatekeeper-adjacent pocket"],
      "edit_instruction": "Replace the selected Cl with ethynyl at the same aromatic carbon.",
      "property_liability_or_mechanism": ["insufficient axial reach into hydrophobic pocket space"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the WT pose shows pocket depth beyond chlorine without a steric block"],
      "preserve_constraints": ["preserve aromatic attachment position and hinge pharmacophore"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["steric_clash", "selectivity_loss", "metabolic_instability"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "pocket-facing chloro substituent", "to": "ethynyl at the same aromatic carbon"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_062",
      "strategy_name": "Install an amino group at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "amino_installation",
      "required_motif": ["4-anilinoquinazoline bearing C6-H"],
      "edit_instruction": "Replace C6-H with C6-NH2 while retaining C7 substitution and the 4-anilino vector.",
      "property_liability_or_mechanism": ["missing polar attachment handle on a solvent-front trajectory"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the WT pose shows C6 directed toward the solvent-front Cys797 region"],
      "preserve_constraints": ["preserve quinazoline hinge geometry and C6 regiochemistry"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "permeability_loss", "metabolic_instability"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "4-anilino-6-H-quinazoline", "to": "4-anilino-6-aminoquinazoline"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_063",
      "strategy_name": "Replace a quinazoline C6 alkoxy group with amino",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "substituent_class_replacement",
      "required_motif": ["4-anilinoquinazoline bearing a C6 alkoxy substituent"],
      "edit_instruction": "Replace C6-OR with C6-NH2 at the same ring carbon.",
      "property_liability_or_mechanism": ["suboptimal C6 polarity or linker chemistry"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["C6 is a validated solvent-front vector and the ether oxygen is nonessential"],
      "preserve_constraints": ["preserve C6 attachment position, hinge atoms, and aniline vector"],
      "expected_directional_changes": ["preserve_vector_geometry", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["potency_loss", "permeability_loss", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "4-anilino-6-alkoxyquinazoline", "to": "4-anilino-6-aminoquinazoline"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_064",
      "strategy_name": "Contract a Thr790-adjacent ethynyl substituent to methyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "hydrophobe_contraction",
      "required_motif": ["ethynyl substituent directed toward the WT Thr790-adjacent hydrophobic region"],
      "edit_instruction": "Replace ethynyl with methyl at the same attachment atom.",
      "property_liability_or_mechanism": ["overextension or steric crowding near wild-type Thr790"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the WT pose indicates that ethynyl exceeds available pocket volume"],
      "preserve_constraints": ["preserve aromatic attachment position and hinge core"],
      "expected_directional_changes": ["decrease_wild_type_EGFR_IC50", "preserve_inhibitor_mode"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss", "metabolic_instability"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "gatekeeper-directed ethynyl", "to": "methyl at the same attachment atom"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_065",
      "strategy_name": "Branch a linear solvent-front tail",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "solvent_tail_branching",
      "required_motif": ["linear solvent-front side chain attached at a validated EGFR exit vector"],
      "edit_instruction": "Replace one nonessential side-chain CH2 with CH(CH3) while retaining both tail endpoints.",
      "property_liability_or_mechanism": ["excess tail flexibility and poor conformational bias"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the branch remains solvent exposed and does not redirect the tail toward the kinase core"],
      "preserve_constraints": ["preserve core attachment, terminal group, and any required stereochemistry"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["solubility_change", "permeability_change", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "core-CH2-CH2-CH2-NR2", "to": "core-CH2-CH(CH3)-CH2-NR2"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_066",
      "strategy_name": "Extend a quinazoline C6 solvent-facing alkoxy tail by one ethylene unit",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "side_chain_homologation",
      "required_motif": ["quinazoline C6 alkoxy tail with a fixed core oxygen attachment"],
      "edit_instruction": "Insert one -CH2CH2- unit into the C6 alkoxy tail distal to the core oxygen.",
      "property_liability_or_mechanism": ["insufficient C6 solvent-front reach"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["WT EGFR geometry confirms a solvent-facing C6 vector with longitudinal free volume"],
      "preserve_constraints": ["preserve C6 core-O attachment, terminal group, and C6 exit vector"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "preserve_vector_geometry", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["entropy_penalty", "potency_loss", "permeability_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "C6-O-CH2CH2-NR2", "to": "C6-O-CH2CH2-CH2CH2-NR2"}]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_067",
      "strategy_name": "Shorten a quinazoline C6 solvent-facing alkoxy tail by one ethylene unit",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "side_chain_dehomologation",
      "required_motif": ["quinazoline C6 alkoxy tail containing a removable -CH2CH2- unit"],
      "edit_instruction": "Delete one -CH2CH2- unit from the C6 alkoxy tail while retaining both endpoints.",
      "property_liability_or_mechanism": ["excess C6-tail length or avoidable back-folding"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["WT EGFR geometry indicates excess C6-tail reach"],
      "preserve_constraints": ["preserve C6 core-O attachment, terminal group, and C6 exit vector"],
      "expected_directional_changes": ["preserve_inhibitor_mode", "preserve_vector_geometry", "decrease_wild_type_EGFR_IC50"],
      "tradeoff_watchlist": ["potency_loss", "solubility_change", "permeability_change"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "C6-O-CH2CH2-CH2CH2-NR2", "to": "C6-O-CH2CH2-NR2"}]
    }
  ]
}
```