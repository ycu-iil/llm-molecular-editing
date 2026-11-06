## 1. Compact research and operation audit

search_scope: mode=precision; three-pass open discovery, seeded gap audit, and open-ended expansion across wild-type EGFR hinge/core, Thr790-adjacent hydrophobes, active/inactive ATP-site conformations, peripheral/solvent vectors, polar/water networks, preorganization/scaffold hopping, Cys797 covalency special cases, and WT-allosteric gap searches; primary structural, biochemical, covalent-engagement, and medicinal-chemistry sources.
sources: sources_included=16; sources_used_directly=16; full_primary_results_examined=2; review_depth={full-text examined:2, abstract/figure examined:14, metadata screened:0, secondary citation only:0}.
operations: seed_parents_accounted=21/21; regression_anchors_accounted=0/0; prompt_seed_children_audited=103; discovered_operations_audited=15; explicit_seed_alternatives_registered=yes; resolved_no_atomic_child_directives=[]; all_prompt_seed_targeted_searches_completed=yes.
retained: higher_level_ids=[EGFR_WT_INHIB_001, EGFR_WT_INHIB_002, EGFR_WT_INHIB_003, EGFR_WT_INHIB_004, EGFR_WT_INHIB_005, EGFR_WT_INHIB_006, EGFR_WT_INHIB_007]; retained_higher_level=7; concrete_retained=25; concrete_retained_by_evidence_basis={structural_rationale:3, medicinal_chemistry_heuristic:17, covalent_engagement_proxy:4, mechanistic_hypothesis:1}.
disposition: concrete_candidates_examined=118; exact_operational_duplicates_merged=24; excluded_chemically_invalid=0; excluded_mechanistically_indefensible=0; excluded_evidence_unverified=64; excluded_out_of_scope=5; duplicate_final_operation_signatures=[].
higher_level_without_concrete: 0.
final_expansion_new_operations: 0.
candidate_equation: 118 = 25 + 24 + 0 + 0 + 64 + 5.
source_reconciliation: sources_included=16; sources_used_directly=16; evidence-table row count=16; supported_strategy_id union count=32; frozen_strategy_id count=32; JSON_strategy_id count=32; unsupported_frozen_strategy_ids=[]; unknown_supported_strategy_ids=[].
source_exclusion_audit: blocked_sources=7; overlaps_detected=0; blocked_sources_used=0.
untracked_screening: early open-discovery result screening and blocked-result metadata triage were not prospectively tracked; search_limitations: several primary papers lacked fully examined matched-pair assay conditions in the accessible record, so no direct-evidence label was assigned; no qualifying WT-allosteric operation or thermodynamically supported unfavorable-water displacement edit was found.

| operation_id | atomic_operation | disposition | final_ref |
| ------------ | ---------------- | ----------- | --------- |
| EGFR-SEED-01.01 | 4-anilinoquinazoline -> 4,6-disubstituted pyrimidine preserving a Met793-directed acceptor and vector set; whole-core scaffold replacement | retained_strategy_id | EGFR_WT_INHIB_009 |
| EGFR-SEED-01.02 | carbocyclic hinge-edge CH -> aza-heteroaryl N aligned to Met793 while preserving core vectors; hinge-core acceptor installation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-01.03 | Met793-facing aza-heteroaryl N -> carbocyclic CH while preserving core vectors; hinge-core acceptor removal | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-01.04 | pyrimidine -> thieno[2,3-d]pyrimidine preserving hinge acceptor geometry; ring-fused hinge-core replacement | retained_strategy_id | EGFR_WT_INHIB_010 |
| EGFR-SEED-01.05 | hinge-binding pyrimidine N pattern -> positional-isomeric pyrimidine N pattern with fixed substituent vectors; Met793 acceptor repositioning by core replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.01 | 4-anilinoquinoline C3-H -> 4-anilinoquinazoline N3 while retaining N1 and the C4 vector; ring CH-to-N insertion | retained_strategy_id | EGFR_WT_INHIB_008 |
| EGFR-SEED-02.02 | quinazoline hinge ring N -> quinoline CH; ring N-to-CH deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.03 | pyrimidine hinge ring N -> positional-isomeric pyrimidine ring N; ring-N relocation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.04 | hinge heteroaryl C-H -> exocyclic NH2 at the hinge-facing edge; exocyclic donor installation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.05 | hinge heteroaryl exocyclic NH2 -> H; exocyclic donor deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.06 | hinge heteroaryl exocyclic NH2 -> NMe2; exocyclic donor masking | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-03.01 | pyridyl-like hinge binder -> pyrimidinyl hinge binder with an added ring N; ring-heteroatom insertion for state control | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-03.02 | exocyclic amino hinge donor -> acylamino motif; exocyclic-group acylation for state control | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-03.03 | hinge heteroaryl H -> F adjacent to a ring N; local electronic fluorination | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.01 | aniline H at the 3-position -> 3-Cl; hydrophobic substituent installation | retained_strategy_id | EGFR_WT_INHIB_012 |
| EGFR-SEED-04.02 | 3-haloaniline -> unsubstituted aniline; hydrophobic substituent deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.03 | 2-F-5-Cl aniline -> 2-F-3-Cl aniline; positional relocation | retained_strategy_id | EGFR_WT_INHIB_013 |
| EGFR-SEED-04.04 | 3-Cl aniline -> 3-Br aniline; hydrophobic substituent growth | retained_strategy_id | EGFR_WT_INHIB_014 |
| EGFR-SEED-04.05 | 3-Br aniline -> 3-Cl aniline; hydrophobic substituent contraction | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.06 | linear alkyl aniline substituent -> branched isopropyl substituent at the same position; hydrophobe branching | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.07 | aniline H -> aniline F at the same pocket-facing position; halogenation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.08 | fluoroaniline -> aniline H at the same position; dehalogenation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.09 | 3-pyridylamino substituent -> 3-phenylamino substituent at C4 of quinazoline; aryl-group replacement | retained_strategy_id | EGFR_WT_INHIB_011 |
| EGFR-SEED-05.01 | 7-methoxyquinazoline C6-H -> C6-alkoxy; fused-core peripheral H-to-alkoxy substitution | retained_strategy_id | EGFR_WT_INHIB_016 |
| EGFR-SEED-05.02 | quinazoline C6-H -> C6-NH2; fused-core peripheral H-to-amino substitution | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-05.03 | quinazoline C6-alkoxy -> C6-amino; alkoxy-to-amino replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-05.04 | 6-methoxy-7-H quinazoline -> 6,7-dimethoxy quinazoline; matched disubstitution | retained_strategy_id | EGFR_WT_INHIB_017 |
| EGFR-SEED-05.05 | 7-methoxy quinazoline -> 7-H quinazoline; peripheral substituent deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-05.06 | short C6 alkoxy substituent -> C6 secondary-aminoalkoxy side chain; side-chain extension | retained_strategy_id | EGFR_WT_INHIB_019 |
| EGFR-SEED-05.07 | C6 aminoalkoxy side chain -> shorter C6 alkoxy substituent; side-chain contraction | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-05.08 | 6-substituted quinazoline C7-H -> C7-methoxy; position-specific peripheral substitution | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying standalone C7-installation support |
| EGFR-SEED-06.01 | pocket-facing phenyl -> pyridyl with the same attachment atom and vector; phenyl-to-heteroaryl replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.02 | pocket-facing phenyl -> cyclohexenyl with the same attachment atom and vector; phenyl-to-partially-saturated-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.03 | pocket-facing phenyl -> naphthyl with the same attachment atom and vector; phenyl-to-fused-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.04 | pocket-facing phenyl -> bicyclo[2.2.1]heptyl with the same attachment atom and vector; phenyl-to-bicyclic-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.05 | pocket-facing phenyl -> spiro[3.3]heptyl with the same attachment atom and vector; phenyl-to-spiro-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-07.01 | Thr790-adjacent aniline 3-Cl -> 3-Br at the same vector; substituent growth | exact_duplicate_of | EGFR_WT_INHIB_014 |
| EGFR-SEED-07.02 | Thr790-adjacent aniline 3-Br -> 3-Cl at the same vector; substituent contraction | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-07.03 | Thr790-adjacent linear alkyl -> branched isopropyl at the same vector; branching | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-07.04 | Thr790-adjacent aniline H -> Cl at the same vector; halogenation | exact_duplicate_of | EGFR_WT_INHIB_012 |
| EGFR-SEED-07.05 | Thr790-adjacent aniline Cl -> H at the same vector; dehalogenation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-07.06 | 2-F-5-Cl aniline -> 2-F-3-Cl aniline around the gatekeeper vector; vector repositioning | exact_duplicate_of | EGFR_WT_INHIB_013 |
| EGFR-SEED-08.01 | Cys797-directed saturated amide -> acrylamide; electrophile installation | retained_strategy_id | EGFR_WT_INHIB_027 |
| EGFR-SEED-08.02 | Cys797-directed acrylamide -> acetamide; electrophile deactivation | retained_strategy_id | EGFR_WT_INHIB_031 |
| EGFR-SEED-08.03 | Cys797-directed acrylamide -> 3-aminopropanamide cysteine-trap class; electrophile replacement | retained_strategy_id | EGFR_WT_INHIB_030 |
| EGFR-SEED-08.04 | Cys797-directed cyanoacrylamide -> acrylamide; reversible-to-irreversible covalent conversion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-08.05 | Cys797-directed acrylamide -> cyanoacrylamide; irreversible-to-reversible covalent conversion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-09.01 | Cys797-directed acrylamide alpha-H -> alpha-F; alpha-substitution reactivity tuning | retained_strategy_id | EGFR_WT_INHIB_029 |
| EGFR-SEED-09.02 | Cys797-directed acrylamide beta-H -> beta-F; beta-substitution reactivity tuning | retained_strategy_id | EGFR_WT_INHIB_033 |
| EGFR-SEED-09.03 | Cys797-directed acrylamide carbonyl-side electronics -> fluoro-olefin electron-withdrawing pattern; EWG editing | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-09.04 | Cys797-directed acrylamide -> propiolamide; warhead-class replacement | retained_strategy_id | EGFR_WT_INHIB_028 |
| EGFR-SEED-09.05 | Cys797-directed acrylamide -> vinyl-sulfone warhead at the same attachment vector; warhead replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-10.01 | Cys797-warhead piperidine spacer -> pyrrolidine spacer with conserved attachment identities; ring contraction | retained_strategy_id | EGFR_WT_INHIB_024 |
| EGFR-SEED-10.02 | Cys797-warhead pyrrolidine spacer -> piperidine spacer with conserved attachment identities; ring expansion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-10.03 | Cys797-warhead O-linked spacer atom -> NH-linked spacer atom at the same position; linker atom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-10.04 | Cys797-warhead linear spacer -> methyl-branched spacer at the same attachment points; linker branching | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-10.05 | Cys797-warhead piperidine spacer -> azetidine spacer with conserved attachment identities; ring contraction | retained_strategy_id | EGFR_WT_INHIB_025 |
| EGFR-SEED-10.06 | C6-linked Cys797-warhead spacer -> C7-linked spacer preserving the core pharmacophore; attachment-vector relocation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-11.01 | Cys797-directed acrylamide -> acetamide while retaining the noncovalent ATP-site scaffold and vector; warhead removal | exact_duplicate_of | EGFR_WT_INHIB_031 |
| EGFR-SEED-12.01 | phenylglycine allosteric core -> alternative allosteric heterocycle; allosteric scaffold replacement | excluded_out_of_scope | available examined EGFR allosteric evidence is mutant-selective/WT-sparing; no qualifying WT strategy |
| EGFR-SEED-12.02 | allosteric-pocket aryl H -> larger hydrophobic substituent; allosteric substituent growth | excluded_out_of_scope | available examined EGFR allosteric evidence is mutant-selective/WT-sparing; no qualifying WT strategy |
| EGFR-SEED-12.03 | allosteric-pocket bulky substituent -> smaller substituent; allosteric substituent contraction | excluded_out_of_scope | available examined EGFR allosteric evidence is mutant-selective/WT-sparing; no qualifying WT strategy |
| EGFR-SEED-12.04 | allosteric-pocket neutral heteroatom -> matched polar heteroatom motif; allosteric polar-interaction editing | excluded_out_of_scope | available examined EGFR allosteric evidence is mutant-selective/WT-sparing; no qualifying WT strategy |
| EGFR-SEED-12.05 | flexible allosteric side chain -> cyclized side chain; allosteric conformational restriction | excluded_out_of_scope | available examined EGFR allosteric evidence is mutant-selective/WT-sparing; no qualifying WT strategy |
| EGFR-SEED-13.01 | C6 short alkoxy tail -> longer aminoalkoxy tail at the same exit vector; solvent-front extension | exact_duplicate_of | EGFR_WT_INHIB_019 |
| EGFR-SEED-13.02 | C6 aminoalkoxy tail -> shorter aminoalkoxy tail at the same exit vector; solvent-front shortening | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-13.03 | linear solvent-front alkoxy tail -> branched alkoxy tail at the same attachment atom; branching | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-13.04 | solvent-front alkyl tail -> hydroxyalkyl tail at the same vector; polarity editing | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-13.05 | 3-propoxy tail -> 3-morpholin-4-ylpropoxy tail at the same quinazoline attachment; basic-amine installation | retained_strategy_id | EGFR_WT_INHIB_032 |
| EGFR-SEED-13.06 | terminal basic amine -> H at the same solvent-front tail; basic-amine removal | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-13.07 | terminal morpholine -> piperazine at the same solvent-front attachment; basic-amine replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-14.01 | C6 alkoxy side chain -> C6 aminoalkoxy side chain with a secondary NH; hydrogen-bond donor installation | exact_duplicate_of | EGFR_WT_INHIB_019 |
| EGFR-SEED-14.02 | pocket-facing pyridyl ring N -> positional-isomeric pyridyl ring N; hydrogen-bond acceptor repositioning | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-14.03 | 3-pyridylamino ring N -> phenyl CH at the same vector; hydrogen-bond acceptor deletion | exact_duplicate_of | EGFR_WT_INHIB_011 |
| EGFR-SEED-14.04 | secondary aminoalkoxy NH -> tertiary N-methyl aminoalkoxy; hydrogen-bond donor masking | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-14.05 | pocket-facing carbonyl H-bond acceptor -> oxadiazole acceptor bioisostere with fixed attachments; H-bond bioisosteric replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-15.01 | buried nonproductive 3-pyridyl ring N -> phenyl CH at the same attachment and vector; buried heteroatom deletion | exact_duplicate_of | EGFR_WT_INHIB_011 |
| EGFR-SEED-15.02 | buried noninteracting aryl ether O -> methylene at fixed attachments; buried heteroatom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-16.01 | 4-anilinoquinoline C3-H -> 4-anilinoquinazoline N3 while retaining N1; polar-network ring CH-to-N insertion | exact_duplicate_of | EGFR_WT_INHIB_008 |
| EGFR-SEED-16.02 | quinazoline N3 -> adjacent ring-N positional isomer; water-network polar-atom repositioning | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-16.03 | quinazoline N3 -> quinoline-3-carbonitrile nitrile acceptor; water-network acceptor replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-16.04 | quinazoline N3 -> ring CH; water-network polar-atom deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-17.01 | pocket-facing H -> small hydrophobe at a crystallographic water site; hydrophobe installation for water displacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-17.02 | small pocket hydrophobe -> larger hydrophobe at the same water-occupied site; hydrophobe growth for water displacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-18.01 | three-carbon aminoalkoxy linker -> two-carbon aminoalkoxy linker with fixed attachments; linker shortening | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-18.02 | two-carbon aminoalkoxy linker -> three-carbon aminoalkoxy linker with fixed attachments; linker lengthening | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-18.03 | ether linker O -> secondary amine NH with fixed attachments; linker atom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-18.04 | single-bond linker -> alkene linker preserving attachment identities; bond-order editing | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-18.05 | 6,7-dialkoxy quinazoline -> fused 1,4-dioxino quinazoline retaining both peripheral attachment positions; annulation | retained_strategy_id | EGFR_WT_INHIB_023 |
| EGFR-SEED-18.06 | flexible Cys797-directed aminoalkyl spacer -> cyclic pyrrolidine spacer with fixed core and warhead attachments; conformational restriction | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-19.01 | R-pyrrolidine Cys797-warhead spacer -> S-pyrrolidine enantiomer; stereochemical inversion | retained_strategy_id | EGFR_WT_INHIB_026 |
| EGFR-SEED-19.02 | achiral side-chain carbon -> single configured stereocenter in the EGFR-facing side chain; stereocenter installation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT exact/bounded operation support |
| EGFR-SEED-19.03 | freely rotating biaryl axis -> configurationally stable atropisomer with the same vectors; atropisomer control | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-19.04 | 6,7-dialkoxy quinazoline -> fused 1,4-dioxino quinazoline; rigidification | exact_duplicate_of | EGFR_WT_INHIB_023 |
| EGFR-SEED-20.01 | 2-F-5-Cl aniline -> 2-F-3-Cl aniline; relocation of an existing pocket-facing substituent | exact_duplicate_of | EGFR_WT_INHIB_013 |
| EGFR-SEED-20.02 | quinazoline C6-alkoxy -> C7-alkoxy with the hinge motif fixed; exit-vector relocation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-20.03 | 7-substituted quinazoline C6-H -> C6-alkoxy; installation at nonequivalent C6 | exact_duplicate_of | EGFR_WT_INHIB_016 |
| EGFR-SEED-20.04 | 6-substituted quinazoline C7-H -> C7-methoxy; installation at nonequivalent C7 | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying standalone C7-installation support |
| EGFR-SEED-20.05 | quinazoline C5-H -> C5-methoxy with hinge motif fixed; installation at nonequivalent C5 | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-20.06 | quinazoline C8-H -> C8-methoxy with hinge motif fixed; installation at nonequivalent C8 | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-21.01 | 4-anilinoquinazoline core -> 4,6-disubstituted pyrimidine core preserving hinge acceptor and two exit vectors; whole-core scaffold hop | exact_duplicate_of | EGFR_WT_INHIB_009 |
| EGFR-SEED-21.02 | pyrimidine core -> thieno[2,3-d]pyrimidine core preserving hinge acceptors and substituent vectors; whole-core scaffold hop | exact_duplicate_of | EGFR_WT_INHIB_010 |
| EGFR-SEED-21.03 | 4-anilinoquinazoline-like hinge core -> tetrahydropyridothieno[2,3-d]pyrimidine core preserving pharmacophore vectors; whole-core scaffold hop | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying exact vector-preservation support |
| EGFR-DISC-001 | quinazoline C6-NH2 -> C6-NHCONHAr; arylurea extension | retained_strategy_id | EGFR_WT_INHIB_020 |
| EGFR-DISC-002 | quinazoline C6-H -> C6-aryl; peripheral aryl installation | retained_strategy_id | EGFR_WT_INHIB_021 |
| EGFR-DISC-003 | quinazoline C6-H -> C6 heteroaryl class; peripheral heteroaryl installation | retained_strategy_id | EGFR_WT_INHIB_022 |
| EGFR-DISC-004 | 6,7-dialkoxy quinazoline -> fused 1,4-dioxino quinazoline; core annulation | exact_duplicate_of | EGFR_WT_INHIB_023 |
| EGFR-DISC-005 | pyrimidine -> thieno[2,3-d]pyrimidine; ring fusion | exact_duplicate_of | EGFR_WT_INHIB_010 |
| EGFR-DISC-006 | Cys797-warhead piperidine spacer -> pyrrolidine spacer; ring contraction | exact_duplicate_of | EGFR_WT_INHIB_024 |
| EGFR-DISC-007 | Cys797-warhead pyrrolidine spacer -> piperidine spacer; ring expansion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-DISC-008 | Cys797-warhead piperidine spacer -> azetidine spacer; stronger ring contraction | exact_duplicate_of | EGFR_WT_INHIB_025 |
| EGFR-DISC-009 | 3-pyridylamino quinazoline -> 3-phenylamino quinazoline; buried ring-N removal | exact_duplicate_of | EGFR_WT_INHIB_011 |
| EGFR-DISC-010 | C6 short alkoxy quinazoline -> C6 secondary-aminoalkoxy quinazoline; solvent-side extension | exact_duplicate_of | EGFR_WT_INHIB_019 |
| EGFR-DISC-011 | Cys797-directed acrylamide -> propiolamide; electrophile-class replacement | exact_duplicate_of | EGFR_WT_INHIB_028 |
| EGFR-DISC-012 | R-pyrrolidine Cys797-warhead analogue -> S-pyrrolidine analogue; enantiomer inversion | exact_duplicate_of | EGFR_WT_INHIB_026 |
| EGFR-DISC-013 | Cys797-directed acrylamide -> noncovalent acetamide; warhead removal | exact_duplicate_of | EGFR_WT_INHIB_031 |
| EGFR-DISC-014 | aniline para-H -> 4-(3-fluorobenzyl)oxy substituent at the lapatinib vector; inactive-pocket growth | retained_strategy_id | EGFR_WT_INHIB_015 |
| EGFR-DISC-015 | 3-propoxy quinazoline tail -> 3-morpholin-4-ylpropoxy tail at the same C6 exit vector; solvent-front basic heterocycle installation | exact_duplicate_of | EGFR_WT_INHIB_032 |

## 2. Compact evidence

| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | ---------------------- | ------------ | ---------------------- | ---------- |
| S01 | Stamos J, Sliwkowski MX, Eigenbrot C. "Structure of the epidermal growth factor receptor kinase domain alone and in complex with a 4-anilinoquinazoline inhibitor." J Biol Chem. 2002. DOI: 10.1074/jbc.M207135200. citeturn16search7turn26search15 | primary structural article; experimental wild-type EGFR-erlotinib ATP-site structure; supports the Met793-facing quinazoline hinge anchor and bounded quinoline→quinazoline polar-network edit [S01] | abstract/figure examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_008 | Experimental WT structure, not a matched molecular-transformation potency result; historical residue numbering differs from modern EGFR numbering. |
| S02 | Wood ER et al. "A unique structure for epidermal growth factor receptor bound to GW572016 (lapatinib): relationships among protein conformation, inhibitor off-rate, and receptor activity in tumor cells." Cancer Res. 2004;64:6652-6659. DOI: 10.1158/0008-5472.CAN-04-1168. citeturn26search0turn26search3 | primary structural article; experimental wild-type EGFR-lapatinib inactive-conformation complex; supports alpha-C-out back-pocket growth and the para benzyloxy vector [S02] | abstract/figure examined | EGFR_WT_INHIB_002, EGFR_WT_INHIB_003, EGFR_WT_INHIB_015 | Structure and binding-mode rationale, not a matched biochemical edit; slow-off-rate/cellular observations are not treated as WT biochemical potency evidence. |
| S03 | Park JH et al. "Erlotinib binds both inactive and active conformations of the EGFR tyrosine kinase domain." Biochem J. DOI: 10.1042/BJ20121513. citeturn16search0turn16search3 | primary structural/binding article; wild-type EGFR active/inactive conformational binding; supports conformation compatibility and high-level polar-network retention [S03] | abstract/figure examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_003, EGFR_WT_INHIB_006 | Direct binding is an affinity/conformation proxy, not an exact molecular-edit biochemical endpoint. |
| S04 | Yun C-H et al. "Structures of lung cancer-derived EGFR mutants and inhibitor complexes: mechanism of activation and insights into differential inhibitor sensitivity." Cancer Cell. 2007;11:217-227. DOI: 10.1016/j.ccr.2006.12.017. citeturn26search1turn26search10 | primary structural article; includes an experimental wild-type EGFR-gefitinib ATP-site complex; supports WT gatekeeper/solvent exit-vector geometry [S04] | abstract/figure examined | EGFR_WT_INHIB_002, EGFR_WT_INHIB_004, EGFR_WT_INHIB_032 | Only the wild-type structural result is used; mutant potency/selectivity results are not used to support WT improvement. |
| S05 | Solca F et al. "Target binding properties and cellular activity of afatinib (BIBW 2992), an irreversible ErbB family blocker." J Pharmacol Exp Ther. 2012. DOI: 10.1124/jpet.112.197756. citeturn4view2turn3search3 | primary structural/covalent-engagement article; wild-type EGFR-afatinib Cys797 adduct plus nonreactive saturated-amide comparator; supports WT Cys797 trajectory and acrylamide-family special cases [S05] | abstract/figure examined | EGFR_WT_INHIB_007, EGFR_WT_INHIB_027, EGFR_WT_INHIB_029, EGFR_WT_INHIB_030, EGFR_WT_INHIB_033 | Covalent structure/engagement supports mechanism; it does not provide the exact fully verified parent→child WT biochemical comparison required for the direct-evidence label. |
| S06 | Morese PA et al. "Factors affecting irreversible inhibition of EGFR and influence of chirality on covalent binding." Commun Chem. 2025;8:111. DOI: 10.1038/s42004-025-01501-6. citeturn20view0turn21view0turn21view1 | primary medicinal-chemistry article; WT EGFR TR-FRET SAR, intact-protein MS, WT structures and covalent kinetics; supports aniline regiochemistry, C7-methoxy retention, spacer contraction, stereochemistry, propiolamide reactivity and warhead deletion [S06] | full-text examined | EGFR_WT_INHIB_002, EGFR_WT_INHIB_007, EGFR_WT_INHIB_013, EGFR_WT_INHIB_017, EGFR_WT_INHIB_024, EGFR_WT_INHIB_025, EGFR_WT_INHIB_026, EGFR_WT_INHIB_028, EGFR_WT_INHIB_031 | Exact WT trends were examined, but complete ATP/preincubation/construct comparability and all parent→child values were not frozen for every edit; therefore no strategy is upgraded to direct_wild_type_EGFR_inhibition. |
| S07 | Lü S et al. "Synthesis, characterization, screening and docking analysis of 4-anilinoquinazoline derivatives as tyrosine kinase inhibitors." Eur J Med Chem. 2013;61:84-94. DOI: 10.1016/j.ejmech.2012.07.036. citeturn24view0 | primary medicinal-chemistry article; biochemical EGFR IC50 plus docking; supports phenyl-versus-pyridyl anilino choice, C6 alkoxy/aminoalkoxy growth, and quinazoline N3 water-network rationale [S07] | abstract/figure examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_004, EGFR_WT_INHIB_008, EGFR_WT_INHIB_011, EGFR_WT_INHIB_016, EGFR_WT_INHIB_019 | Examined abstract does not explicitly identify the assay construct as WT; docking is not an experimental binding pose, so support is heuristic/structural-context only. |
| S08 | Li M et al. "Discovery of Potent EGFR Inhibitors With 6-Arylureido-4-anilinoquinazoline Derivatives." Front Pharmacol. 2021;12:647591. DOI: 10.3389/fphar.2021.647591. citeturn20view3turn21view2turn21view3 | primary medicinal-chemistry article; EGFR enzyme ADP-Glo SAR; supports C6 arylurea extension and pocket-facing halogen substitution/growth families [S08] | full-text examined | EGFR_WT_INHIB_004, EGFR_WT_INHIB_012, EGFR_WT_INHIB_014, EGFR_WT_INHIB_020 | Binding mode is docking/MD rather than experimental WT structure; no exact 3-Cl→3-Br matched pair is claimed. |
| S09 | Wu C-H et al. "Design and Synthesis of Tetrahydropyridothieno[2,3-d]pyrimidine Scaffold Based EGFR Kinase Inhibitors: The Role of Side Chain Chirality and Michael Acceptor Group for Maximal Potency." J Med Chem. 2010;53:7316-7326. DOI: 10.1021/jm100607r. citeturn26search2turn26search5 | primary medicinal-chemistry article; EGFR enzyme SAR around chiral side chains and Michael acceptors; supports preorganization/covalent-design family rationale [S09] | abstract/figure examined | EGFR_WT_INHIB_005, EGFR_WT_INHIB_007, EGFR_WT_INHIB_027 | Exact wild-type assay conditions and exact vector-preserving transformations were not verified from full text; used only at family/heuristic level. |
| S10 | Qin X et al. "Discovery of new [1,4]dioxino[2,3-f]quinazoline-based inhibitors of EGFR including T790M/L858R." Bioorg Med Chem. 2016. DOI: 10.1016/j.bmc.2016.01.003. citeturn6search14turn6search7 | primary medicinal-chemistry article; reports low-nanomolar EGFRwt activity in a dioxinoquinazoline series; supports 6,7-edge annulation/preorganization as a bounded family [S10] | abstract/figure examined | EGFR_WT_INHIB_005, EGFR_WT_INHIB_023 | No exact 6,7-dialkoxy→dioxino matched pair with fully comparable WT biochemical conditions was verified. |
| S11 | Zhang Q et al. "Discovery of EGFR Selective 4,6-Disubstituted Pyrimidines from a Combinatorial Kinase-Directed Heterocycle Library." J Am Chem Soc. 2006. DOI: 10.1021/ja0567485. citeturn5search0turn5search4 | primary medicinal-chemistry article; enzymatically potent EGFR 4,6-disubstituted pyrimidines; supports pyrimidine scaffold-hop/preorganization family [S11] | abstract/figure examined | EGFR_WT_INHIB_005, EGFR_WT_INHIB_009 | No exact vector-matched quinazoline→pyrimidine parent/child pair was verified; family-level medicinal-chemistry support only. |
| S12 | Carmi C et al. "Irreversible Inhibition of Epidermal Growth Factor Receptor Activity by 3-Aminopropanamides." J Med Chem. 2012. DOI: 10.1021/jm201507x. citeturn14search0turn14search4 | primary medicinal-chemistry article; 3-aminopropanamide irreversible-EGFR inhibitor family; supports the alternate cysteine-trap class [S12] | abstract/figure examined | EGFR_WT_INHIB_007, EGFR_WT_INHIB_030 | Available support is cellular/autophosphorylation-oriented rather than a verified WT biochemical matched edit; WT Cys797 compatibility is inferred only jointly with WT covalent geometry from [S05]. |
| S13 | "A Chemical Tuned Strategy to Develop Novel Irreversible EGFR Inhibitors with Improved Safety and Pharmacokinetic Profiles." J Med Chem. 2014. DOI: 10.1021/jm5014659. citeturn5search2 | primary medicinal-chemistry article; fluorinated-olefin tuning of Michael-acceptor reactivity in irreversible EGFR inhibitors; supports alpha/beta fluoro-warhead tuning as a bounded class [S13] | abstract/figure examined | EGFR_WT_INHIB_007, EGFR_WT_INHIB_029, EGFR_WT_INHIB_033 | WT-specific exact alpha- and beta-fluoro parent/child biochemical comparisons were not independently verified; used with WT Cys797 geometry from [S05]. |
| S14 | "A Water-Based Mechanism of Specificity and Resistance for Lapatinib with ErbB Family Kinases." Biochemistry. 2012. DOI: 10.1021/bi2016553. citeturn25search14 | primary structural/mechanistic article; identifies a defined lapatinib/ErbB binding-site water network; supports retaining or reorganizing productive water-mediated polarity [S14] | abstract/figure examined | EGFR_WT_INHIB_006 | Does not establish an energetically unfavorable WT pocket water or support hydrophobe-driven water displacement; those seeded operations remain excluded_evidence_unverified. |
| S15 | Hamed MM et al. 2013. PubMed PMID: 23847159. DOI: no DOI found. citeturn28search4 | primary medicinal-chemistry article; low-nanomolar wild-type EGFR activity reported for C6 aryl/heterocycle quinazoline derivatives; supports bounded C6 aromatic-installation families [S15] | abstract/figure examined | EGFR_WT_INHIB_004, EGFR_WT_INHIB_021, EGFR_WT_INHIB_022 | No exact C6-H→aryl/heteroaryl matched pair was verified; DOI was not identified in the examined material. |
| S16 | Bugge S et al. "Structure-activity study leading to identification of a highly active thienopyrimidine based EGFR inhibitor." 2014. DOI: no DOI found. citeturn27search12turn28search0 | primary medicinal-chemistry article; thieno[2,3-d]pyrimidine EGFR inhibitor series with sub-nanomolar examples; supports the ring-fused thienopyrimidine bounded family [S16] | abstract/figure examined | EGFR_WT_INHIB_005, EGFR_WT_INHIB_010 | WT construct and exact pyrimidine→thienopyrimidine matched fusion were not verified from full text; DOI was not identified in the examined material. |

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
      "strategy_name": "Engineer a binding-competent Met793 hinge pharmacophore",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "hinge_pharmacophore_edit",
      "required_motif": [
        "ATP-site heteroaryl core with a hinge-facing edge"
      ],
      "edit_instruction": "Edit hinge-facing heteroatoms so at least one neutral acceptor is geometrically aligned to the Met793 backbone NH in the supported wild-type pose.",
      "property_liability_or_mechanism": [
        "Met793 hinge recognition",
        "binding-competent heteroatom geometry"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "A wild-type EGFR pose or close structural analogue defines the hinge-facing edge."
      ],
      "preserve_constraints": [
        "Preserve pocket-facing attachment atoms and core orientation."
      ],
      "expected_directional_changes": [
        "satisfy_Met793_hinge_geometry",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "tautomer_or_protonation_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "4-anilinoquinazoline",
          "to": "vector-matched 4,6-disubstituted pyrimidine retaining a Met793-facing acceptor"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_002",
      "strategy_name": "Optimize ATP-site pocket vectors around wild-type Thr790",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "pocket_vector_optimization",
      "required_motif": [
        "ATP-site core with a defined pocket-facing aryl vector"
      ],
      "edit_instruction": "Edit substituent size and regiochemistry only along a structurally supported wild-type Thr790-adjacent hydrophobic vector.",
      "property_liability_or_mechanism": [
        "gatekeeper-adjacent occupancy",
        "hydrophobic complementarity"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "The substituent vector is observed or transferable in a wild-type EGFR ATP-site structure."
      ],
      "preserve_constraints": [
        "Preserve the Met793 hinge anchor and the attachment atom that defines the vector."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "steric_clash",
        "ERBB_family_selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "pocket-facing aniline H",
          "to": "pocket-facing aniline halogen"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_003",
      "strategy_name": "Exploit a supported inactive wild-type EGFR back pocket",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "inactive_pocket_extension",
      "required_motif": [
        "ATP-site inhibitor compatible with alpha-C-out wild-type EGFR"
      ],
      "edit_instruction": "Grow the established back-pocket vector into the cavity exposed by alpha-C-helix displacement without moving the hinge anchor.",
      "property_liability_or_mechanism": [
        "inactive-conformation stabilization",
        "back-pocket occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A wild-type inactive-conformation structure supports the same core orientation and exit vector."
      ],
      "preserve_constraints": [
        "Preserve hinge contacts and avoid forcing an active-conformation-only geometry."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "slow_off_rate_changes",
        "kinome_selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "short hydrophobic aniline substituent",
          "to": "lapatinib-like extended benzyloxy substituent"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_004",
      "strategy_name": "Optimize supported fused-core and solvent-facing exit vectors",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "exit_vector_substituent_edit",
      "required_motif": [
        "EGFR hinge core with a validated peripheral exit vector"
      ],
      "edit_instruction": "Modify only the experimentally supported peripheral substituent while retaining its core attachment atom and direction.",
      "property_liability_or_mechanism": [
        "solvent-front occupancy",
        "peripheral polar interaction"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "Biochemical SAR or a wild-type structure shows tolerance at that exact core position."
      ],
      "preserve_constraints": [
        "Preserve hinge geometry and the identity of the core attachment position."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "short C6 alkoxy group",
          "to": "C6 aminoalkoxy side chain"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_005",
      "strategy_name": "Preorganize the ATP-site pharmacophore without losing vectors",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "conformational_preorganization",
      "required_motif": [
        "EGFR inhibitor with a flexible or minimally fused ATP-site topology"
      ],
      "edit_instruction": "Introduce ring fusion or cyclization only when the resulting geometry preserves the hinge atom and both key substituent vectors.",
      "property_liability_or_mechanism": [
        "ligand preorganization",
        "reduced conformational penalty"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "A related fused scaffold retains biochemical EGFR inhibition."
      ],
      "preserve_constraints": [
        "Preserve attachment identities, hinge acceptor placement, and intended pocket vectors."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "synthetic_complexity_increase",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "flexible 6,7-disubstituted quinazoline",
          "to": "fused dioxinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_006",
      "strategy_name": "Preserve productive direct and water-mediated polar networks",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "polar_network_edit",
      "required_motif": [
        "ATP-site ligand with a structurally assigned hinge or water-network polar atom"
      ],
      "edit_instruction": "Retain or install a polar atom only when its geometry closes a supported direct or water-mediated wild-type EGFR interaction network.",
      "property_liability_or_mechanism": [
        "water-mediated recognition",
        "avoid buried unsatisfied polarity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "A wild-type EGFR structure or WT-relevant biochemical SAR identifies the participating polar site."
      ],
      "preserve_constraints": [
        "Do not add buried polarity lacking a protein or conserved-water partner."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "satisfy_Met793_hinge_geometry"
      ],
      "tradeoff_watchlist": [
        "desolvation_penalty",
        "tautomer_or_protonation_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "hinge-edge carbon CH",
          "to": "hinge-edge ring N participating in the supported network"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_007",
      "strategy_name": "Co-optimize noncovalent fit and Cys797 covalent geometry",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "Cys797_covalent_design",
      "required_motif": [
        "ATP-site scaffold with a Cys797-facing attachment vector"
      ],
      "edit_instruction": "Tune warhead class, spacer geometry, and stereochemistry to favor a productive Cys797 trajectory without maximizing intrinsic electrophile reactivity.",
      "property_liability_or_mechanism": [
        "Cys797 covalent engagement",
        "encounter-complex geometry"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "Wild-type EGFR Cys797 engagement is experimentally demonstrated for the scaffold or a close analogue."
      ],
      "preserve_constraints": [
        "Preserve the ATP-site hinge anchor and the warhead attachment vector."
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "off_target_covalency",
        "time_dependent_assay_bias"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "nonreactive Cys797-facing amide",
          "to": "geometry-matched acrylamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_008",
      "strategy_name": "Insert quinazoline N3 to reinforce the ATP-site polar network",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "ring_CH_to_N_insertion",
      "required_motif": [
        "4-anilinoquinoline-like core retaining the N1 Met793 acceptor and C3-H"
      ],
      "edit_instruction": "Replace C3-H with N to give quinazoline N3 while retaining N1 and the C4 anilino exit vector.",
      "property_liability_or_mechanism": [
        "water-mediated ATP-site polar-network completion",
        "preserve the N1-Met793 hinge anchor"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "The supported wild-type pose retains N1-Met793 geometry and permits N3-associated polar or water-mediated contacts."
      ],
      "preserve_constraints": [
        "Preserve N1, ring fusion, C4 attachment identity, and pocket-facing vectors."
      ],
      "expected_directional_changes": [
        "preserve_Met793_hinge_geometry",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "desolvation_penalty",
        "tautomer_or_basicity_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "4-anilinoquinoline",
          "to": "4-anilinoquinazoline"
        }
      ],
      "enumeration_variants": [
        "unsubstituted fused edge",
        "6-substituted fused edge",
        "6,7-disubstituted fused edge"
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_009",
      "strategy_name": "Hop an anilinoquinazoline core to a disubstituted pyrimidine",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "whole_core_scaffold_hop",
      "required_motif": [
        "4-anilinoquinazoline pharmacophore with two defined exit vectors"
      ],
      "edit_instruction": "Replace the fused quinazoline with a 4,6-disubstituted pyrimidine arranged to reproduce the hinge acceptor and both substituent vectors.",
      "property_liability_or_mechanism": [
        "hinge-scaffold replacement",
        "vector-preserving topology change"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "The pyrimidine substitution pattern can reproduce the wild-type EGFR hinge and pocket vectors."
      ],
      "preserve_constraints": [
        "Preserve attachment identities and relative vectors of the two substituents."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "novelty_loss"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "4-anilinoquinazoline",
          "to": "4,6-disubstituted pyrimidine"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_010",
      "strategy_name": "Fuse a thiophene onto a pyrimidine EGFR core",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_fusion",
      "required_motif": [
        "disubstituted pyrimidine hinge core with two fixed substituent vectors"
      ],
      "edit_instruction": "Fuse a thiophene ring to form thieno[2,3-d]pyrimidine while retaining the hinge-facing pyrimidine nitrogens and substituent attachment identities.",
      "property_liability_or_mechanism": [
        "core preorganization",
        "hydrophobic surface expansion"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "The resulting thienopyrimidine preserves the intended EGFR hinge geometry."
      ],
      "preserve_constraints": [
        "Preserve both substituent vectors across ring fusion."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "4,6-disubstituted pyrimidine",
          "to": "4-amino-6-substituted thieno[2,3-d]pyrimidine"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_011",
      "strategy_name": "Remove a nonproductive pyridyl nitrogen from the anilino vector",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_N_to_CH_replacement",
      "required_motif": [
        "4-(pyridylamino)quinazoline with the pyridyl N on the hydrophobic aryl vector"
      ],
      "edit_instruction": "Replace the pyridyl ring N with CH to give the corresponding phenylamino substituent without moving the attachment atom.",
      "property_liability_or_mechanism": [
        "remove misplaced polarity",
        "restore hydrophobic aryl recognition"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "The pyridyl N is not required for a supported polar contact and the phenyl vector fits the ATP-site pocket."
      ],
      "preserve_constraints": [
        "Preserve aryl attachment position and quinazoline hinge geometry."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "metabolic_instability"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "4-(3-pyridylamino)quinazoline",
          "to": "4-(3-phenylamino)quinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_012",
      "strategy_name": "Install a 3-chloro substituent on the pocket-facing aniline",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "H_to_halogen_substitution",
      "required_motif": [
        "4-anilino EGFR inhibitor with an unsubstituted aniline 3-position"
      ],
      "edit_instruction": "Replace the aniline 3-H with Cl at the existing Thr790-adjacent hydrophobic vector.",
      "property_liability_or_mechanism": [
        "gatekeeper-adjacent hydrophobic occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "The 3-position projects into the wild-type hydrophobic pocket rather than solvent."
      ],
      "preserve_constraints": [
        "Preserve aniline attachment and hinge-core orientation."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "kinome_selectivity_loss"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "3-H aniline",
          "to": "3-Cl aniline"
        }
      ],
      "enumeration_variants": [
        "3-F",
        "3-Cl"
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_013",
      "strategy_name": "Relocate an aniline chlorine from the 5-position to the 3-position",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_positional_relocation",
      "required_motif": [
        "2-fluoro-5-chloro aniline attached through the same anilino nitrogen"
      ],
      "edit_instruction": "Move Cl from aniline C5 to C3 while leaving the 2-F substituent and anilino attachment unchanged.",
      "property_liability_or_mechanism": [
        "gatekeeper-vector regiochemistry",
        "hydrophobic complementarity"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "The 3-position points toward the preferred WT EGFR pocket vector in the supported series."
      ],
      "preserve_constraints": [
        "Preserve the 2-F substituent and aryl attachment atom."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "series_specific_SAR",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-F-5-Cl aniline",
          "to": "2-F-3-Cl aniline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_014",
      "strategy_name": "Grow an aniline 3-chloro substituent to 3-bromo",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "halogen_size_growth",
      "required_motif": [
        "4-anilino EGFR inhibitor with a pocket-facing 3-Cl"
      ],
      "edit_instruction": "Replace the 3-Cl with 3-Br without changing the aniline attachment or other substituent positions.",
      "property_liability_or_mechanism": [
        "hydrophobic-pocket occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "Additional steric volume is tolerated at the 3-aniline vector."
      ],
      "preserve_constraints": [
        "Preserve the aryl regiochemistry and hinge-binding core."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "steric_clash",
        "lipophilicity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "3-Cl aniline",
          "to": "3-Br aniline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_015",
      "strategy_name": "Install a lapatinib-like para benzyloxy back-pocket extension",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "H_to_benzyloxy_installation",
      "required_motif": [
        "aniline-like hydrophobic ring with a free para position on the inactive-pocket vector"
      ],
      "edit_instruction": "Replace the para-H with a 3-fluorobenzyloxy substituent oriented along the wild-type inactive-conformation back pocket.",
      "property_liability_or_mechanism": [
        "alpha-C-out back-pocket occupancy",
        "inactive-conformation stabilization"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "The core can bind the lapatinib-like inactive wild-type conformation."
      ],
      "preserve_constraints": [
        "Preserve the hinge anchor and aniline attachment geometry."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "molecular_weight_increase",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "para-H aniline",
          "to": "para-(3-fluorobenzyloxy) aniline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_016",
      "strategy_name": "Install a C6 alkoxy substituent on a 7-substituted quinazoline",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "peripheral_H_to_alkoxy",
      "required_motif": [
        "4-anilinoquinazoline with C6-H and a fixed C7 substituent"
      ],
      "edit_instruction": "Replace C6-H with a short alkoxy group while keeping C7 and the aniline vector unchanged.",
      "property_liability_or_mechanism": [
        "validated fused-core exit vector",
        "peripheral pocket occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "C6 projects toward the experimentally tolerated peripheral EGFR region."
      ],
      "preserve_constraints": [
        "Preserve C7 identity, hinge nitrogens, and C4 anilino attachment."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "metabolic_instability",
        "solubility_change"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "7-methoxy-6-H-4-anilinoquinazoline",
          "to": "6,7-dimethoxy-4-anilinoquinazoline"
        }
      ],
      "enumeration_variants": [
        "C6-methoxy",
        "C6-ethoxy"
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_017",
      "strategy_name": "Add a matched C7 methoxy to a C6-substituted quinazoline",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "matched_disubstitution",
      "required_motif": [
        "4-anilinoquinazoline bearing a validated C6 substituent and C7-H"
      ],
      "edit_instruction": "Replace C7-H with OMe while retaining the existing C6 substituent as the matched peripheral pair.",
      "property_liability_or_mechanism": [
        "fused-core peripheral complementarity"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "The C6-substituted scaffold has a supported C7-methoxy analogue or deletion SAR."
      ],
      "preserve_constraints": [
        "Preserve C6 substituent identity and both hinge nitrogens."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "metabolic_instability",
        "series_specific_SAR"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C6-substituted-7-H quinazoline",
          "to": "C6-substituted-7-methoxy quinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_019",
      "strategy_name": "Extend a C6 alkoxy substituent to a secondary-aminoalkoxy tail",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "side_chain_extension",
      "required_motif": [
        "4-anilinoquinazoline with a short C6 alkoxy substituent"
      ],
      "edit_instruction": "Extend the existing C6 O-linked chain to a secondary-aminoalkoxy tail while preserving the C6 oxygen attachment.",
      "property_liability_or_mechanism": [
        "additional polar contact",
        "solvent-side exit-vector use"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "The C6 vector is solvent-accessible and can reach the Asp776/Cys773-region contacts reported in the series."
      ],
      "preserve_constraints": [
        "Preserve the C6-O attachment atom and quinazoline hinge geometry."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "basicity_increase",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "C6-ethoxy quinazoline",
          "to": "C6-OCH2CH2NHCH2CH2NH2 quinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_020",
      "strategy_name": "Convert a C6 amino group into an arylurea extension",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "arylurea_extension",
      "required_motif": [
        "4-anilinoquinazoline with C6-NH2"
      ],
      "edit_instruction": "Convert C6-NH2 to C6-NHCONHAr while leaving the C4 aniline unchanged.",
      "property_liability_or_mechanism": [
        "front-pocket extension",
        "added donor-acceptor interactions"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "The C6 vector can extend into the region sampled by 6-arylureido EGFR inhibitors."
      ],
      "preserve_constraints": [
        "Preserve the C6-N attachment and 4-anilinoquinazoline hinge pharmacophore."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "molecular_weight_increase",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "6-amino-4-anilinoquinazoline",
          "to": "6-(3-arylureido)-4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_021",
      "strategy_name": "Install an aryl substituent at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "peripheral_C_to_C_aryl_installation",
      "required_motif": [
        "4-anilinoquinazoline with C6-H"
      ],
      "edit_instruction": "Replace C6-H with an aryl group through a direct C-C attachment while keeping C4 and hinge atoms fixed.",
      "property_liability_or_mechanism": [
        "peripheral hydrophobic-pocket occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "C6 is the validated exit position and added aryl volume does not clash with the WT pose."
      ],
      "preserve_constraints": [
        "Preserve C4 anilino attachment and quinazoline N1/N3 geometry."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "6-H-4-anilinoquinazoline",
          "to": "6-phenyl-4-anilinoquinazoline"
        }
      ],
      "enumeration_variants": [
        "phenyl",
        "substituted phenyl"
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_022",
      "strategy_name": "Install a heteroaryl substituent at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "peripheral_C_to_C_heteroaryl_installation",
      "required_motif": [
        "4-anilinoquinazoline with C6-H"
      ],
      "edit_instruction": "Replace C6-H with a five- or six-membered heteroaryl group through the same C-C exit vector.",
      "property_liability_or_mechanism": [
        "peripheral pocket occupancy",
        "polarity redistribution"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "C6 tolerates aromatic extension and the heteroatom is not buried unsatisfied."
      ],
      "preserve_constraints": [
        "Preserve C4 anilino attachment and quinazoline hinge geometry."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "desolvation_penalty",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "6-H-4-anilinoquinazoline",
          "to": "6-thienyl-4-anilinoquinazoline"
        }
      ],
      "enumeration_variants": [
        "thienyl",
        "pyridyl"
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_023",
      "strategy_name": "Annulate the quinazoline 6,7-edge into a dioxino ring",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "peripheral_ring_annulation",
      "required_motif": [
        "4-anilinoquinazoline with adjacent C6 and C7 O-linked substituents"
      ],
      "edit_instruction": "Join the C6 and C7 oxygen substituents with an ethylene bridge to form a fused 1,4-dioxino ring.",
      "property_liability_or_mechanism": [
        "conformational restriction",
        "peripheral-vector preorganization"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "The two oxygen attachment positions match the dioxinoquinazoline topology."
      ],
      "preserve_constraints": [
        "Preserve both C6/C7 oxygen attachments, C4 vector, and hinge nitrogens."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "synthetic_complexity_increase",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "6,7-dialkoxy-4-anilinoquinazoline",
          "to": "dihydro-[1,4]dioxino-fused 4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_024",
      "strategy_name": "Contract a Cys797-warhead piperidine spacer to pyrrolidine",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "cyclic_spacer_ring_contraction",
      "required_motif": [
        "Cys797-directed acrylamide attached through a piperidine spacer"
      ],
      "edit_instruction": "Replace the piperidine with pyrrolidine while preserving the core-side and warhead-side attachment atoms.",
      "property_liability_or_mechanism": [
        "Cys797 reach and trajectory",
        "covalent encounter geometry"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "The warhead remains aligned toward Cys797 after ring contraction."
      ],
      "preserve_constraints": [
        "Preserve both linker attachment identities and acrylamide orientation."
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "stereochemistry_sensitivity",
        "off_target_covalency"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "piperidine-linked acrylamide",
          "to": "pyrrolidine-linked acrylamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_025",
      "strategy_name": "Contract a Cys797-warhead piperidine spacer to azetidine",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "cyclic_spacer_ring_contraction",
      "required_motif": [
        "Cys797-directed acrylamide attached through a piperidine spacer"
      ],
      "edit_instruction": "Replace the piperidine with azetidine while retaining the same two attachment identities.",
      "property_liability_or_mechanism": [
        "Cys797 warhead geometry",
        "linker compactness"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A shorter cyclic spacer still places the electrophile on the Cys797 trajectory."
      ],
      "preserve_constraints": [
        "Preserve core-side and warhead-side attachment atoms."
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "ring_strain",
        "off_target_covalency"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "piperidine-linked acrylamide",
          "to": "azetidine-linked acrylamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_026",
      "strategy_name": "Invert a Cys797-directed pyrrolidine stereocenter to the S configuration",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "stereochemical_inversion",
      "required_motif": [
        "R-configured pyrrolidine spacer connecting the ATP-site core to an acrylamide"
      ],
      "edit_instruction": "Invert the spacer stereocenter from R to S without changing connectivity.",
      "property_liability_or_mechanism": [
        "bound-conformation preorganization",
        "Cys797 covalent geometry"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "The stereocenter controls the warhead trajectory rather than an unrelated solvent tail."
      ],
      "preserve_constraints": [
        "Preserve all bonds, attachment atoms, and acrylamide identity."
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "series_specific_SAR",
        "off_target_covalency"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-pyrrolidine-linked acrylamide",
          "to": "S-pyrrolidine-linked acrylamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_027",
      "strategy_name": "Install an acrylamide on a Cys797-facing amide vector",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "electrophile_installation",
      "required_motif": [
        "noncovalent ATP-site inhibitor with a saturated amide on a Cys797-facing vector"
      ],
      "edit_instruction": "Introduce the alpha,beta-unsaturation of an acrylamide while preserving the amide attachment and trajectory.",
      "property_liability_or_mechanism": [
        "Cys797 Michael addition",
        "irreversible inhibition"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "Wild-type structural geometry places the beta-carbon within a productive Cys797 approach."
      ],
      "preserve_constraints": [
        "Preserve the noncovalent ATP-site pharmacophore and amide attachment atom."
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "off_target_covalency",
        "time_dependent_assay_bias"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "propionamide-like nonreactive amide",
          "to": "acrylamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_028",
      "strategy_name": "Replace a Cys797-directed acrylamide with propiolamide",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "warhead_class_replacement",
      "required_motif": [
        "Cys797-directed acrylamide with a validated attachment vector"
      ],
      "edit_instruction": "Replace the C=C unit with C≡C to give the corresponding propiolamide without changing the linker attachment.",
      "property_liability_or_mechanism": [
        "intrinsic electrophile reactivity",
        "Cys797 covalent capture"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "Higher warhead reactivity is acceptable and noncovalent SAR is not being masked."
      ],
      "preserve_constraints": [
        "Preserve amide attachment, core pose, and Cys797 trajectory."
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement"
      ],
      "tradeoff_watchlist": [
        "off_target_covalency",
        "SAR_masking_by_reactivity"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "acrylamide",
          "to": "propiolamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_029",
      "strategy_name": "Alpha-fluorinate a Cys797-directed acrylamide",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "warhead_alpha_fluorination",
      "required_motif": [
        "Cys797-directed acrylamide with alpha-H"
      ],
      "edit_instruction": "Replace the acrylamide alpha-H with F while keeping the beta-carbon and amide attachment unchanged.",
      "property_liability_or_mechanism": [
        "Michael-acceptor reactivity tuning"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "The fluorinated alkene preserves the productive Cys797 approach geometry."
      ],
      "preserve_constraints": [
        "Preserve alkene geometry and warhead attachment vector."
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement"
      ],
      "tradeoff_watchlist": [
        "off_target_covalency",
        "chemical_stability"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "CH2=CH-C(O)N-linker",
          "to": "CH2=C(F)-C(O)N-linker"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_030",
      "strategy_name": "Replace an acrylamide with a 3-aminopropanamide cysteine trap",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "warhead_class_replacement",
      "required_motif": [
        "Cys797-directed acrylamide vector on a 4-anilinoquinazoline-like scaffold"
      ],
      "edit_instruction": "Replace the acrylamide warhead with the matched 3-aminopropanamide cysteine-trap motif at the same core position.",
      "property_liability_or_mechanism": [
        "alternative irreversible Cys797 chemistry"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "The scaffold and attachment geometry are compatible with the reported 3-aminopropanamide EGFR mechanism."
      ],
      "preserve_constraints": [
        "Preserve the ATP-site hinge anchor and warhead attachment point."
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement"
      ],
      "tradeoff_watchlist": [
        "mechanism_uncertainty",
        "off_target_reactivity"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Cys797-directed acrylamide",
          "to": "Cys797-directed 3-aminopropanamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_031",
      "strategy_name": "Deactivate a Cys797 acrylamide to an acetamide",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "warhead_deletion_by_saturation",
      "required_motif": [
        "Cys797-directed acrylamide on a scaffold with substantial noncovalent WT EGFR affinity"
      ],
      "edit_instruction": "Replace the acrylamide with acetamide at the same attachment to remove the Michael acceptor while retaining local geometry.",
      "property_liability_or_mechanism": [
        "recover reversible ATP-site inhibition",
        "remove covalent contribution"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "Covalent engagement adds little potency or creates a reactivity liability in the matched scaffold."
      ],
      "preserve_constraints": [
        "Preserve the core pose, amide attachment, and noncovalent interaction network."
      ],
      "expected_directional_changes": [
        "preserve_wild_type_EGFR_inhibition",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "shorter_target_residence"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "acrylamide",
          "to": "acetamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_032",
      "strategy_name": "Install a terminal morpholine on a C6 propoxy exit vector",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "terminal_basic_heterocycle_installation",
      "required_motif": [
        "4-anilinoquinazoline with a C6 propoxy chain ending in H"
      ],
      "edit_instruction": "Attach morpholine through its ring nitrogen to the terminal carbon of the existing C6 propoxy chain.",
      "property_liability_or_mechanism": [
        "solvent-front occupancy",
        "solvent-facing basicity"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "The C6 propoxy vector follows the wild-type gefitinib-like solvent-exposed trajectory."
      ],
      "preserve_constraints": [
        "Preserve C6-O attachment, three-carbon linker length, and hinge core."
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "basicity_increase",
        "hERG_risk"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "C6-OCH2CH2CH3 quinazoline",
          "to": "C6-OCH2CH2CH2-morpholin-4-yl quinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_033",
      "strategy_name": "Beta-fluorinate a Cys797-directed acrylamide",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "warhead_beta_fluorination",
      "required_motif": [
        "Cys797-directed acrylamide with beta-H"
      ],
      "edit_instruction": "Replace one acrylamide beta-H with F while retaining the amide attachment and alkene topology.",
      "property_liability_or_mechanism": [
        "Michael-acceptor reactivity tuning"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "The substituted beta-carbon can still approach Cys797 without steric misalignment."
      ],
      "preserve_constraints": [
        "Preserve alkene geometry and warhead attachment vector."
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement"
      ],
      "tradeoff_watchlist": [
        "steric_clash",
        "off_target_covalency"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "CH2=CH-C(O)N-linker",
          "to": "FCH=CH-C(O)N-linker"
        }
      ]
    }
  ]
}
```