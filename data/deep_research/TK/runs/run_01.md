## 1. Compact research and operation audit

search_scope: three-pass open discovery + seeded gap audit + open-ended expansion across hinge recognition, exit-vector control, ATP/front/gatekeeper/back/solvent-front pockets, type I/type I½/type II conformations, polar/water/desolvation effects, ligand strain/preorganization, linker/ring/stereochemical/scaffold edits; primary medicinal-chemistry/structural papers, crystallographic/SAR reviews, and bounded computational hydration/microstate studies.
sources: sources_included=22; sources_used_directly=22; full_primary_results_examined=1; review_depths={full-text examined:2, abstract/figure examined:20, metadata screened:0, secondary citation only:0}.
operations: seed_parents_accounted=15/15; regression_anchors_accounted=0/0; prompt_seed_children_audited=79; discovered_operations_audited=9; explicit_seed_alternatives_registered=yes; resolved_no_atomic_child_directives=[]; all_prompt_seed_targeted_searches_completed=yes.
retained: higher_level_ids=[TK_INHIB_001, TK_INHIB_002, TK_INHIB_003, TK_INHIB_004, TK_INHIB_005, TK_INHIB_006, TK_INHIB_007, TK_INHIB_008, TK_INHIB_009]; retained_higher_level=9; concrete_retained=86; concrete_retained_by_evidence_basis={direct_tyrosine_kinase_inhibition:0, binding_proxy:0, structural_rationale:38, medicinal_chemistry_heuristic:26, mechanistic_hypothesis:22}.
disposition: concrete_candidates_examined=88; exact_operational_duplicates_merged=2; excluded_chemically_invalid=0; excluded_mechanistically_indefensible=0; excluded_evidence_unverified=0; excluded_out_of_scope=0.
higher_level_without_concrete: 0; final_expansion_new_operations: 0.
candidate_equation: 88 = 86 + 2 + 0 + 0 + 0 + 0.
source_reconciliation: sources_included=22; sources_used_directly=22; evidence-table row count=22; supported_strategy_id union count=95; frozen_strategy_id count=95; unsupported_frozen_strategy_ids=[]; unknown_supported_strategy_ids=[]; duplicate_final_operation_signatures=[]; JSON_strategy_ids_match=yes.
source_exclusion_audit: blocked_sources=7; overlaps_detected=0; blocked_sources_used=0
untracked_screening: early search-result triage and incidental metadata-level discovery were not prospectively tracked; included/examined/source-use counts above are directly tracked.
search_limitations: many atomic cards are supported at bounded family/structure/mechanism level rather than by exact TK matched pairs; abstract-only or incompletely reported assay conditions prevented any direct_tyrosine_kinase_inhibition assignment.

| operation_id | atomic_operation | disposition | final_ref |
| ------------ | ---------------- | ----------- | --------- |
| TK-SEED-01.01 | 7-azaindole hinge core -> pyrazolo[3,4-b]pyridine hinge core; whole-core replacement | retained_strategy_id | TK_INHIB_010 |
| TK-SEED-01.02 | pyridine hinge core -> 2-aminopyridine hinge core; exocyclic donor installation | retained_strategy_id | TK_INHIB_011 |
| TK-SEED-01.03 | 7-azaindole hinge core -> indole hinge core; hinge acceptor removal by core replacement | retained_strategy_id | TK_INHIB_012 |
| TK-SEED-01.04 | 2-aminopyridine hinge core -> 3-aminopyridine hinge core; donor/acceptor geometry repositioning | retained_strategy_id | TK_INHIB_013 |
| TK-SEED-02.01 | pyridyl ring C-H -> ring N at the matched position; CH-to-N atom replacement | retained_strategy_id | TK_INHIB_014 |
| TK-SEED-02.02 | diazine ring N -> C-H at the matched position; N-to-CH atom replacement | retained_strategy_id | TK_INHIB_015 |
| TK-SEED-02.03 | pyridyl ring N at position 2 -> ring N at position 3; ring-N repositioning | retained_strategy_id | TK_INHIB_016 |
| TK-SEED-02.04 | heteroaryl C-H -> exocyclic NH2; donor installation | retained_strategy_id | TK_INHIB_017 |
| TK-SEED-02.05 | heteroaryl NH2 -> H; donor deletion | retained_strategy_id | TK_INHIB_018 |
| TK-SEED-02.06 | heteroaryl NH2 -> N(CH3)2; donor masking | retained_strategy_id | TK_INHIB_019 |
| TK-SEED-03.01 | pocket-facing H -> methyl; small-hydrophobe addition | retained_strategy_id | TK_INHIB_020 |
| TK-SEED-03.02 | pocket-facing methyl -> H; small-hydrophobe deletion | retained_strategy_id | TK_INHIB_021 |
| TK-SEED-03.03 | methyl at pocket-facing position A -> methyl at nonequivalent position B; hydrophobe repositioning | retained_strategy_id | TK_INHIB_022 |
| TK-SEED-03.04 | pocket-facing methyl -> ethyl; hydrophobe growth | retained_strategy_id | TK_INHIB_023 |
| TK-SEED-03.05 | pocket-facing ethyl -> methyl; hydrophobe contraction | retained_strategy_id | TK_INHIB_024 |
| TK-SEED-03.06 | pocket-facing methyl -> chlorine; hydrophobe replacement | retained_strategy_id | TK_INHIB_025 |
| TK-SEED-04.01 | phenyl pocket ring -> pyridyl ring; phenyl-to-heteroaryl replacement | retained_strategy_id | TK_INHIB_026 |
| TK-SEED-04.02 | phenyl pocket ring -> cyclohexenyl ring; partial-saturation topology replacement | retained_strategy_id | TK_INHIB_027 |
| TK-SEED-04.03 | phenyl pocket ring -> naphthyl ring; fused-ring replacement | retained_strategy_id | TK_INHIB_028 |
| TK-SEED-04.04 | phenyl pocket ring -> bicyclo[1.1.1]pentyl group; bicyclic-ring replacement | retained_strategy_id | TK_INHIB_029 |
| TK-SEED-04.05 | phenyl pocket ring -> spiro[3.3]heptyl group; spiro-ring replacement | retained_strategy_id | TK_INHIB_030 |
| TK-SEED-05.01 | gatekeeper-facing methyl -> ethyl; substituent growth | retained_strategy_id | TK_INHIB_031 |
| TK-SEED-05.02 | gatekeeper-facing ethyl -> methyl; substituent contraction | retained_strategy_id | TK_INHIB_032 |
| TK-SEED-05.03 | gatekeeper-facing n-propyl -> isopropyl; branching | retained_strategy_id | TK_INHIB_033 |
| TK-SEED-05.04 | gatekeeper-facing H -> chlorine; halogenation | retained_strategy_id | TK_INHIB_034 |
| TK-SEED-05.05 | gatekeeper-facing chlorine -> H; dehalogenation | retained_strategy_id | TK_INHIB_035 |
| TK-SEED-05.06 | gatekeeper-facing substituent at core position A -> same substituent at position B; vector repositioning | retained_strategy_id | TK_INHIB_036 |
| TK-SEED-06.01 | back-pocket cycloalkyl -> phenyl; aryl replacement | retained_strategy_id | TK_INHIB_037 |
| TK-SEED-06.02 | back-pocket phenyl -> pyridyl; heteroaryl replacement | retained_strategy_id | TK_INHIB_038 |
| TK-SEED-06.03 | back-pocket phenyl -> aryl-ethynyl group; alkynyl replacement | retained_strategy_id | TK_INHIB_039 |
| TK-SEED-06.04 | back-pocket phenyl -> cyclohexyl; cycloalkyl replacement | retained_strategy_id | TK_INHIB_040 |
| TK-SEED-06.05 | direct back-pocket aryl attachment -> benzamide-linked aryl; amide-linker insertion | retained_strategy_id | TK_INHIB_041 |
| TK-SEED-06.06 | direct back-pocket aryl attachment -> diaryl urea; urea-linker insertion | retained_strategy_id | TK_INHIB_042 |
| TK-SEED-07.01 | solvent-front methyl -> ethyl; extension | retained_strategy_id | TK_INHIB_043 |
| TK-SEED-07.02 | solvent-front ethyl -> methyl; shortening | retained_strategy_id | TK_INHIB_044 |
| TK-SEED-07.03 | solvent-front n-propyl -> isopropyl; branching | retained_strategy_id | TK_INHIB_045 |
| TK-SEED-07.04 | solvent-front phenyl -> pyridyl; polarity editing | retained_strategy_id | TK_INHIB_046 |
| TK-SEED-07.05 | solvent-front terminal H -> dimethylaminomethyl; basic-amine installation | retained_strategy_id | TK_INHIB_047 |
| TK-SEED-07.06 | solvent-front piperidinyl -> H; basic-amine removal | retained_strategy_id | TK_INHIB_048 |
| TK-SEED-07.07 | solvent-front piperidinyl -> morpholinyl; basic-amine replacement | retained_strategy_id | TK_INHIB_049 |
| TK-SEED-08.01 | hinge-facing C-H -> NH2; hydrogen-bond donor installation | retained_strategy_id | TK_INHIB_050 |
| TK-SEED-08.02 | hinge-facing C-H -> ring N; hydrogen-bond acceptor installation | retained_strategy_id | TK_INHIB_051 |
| TK-SEED-08.03 | NH2 donor at position A -> NH2 donor at position B; donor repositioning | retained_strategy_id | TK_INHIB_052 |
| TK-SEED-08.04 | ring N acceptor at position A -> ring N acceptor at position B; acceptor repositioning | retained_strategy_id | TK_INHIB_053 |
| TK-SEED-08.05 | NH donor -> CH; donor deletion | retained_strategy_id | TK_INHIB_054 |
| TK-SEED-08.06 | ring N acceptor -> CH; acceptor deletion | retained_strategy_id | TK_INHIB_055 |
| TK-SEED-08.07 | primary amine NH2 -> N(CH3)2; donor masking | retained_strategy_id | TK_INHIB_056 |
| TK-SEED-08.08 | pyridine N -> N-methylpyridinium; acceptor masking | retained_strategy_id | TK_INHIB_057 |
| TK-SEED-08.09 | NH donor -> OH donor; donor bioisosteric replacement | retained_strategy_id | TK_INHIB_058 |
| TK-SEED-08.10 | amide carbonyl acceptor -> pyridyl ring N acceptor; acceptor bioisosteric replacement | retained_strategy_id | TK_INHIB_059 |
| TK-SEED-09.01 | buried ether O -> CH2; heteroatom deletion | retained_strategy_id | TK_INHIB_060 |
| TK-SEED-09.02 | buried ether O -> CF2; heteroatom replacement | retained_strategy_id | TK_INHIB_061 |
| TK-SEED-10.01 | two-atom methylene linker -> one-atom methylene linker; linker shortening | retained_strategy_id | TK_INHIB_062 |
| TK-SEED-10.02 | one-atom methylene linker -> two-atom methylene linker; linker lengthening | retained_strategy_id | TK_INHIB_063 |
| TK-SEED-10.03 | linker CH2 -> O; linker atom replacement | retained_strategy_id | TK_INHIB_064 |
| TK-SEED-10.04 | linker CH2-CH2 -> CH=CH; bond-order editing | retained_strategy_id | TK_INHIB_065 |
| TK-SEED-10.05 | acyclic three-atom linker -> five-membered ring linker; cyclization | retained_strategy_id | TK_INHIB_066 |
| TK-SEED-10.06 | flexible CH2-CH2 segment -> trans-1,2-cyclopropyl segment; conformational restriction | retained_strategy_id | TK_INHIB_067 |
| TK-SEED-11.01 | R stereocenter -> S stereocenter at the same atom; stereochemical inversion | retained_strategy_id | TK_INHIB_068 |
| TK-SEED-11.02 | achiral CH2 -> CH(CH3) stereocenter; stereocenter installation | retained_strategy_id | TK_INHIB_069 |
| TK-SEED-11.03 | acyclic chiral side chain -> seven-membered chiral ring; stereochemical rigidification | retained_strategy_id | TK_INHIB_070 |
| TK-SEED-12.01 | 7-azaindole hinge core -> pyrazolo[3,4-b]pyridine hinge core; scaffold hop preserving vectors | exact_duplicate_of | TK_INHIB_010 |
| TK-SEED-12.02 | fused imidazopyridazine hinge core -> aminopyrimidine monocycle; scaffold hop preserving ethynyl and tail vectors | retained_strategy_id | TK_INHIB_071 |
| TK-SEED-13.01 | water-network-facing C-H -> ring N; polar-atom installation | retained_strategy_id | TK_INHIB_072 |
| TK-SEED-13.02 | water-network ring N at position A -> ring N at position B; polar-atom repositioning | retained_strategy_id | TK_INHIB_073 |
| TK-SEED-13.03 | water-network ring N -> carbonyl O acceptor motif; polar-atom replacement | retained_strategy_id | TK_INHIB_074 |
| TK-SEED-13.04 | water-network ring N -> CH; polar-atom deletion | retained_strategy_id | TK_INHIB_075 |
| TK-SEED-13.05 | high-energy-water-facing H -> methyl; hydrophobe installation for water displacement | retained_strategy_id | TK_INHIB_076 |
| TK-SEED-13.06 | high-energy-water-facing methyl -> ethyl; hydrophobe growth for water displacement | retained_strategy_id | TK_INHIB_077 |
| TK-SEED-14.01 | hinge heteroaryl C-H -> ring N; ring-heteroatom edit for microstate control | retained_strategy_id | TK_INHIB_078 |
| TK-SEED-14.02 | exocyclic NH2 -> NHCH3; donor edit for microstate control | retained_strategy_id | TK_INHIB_079 |
| TK-SEED-14.03 | amide C=O -> amidine C(=NH); acceptor edit for microstate control | retained_strategy_id | TK_INHIB_080 |
| TK-SEED-14.04 | hinge-core-adjacent H -> F; local electronic substitution for microstate control | retained_strategy_id | TK_INHIB_081 |
| TK-SEED-15.01 | 2-aminopyrimidine C4 substituent -> same substituent at C5; exit-vector relocation | retained_strategy_id | TK_INHIB_082 |
| TK-SEED-15.02 | 2-aminopyrimidine C4 substituent -> same substituent at C6; exit-vector relocation | retained_strategy_id | TK_INHIB_083 |
| TK-SEED-15.03 | 2-aminopyrimidine C5 substituent -> same substituent at C6; exit-vector relocation | retained_strategy_id | TK_INHIB_084 |
| TK-SEED-15.04 | 2-aminopyrimidine C4-H -> C4-R; new substituent installation at C4 | retained_strategy_id | TK_INHIB_085 |
| TK-SEED-15.05 | 2-aminopyrimidine C5-H -> C5-R; new substituent installation at C5 | retained_strategy_id | TK_INHIB_086 |
| TK-SEED-15.06 | 2-aminopyrimidine C6-H -> C6-R; new substituent installation at C6 | retained_strategy_id | TK_INHIB_087 |
| TK-DISC-001 | monocyclic aminopyridine hinge core -> fused imidazopyridine hinge core; core ring annulation | retained_strategy_id | TK_INHIB_088 |
| TK-DISC-002 | phenyl-cyclopentyl linked pocket motif -> indanyl fused ring; ring fusion | retained_strategy_id | TK_INHIB_089 |
| TK-DISC-003 | cyclohexenyl pocket ring -> cyclopentenyl pocket ring; ring contraction | retained_strategy_id | TK_INHIB_090 |
| TK-DISC-004 | cyclopentenyl pocket ring -> cyclohexenyl pocket ring; ring expansion | retained_strategy_id | TK_INHIB_091 |
| TK-DISC-005 | fused imidazopyridazine hinge core -> aminopyrimidine monocycle; whole-core scaffold replacement | exact_duplicate_of | TK_INHIB_071 |
| TK-DISC-006 | diaryl methylene linker -> diaryl ethynyl linker; alkyne insertion across gatekeeper region | retained_strategy_id | TK_INHIB_092 |
| TK-DISC-007 | Ar-CO-NH-Ar' type-II linker -> Ar-NH-CO-Ar' linker; reverse-amide editing | retained_strategy_id | TK_INHIB_093 |
| TK-DISC-008 | phenyl adjacent to an NH linker -> 2-pyridyl adjacent to the NH linker; intramolecular-H-bond pseudo-cyclization | retained_strategy_id | TK_INHIB_094 |
| TK-DISC-009 | solvent-front aniline NH2 -> acrylamide; electrophilic warhead installation | retained_strategy_id | TK_INHIB_095 |

## 2. Compact evidence

| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | ---------------------- | ------------ | ---------------------- | ---------- |
| S01 | Zhao Z, Bourne PE. “How Ligands Interact with the Kinase Hinge.” ACS Med. Chem. Lett. 2023. DOI: 10.1021/acsmedchemlett.3c00212. citeturn24search30 | structural review; kinase hinge interaction geometries and donor/acceptor patterns | abstract/figure examined | TK_INHIB_001, TK_INHIB_010, TK_INHIB_011, TK_INHIB_012, TK_INHIB_013, TK_INHIB_014, TK_INHIB_015, TK_INHIB_016, TK_INHIB_017, TK_INHIB_018, TK_INHIB_019, TK_INHIB_050, TK_INHIB_051, TK_INHIB_052, TK_INHIB_053, TK_INHIB_054, TK_INHIB_055, TK_INHIB_056, TK_INHIB_057, TK_INHIB_058, TK_INHIB_059, TK_INHIB_082, TK_INHIB_083, TK_INHIB_084, TK_INHIB_085, TK_INHIB_086, TK_INHIB_087 | Family-level structural support; not exact matched-pair biochemical evidence. |
| S02 | Xing L, Rai B, Lunney EA. “Scaffold mining of kinase hinge binders in crystal structure database.” J. Comput.-Aided Mol. Des. 2014, 28, 13–23. DOI: 10.1007/s10822-013-9700-4. citeturn24search3turn24search7 | structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement | abstract/figure examined | TK_INHIB_002, TK_INHIB_010, TK_INHIB_011, TK_INHIB_012, TK_INHIB_013, TK_INHIB_071, TK_INHIB_088 | Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop. |
| S03 | Irie T, Sawa M. “7-Azaindole: A Versatile Scaffold for Developing Kinase Inhibitors.” Chem. Pharm. Bull. 2018, 66, 29–36. DOI: 10.1248/cpb.c17-00380. citeturn19view3 | full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization | full-text examined | TK_INHIB_001, TK_INHIB_002, TK_INHIB_003, TK_INHIB_010, TK_INHIB_011, TK_INHIB_012, TK_INHIB_013, TK_INHIB_020, TK_INHIB_021, TK_INHIB_022, TK_INHIB_023, TK_INHIB_024, TK_INHIB_025, TK_INHIB_082, TK_INHIB_083, TK_INHIB_084, TK_INHIB_085, TK_INHIB_086, TK_INHIB_087 | Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs. |
| S04 | Arter C et al. “Structural features of the protein kinase domain and targeted binding by small-molecule inhibitors.” J. Biol. Chem. 2022, 298, 102247. DOI: 10.1016/j.jbc.2022.102247. citeturn10search1 | structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture | abstract/figure examined | TK_INHIB_003, TK_INHIB_006, TK_INHIB_020, TK_INHIB_021, TK_INHIB_022, TK_INHIB_023, TK_INHIB_024, TK_INHIB_025, TK_INHIB_026, TK_INHIB_027, TK_INHIB_028, TK_INHIB_029, TK_INHIB_030, TK_INHIB_089, TK_INHIB_090, TK_INHIB_091 | Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs. |
| S05 | Cowan-Jacob SW et al. “Structural biology contributions to the discovery of drugs to treat chronic myelogenous leukaemia.” Acta Crystallogr. D 2007, 63, 80–93. DOI: 10.1107/S0907444906047287. citeturn19view2turn20view0turn20view3 | primary structural study; Abl DFG-out pocket use, gatekeeper fit, amide/reverse-amide/urea polar geometry | full-text examined | TK_INHIB_003, TK_INHIB_006, TK_INHIB_031, TK_INHIB_032, TK_INHIB_033, TK_INHIB_034, TK_INHIB_035, TK_INHIB_036, TK_INHIB_037, TK_INHIB_038, TK_INHIB_039, TK_INHIB_040, TK_INHIB_041, TK_INHIB_042, TK_INHIB_092, TK_INHIB_093 | Structures and series-level c-Abl inhibition are detailed, but exact parent→child assay conditions for this library were not verified. |
| S06 | Thomas M et al. “Discovery of 5-(arenethynyl) hetero-monocyclic derivatives as potent inhibitors of BCR-ABL including the T315I gatekeeper mutant.” Bioorg. Med. Chem. Lett. 2011, 21, 3743–3748. DOI: 10.1016/j.bmcl.2011.04.060. citeturn18search1turn16search6 | primary article; BCR-ABL hinge-core scaffold replacement and ethynyl gatekeeper trajectory | abstract/figure examined | TK_INHIB_071, TK_INHIB_092 | Abstract/figure only; exact parent/child assay conditions were not independently verified. |
| S07 | Ellis JM et al. “Carboxamide Spleen Tyrosine Kinase (Syk) Inhibitors: Leveraging Ground State Interactions To Accelerate Optimization.” ACS Med. Chem. Lett. 2016, 7, 1151–1155. DOI: 10.1021/acsmedchemlett.6b00353. citeturn22search0turn22search1turn22search7 | primary article; Syk strain relief, CH-to-N core editing, intramolecular-H-bond preorganization | abstract/figure examined | TK_INHIB_005, TK_INHIB_014, TK_INHIB_062, TK_INHIB_063, TK_INHIB_064, TK_INHIB_065, TK_INHIB_066, TK_INHIB_067, TK_INHIB_094 | Accessible result excerpts support the mechanism and endpoints, but full assay-condition verification was not completed. |
| S08 | Zhang W et al. “Pseudo-Cyclization through Intramolecular Hydrogen Bond Enables Discovery of Pyridine Substituted Pyrimidines as New Mer Kinase Inhibitors.” J. Med. Chem. 2013, 56, 9683–9692. DOI: 10.1021/jm401387j. citeturn23search1turn23search5 | primary article; Mer-kinase pseudo-cyclization by intramolecular hydrogen bonding | abstract/figure examined | TK_INHIB_094 | Abstract/figure only; used for the bounded preorganization operation rather than direct matched-pair classification. |
| S09 | Lopez-Tapia F et al. “A potent seven-membered cyclic BTK chiral inhibitor conceived by structure-based drug design to lock its bioactive conformation.” Bioorg. Med. Chem. Lett. 2019, 29, 1074–1078. DOI: 10.1016/j.bmcl.2019.03.001. citeturn23search2turn23search14 | primary article; BTK cyclization, chiral rigidification and X-ray-confirmed bound conformation | abstract/figure examined | TK_INHIB_005, TK_INHIB_066, TK_INHIB_067, TK_INHIB_068, TK_INHIB_069, TK_INHIB_070 | Abstract/figure only; supports cyclization/stereochemical preorganization, not every generic stereo edit. |
| S10 | Stachel SJ et al. “Maximizing Diversity from a Kinase Screen: Identification of Novel and Selective pan-Trk Inhibitors for Chronic Pain.” J. Med. Chem. 2014, 57, 5800–5816. DOI: 10.1021/jm5006429. citeturn23search0 | primary article; Trk inhibitor water-mediated hydrogen bond to catalytic Asp | abstract/figure examined | TK_INHIB_008, TK_INHIB_072, TK_INHIB_073, TK_INHIB_074, TK_INHIB_075 | Abstract/figure only; supports retention/reorganization of a structurally observed water bridge, not arbitrary water edits. |
| S11 | “Application of MM-GB/SA and WaterMap to SRC kinase inhibitors potency prediction.” ACS Med. Chem. Lett. 2012, 3, 94–99. DOI: 10.1021/ml200222u. citeturn3search15turn17search2 | computational primary study; SRC hydration thermodynamics and high-energy-water displacement hypothesis | abstract/figure examined | TK_INHIB_009, TK_INHIB_076, TK_INHIB_077 | Computational support only; water-displacement cards remain mechanistic hypotheses. |
| S12 | Zhou Y et al. “Targeting Gatekeeper Mutations for Kinase Drug Discovery.” J. Med. Chem. 2022, 65, 15540–15558. DOI: 10.1021/acs.jmedchem.2c01361. citeturn24search2turn24search6 | review; gatekeeper sterics, resistance mechanisms and structure-guided design strategies | abstract/figure examined | TK_INHIB_031, TK_INHIB_032, TK_INHIB_033, TK_INHIB_034, TK_INHIB_035, TK_INHIB_036, TK_INHIB_092 | Review-level bounded-family support; not exact matched-pair evidence for every gatekeeper substituent edit. |
| S13 | Zhou Y, Kang J, Lu X. “Targeting Solvent-Front Mutations for Kinase Drug Discovery: From Structural Basis to Design Strategies.” J. Med. Chem. 2024, 67, 14702–14722. DOI: 10.1021/acs.jmedchem.4c00361. citeturn24search1turn24search5 | review; solvent-front steric and polarity design strategies | abstract/figure examined | TK_INHIB_007, TK_INHIB_043, TK_INHIB_044, TK_INHIB_045, TK_INHIB_046, TK_INHIB_047, TK_INHIB_048, TK_INHIB_049 | Review-level family support; solvent-exposed edits can affect ADME without improving biochemical binding. |
| S14 | Pulz R et al. “Design of Potent and Selective Covalent Inhibitors of Bruton’s Tyrosine Kinase Targeting an Inactive Conformation.” ACS Med. Chem. Lett. 2019. DOI: 10.1021/acsmedchemlett.9b00317. citeturn23search3turn23search15 | primary article; BTK electrophile installation from a reversible scaffold toward Cys481 | abstract/figure examined | TK_INHIB_095 | Covalent special case; biochemical potency conflates reversible recognition and reaction kinetics. |
| S15 | Ranepura G et al. “Kinase inhibitors can change protonation or tautomeric state upon binding.” bioRxiv, posted 2026-07-30. DOI: 10.64898/2026.07.27.741060. citeturn24search4 | preprint/computational analysis; binding-linked protonation and tautomer-state shifts in kinase inhibitors | abstract/figure examined | TK_INHIB_078, TK_INHIB_079, TK_INHIB_080, TK_INHIB_081 | Preprint and computational/mechanistic evidence; no exact biochemical transformation pair. |
| S16 | Bauer MR et al. “Put a ring on it: application of small aliphatic rings in medicinal chemistry.” RSC Med. Chem. 2021, 12, 448–471. DOI: 10.1039/d0md00370k. citeturn17search0turn17search3 | medicinal-chemistry review; cyclopropane, bicyclo[1.1.1]pentane and small-ring topology/preorganization | abstract/figure examined | TK_INHIB_029, TK_INHIB_030, TK_INHIB_067, TK_INHIB_089, TK_INHIB_090, TK_INHIB_091 | General medicinal chemistry rather than tyrosine-kinase-specific evidence; used only with kinase structural mechanisms. |
| S17 | Zhao Z et al. “Exploration of Type II Binding Mode: A Privileged Approach for Kinase Inhibitor Focused Drug Discovery?” ACS Chem. Biol. 2014, 9, 1230–1241. DOI: 10.1021/cb500129t. citeturn6search3 | review/structural survey; type-II head-linker-tail architecture and DFG-out pocket recognition | abstract/figure examined | TK_INHIB_006, TK_INHIB_037, TK_INHIB_038, TK_INHIB_039, TK_INHIB_040, TK_INHIB_041, TK_INHIB_042, TK_INHIB_093 | Kinase-wide family support; exact back-pocket substitutions remain series- and conformation-dependent. |
| S18 | Lei H et al. “An exploration of solvent-front region high affinity moiety leading to novel potent ALK & ROS1 dual inhibitors with mutant-combating effects.” Bioorg. Med. Chem. 2019. DOI: 10.1016/j.bmc.2019.115051. citeturn11search18 | primary article; ALK/ROS1 solvent-front moiety optimization with enzymatic activity | abstract/figure examined | TK_INHIB_043, TK_INHIB_044, TK_INHIB_045, TK_INHIB_046, TK_INHIB_047, TK_INHIB_048, TK_INHIB_049 | Abstract/figure only; supports the solvent-front optimization family, not every listed tail edit. |
| S19 | Liu J et al. “Discovery of 8-Amino-imidazo[1,5-a]pyrazines as Reversible BTK Inhibitors.” ACS Med. Chem. Lett. 2016, 7, 198–203. DOI: 10.1021/acsmedchemlett.5b00463. citeturn5search5 | primary article; reversible BTK hinge interactions involving an exocyclic amino heteroaryl motif | abstract/figure examined | TK_INHIB_011, TK_INHIB_017, TK_INHIB_050 | Abstract/figure only; supports exocyclic-donor geometry as a bounded motif family. |
| S20 | “Discovery of Substituted 1H-Pyrazolo[3,4-b]pyridine Derivatives as Potent and Selective FGFR Kinase Inhibitors.” ACS Med. Chem. Lett. 2016, 7, 629–634. DOI: 10.1021/acsmedchemlett.6b00066. citeturn2search1 | primary article; FGFR-active pyrazolo[3,4-b]pyridine hinge-core family | abstract/figure examined | TK_INHIB_010 | Abstract/figure only; does not establish the exact 7-azaindole→pyrazolopyridine matched pair. |
| S21 | Bissantz C, Kuhn B, Stahl M. “A Medicinal Chemist’s Guide to Molecular Interactions.” J. Med. Chem. 2010, 53, 5061–5084. DOI: 10.1021/jm100112j. citeturn26search1turn26search2 | medicinal-chemistry review; hydrogen-bond geometry, desolvation and buried unsatisfied polarity | abstract/figure examined | TK_INHIB_004, TK_INHIB_015, TK_INHIB_018, TK_INHIB_019, TK_INHIB_050, TK_INHIB_051, TK_INHIB_052, TK_INHIB_053, TK_INHIB_054, TK_INHIB_055, TK_INHIB_056, TK_INHIB_057, TK_INHIB_058, TK_INHIB_059, TK_INHIB_060, TK_INHIB_061 | General interaction physics; exact kinase edit effects remain context dependent. |
| S22 | Elkamhawy A, Ali EMH, Lee K. “New horizons in drug discovery of lymphocyte-specific protein tyrosine kinase (Lck) inhibitors: a decade review.” J. Enzyme Inhib. Med. Chem. 2021, 36, 1574–1602. DOI: 10.1080/14756366.2021.1937143. citeturn18search5turn18search9 | review; Lck SAR including pocket-ring size and heterocycle changes | abstract/figure examined | TK_INHIB_027, TK_INHIB_090, TK_INHIB_091 | Review-level Lck evidence; inverse ring contraction is mechanistic transfer from ring-size SAR, not an exact reported potency-improving pair. |

direct_tyrosine_kinase_inhibition: 0; no strategy met the primary-result verification criteria.

## 3. Final machine-readable JSON strategy library

```json
{
  "target_property": "tyrosine_kinase_inhibitory_activity",
  "library_name": "tyrosine_kinase_inhibitory_activity_strategy_library",
  "library_version": "draft_v0.3",
  "description": "LLM-ready molecular transformation strategy library for improving biochemical tyrosine kinase inhibitory activity of small molecules in hit-to-lead and lead optimization.",
  "strategies": [
    {
      "strategy_id": "TK_INHIB_001",
      "strategy_name": "Optimize hinge donor-acceptor geometry",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "hinge_geometry_optimization",
      "required_motif": [
        "ATP-site hinge-binding scaffold"
      ],
      "edit_instruction": "Edit hinge-core heteroatoms or exocyclic donors so the experimentally supported pose makes the intended backbone contacts.",
      "property_liability_or_mechanism": [
        "hinge recognition and binding geometry"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "A co-structure or strong structural family defines the hinge contact pattern."
      ],
      "preserve_constraints": [
        "Preserve pocket-facing exit vectors and the supported inhibitor mode."
      ],
      "expected_directional_changes": [
        "satisfy_hinge_interaction",
        "decrease_biochemical_IC50"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "binding_mode_flip"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "single-contact hinge binder",
          "to": "bidentate hinge binder"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_002",
      "strategy_name": "Preserve pharmacophore vectors during scaffold hopping",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "scaffold_hopping",
      "required_motif": [
        "hinge-binding core with mapped attachment vectors"
      ],
      "edit_instruction": "Replace the core only with scaffolds that reproduce hinge interaction atoms and mapped exit vectors.",
      "property_liability_or_mechanism": [
        "change scaffold while retaining productive geometry"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "The parent binding mode is structurally supported."
      ],
      "preserve_constraints": [
        "Preserve hinge contacts, attachment identities, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "novelty_loss"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "fused hinge core",
          "to": "vector-matched monocyclic hinge core"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_003",
      "strategy_name": "Tune pocket occupancy at a fixed exit vector",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "pocket_occupancy_optimization",
      "required_motif": [
        "pocket-facing substituent with a defined attachment atom"
      ],
      "edit_instruction": "Grow, contract, reposition, or replace the substituent only within structurally supported free volume.",
      "property_liability_or_mechanism": [
        "hydrophobic complementarity and steric fit"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose identifies the pocket and available volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and core pose."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "pocket-facing methyl",
          "to": "pocket-fitting ethyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_004",
      "strategy_name": "Balance polar interactions against desolvation",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "polar_interaction_optimization",
      "required_motif": [
        "buried or partially buried ligand polar group"
      ],
      "edit_instruction": "Install, move, replace, mask, or delete polarity only when its bound-state interaction can compensate desolvation.",
      "property_liability_or_mechanism": [
        "directional polar recognition versus desolvation cost"
      ],
      "allowed_modification_scope": [
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "The pose distinguishes satisfied from unsatisfied ligand polarity."
      ],
      "preserve_constraints": [
        "Preserve indispensable hinge and ionic contacts."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "buried unsatisfied ether",
          "to": "nonaccepting carbon linker"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_005",
      "strategy_name": "Preorganize the supported bound conformation",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "conformational_preorganization",
      "required_motif": [
        "flexible motif with a structurally supported bound conformation"
      ],
      "edit_instruction": "Reduce avoidable conformational strain by cyclization, rigidification, stereochemical bias, or intramolecular hydrogen bonding.",
      "property_liability_or_mechanism": [
        "reduce ligand strain and conformational entropy cost"
      ],
      "allowed_modification_scope": [
        "linker",
        "side_chain_only"
      ],
      "applicable_when": [
        "The bound conformation and strained or flexible torsions are structurally defined."
      ],
      "preserve_constraints": [
        "Preserve pharmacophore distances and attachment identities."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "flexible acyclic side chain",
          "to": "bound-shape-matched cyclic side chain"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_006",
      "strategy_name": "Match type-II geometry to the DFG-out state",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "type_ii_geometry_optimization",
      "required_motif": [
        "ATP-site head linked toward a DFG-out back pocket"
      ],
      "edit_instruction": "Align the linker donor-acceptor pattern and hydrophobic tail with the supported DFG-out pocket.",
      "property_liability_or_mechanism": [
        "stabilize a type-II binding geometry"
      ],
      "allowed_modification_scope": [
        "linker",
        "non-core_substituent"
      ],
      "applicable_when": [
        "Experimental structure supports a DFG-out-accessible kinase conformation."
      ],
      "preserve_constraints": [
        "Preserve ATP-site head contacts and DFG-out trajectory."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode",
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "mutation_sensitivity"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "poorly fitted type-II tail",
          "to": "DFG-out-complementary tail"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_007",
      "strategy_name": "Optimize the solvent front without moving the core",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "solvent_front_optimization",
      "required_motif": [
        "solvent-front substituent on a fixed core exit vector"
      ],
      "edit_instruction": "Change tail length, branching, polarity, or basicity at the existing solvent-front attachment while holding the core pose fixed.",
      "property_liability_or_mechanism": [
        "solvent-front contacts and mutation accommodation"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "The solvent-front vector is structurally identified."
      ],
      "preserve_constraints": [
        "Preserve the core attachment atom and ATP-site binding mode."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "solvent-front phenyl",
          "to": "solvent-front pyridyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_008",
      "strategy_name": "Retain or reorganize a productive water network",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water_network_optimization",
      "required_motif": [
        "ligand atom contacting a structurally supported ordered water"
      ],
      "edit_instruction": "Edit the polar atom position or identity to preserve or improve the ordered water-mediated interaction.",
      "property_liability_or_mechanism": [
        "water-mediated polar recognition"
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "non-core_substituent"
      ],
      "applicable_when": [
        "A structure identifies an ordered water bridging ligand and kinase."
      ],
      "preserve_constraints": [
        "Preserve neighboring pharmacophore geometry and avoid assuming all waters are conserved."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "binding_mode_flip"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "water-facing ring CH",
          "to": "water-facing ring N"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_009",
      "strategy_name": "Displace a structurally unfavorable bound water",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "water_displacement",
      "required_motif": [
        "hydrophobic cavity containing a predicted high-energy water"
      ],
      "edit_instruction": "Install or grow a hydrophobe only into the volume of a hydration site predicted to be energetically unfavorable.",
      "property_liability_or_mechanism": [
        "release unfavorable confined water"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "Hydration analysis and structure agree on a displaceable water site."
      ],
      "preserve_constraints": [
        "Preserve the core pose and avoid displacing waters that complete favorable networks."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "cavity-facing H",
          "to": "cavity-facing methyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_010",
      "strategy_name": "Replace 7-azaindole with pyrazolo[3,4-b]pyridine",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "whole_core_scaffold_replacement",
      "required_motif": [
        "7-azaindole hinge core with two fixed exit vectors"
      ],
      "edit_instruction": "Replace the entire 7-azaindole with a pyrazolo[3,4-b]pyridine mapped to the same hinge contacts and exits.",
      "property_liability_or_mechanism": [
        "preserve hinge-recognition geometry while changing core electronics"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "7-azaindole",
          "to": "pyrazolo[3,4-b]pyridine"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_011",
      "strategy_name": "Install a 2-amino donor on a pyridine hinge core",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "donor_installation",
      "required_motif": [
        "pyridine hinge core with C2 facing a hinge carbonyl"
      ],
      "edit_instruction": "Replace C2-H with C2-NH2 while retaining the pyridine ring nitrogen.",
      "property_liability_or_mechanism": [
        "add a bidentate hinge-recognition pattern"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "satisfy_hinge_interaction",
        "decrease_biochemical_IC50"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-unsubstituted pyridine",
          "to": "2-aminopyridine"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_012",
      "strategy_name": "Replace 7-azaindole with indole to remove the ring acceptor",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "whole_core_scaffold_replacement",
      "required_motif": [
        "7-azaindole hinge core"
      ],
      "edit_instruction": "Replace the aza ring nitrogen with carbon to give indole while keeping ring fusion and exits fixed.",
      "property_liability_or_mechanism": [
        "test necessity of the hinge acceptor and reduce polarity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "7-azaindole",
          "to": "indole"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_013",
      "strategy_name": "Reposition aminopyridine hinge donor geometry",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "hinge_core_regioisomerization",
      "required_motif": [
        "2-aminopyridine hinge core"
      ],
      "edit_instruction": "Move the exocyclic amino group from C2 to C3 while preserving the ring nitrogen and external attachments.",
      "property_liability_or_mechanism": [
        "reposition hinge donor/acceptor vectors"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "binding_mode_flip"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-aminopyridine",
          "to": "3-aminopyridine"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_014",
      "strategy_name": "Replace a hinge-facing heteroaryl CH with N",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "atom_replacement",
      "required_motif": [
        "hinge-binding heteroaryl CH at a structurally defined position"
      ],
      "edit_instruction": "Replace only the selected aromatic CH with ring nitrogen.",
      "property_liability_or_mechanism": [
        "add an acceptor and tune electronics without moving exits"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "satisfy_hinge_interaction",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "microstate_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "pyridine CH",
          "to": "diazine N"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_015",
      "strategy_name": "Replace a hinge-core ring nitrogen with CH",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "atom_replacement",
      "required_motif": [
        "hinge-binding diazine ring N at a structurally defined position"
      ],
      "edit_instruction": "Replace only the selected ring nitrogen with CH.",
      "property_liability_or_mechanism": [
        "remove an unnecessary acceptor and reduce desolvation cost"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "diazine N",
          "to": "pyridine CH"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_016",
      "strategy_name": "Reposition a heteroaryl ring nitrogen",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "ring_nitrogen_repositioning",
      "required_motif": [
        "pyridyl hinge core with fixed external attachments"
      ],
      "edit_instruction": "Move the ring nitrogen from one nonequivalent ring position to the adjacent mapped position without changing attachments.",
      "property_liability_or_mechanism": [
        "retune hinge acceptor geometry and core dipole"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "binding_mode_flip"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-pyridyl",
          "to": "3-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_017",
      "strategy_name": "Install an exocyclic amino donor on a heteroaryl core",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "donor_installation",
      "required_motif": [
        "hinge heteroaryl C-H facing a hinge carbonyl"
      ],
      "edit_instruction": "Replace the selected ring hydrogen with NH2.",
      "property_liability_or_mechanism": [
        "add a directional hinge hydrogen-bond donor"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "satisfy_hinge_interaction"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "heteroaryl-H",
          "to": "heteroaryl-NH2"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_018",
      "strategy_name": "Delete an exocyclic amino donor",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "donor_deletion",
      "required_motif": [
        "exocyclic NH2 on a hinge heteroaryl"
      ],
      "edit_instruction": "Replace the exocyclic NH2 with H at the same ring carbon.",
      "property_liability_or_mechanism": [
        "remove an unsatisfied or geometrically poor donor"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "heteroaryl-NH2",
          "to": "heteroaryl-H"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_019",
      "strategy_name": "Mask an exocyclic amino donor by dimethylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "donor_masking",
      "required_motif": [
        "exocyclic primary amino group not required as a hinge donor"
      ],
      "edit_instruction": "Convert NH2 to N(CH3)2 without changing the ring attachment.",
      "property_liability_or_mechanism": [
        "remove donor capacity while retaining a local basic nitrogen"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "heteroaryl-NH2",
          "to": "heteroaryl-N(CH3)2"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_020",
      "strategy_name": "Add a methyl into a defined hydrophobic pocket",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "substituent_edit",
      "required_motif": [
        "pocket-facing substituent at a fixed core atom"
      ],
      "edit_instruction": "Replace the selected H with methyl at the existing vector.",
      "property_liability_or_mechanism": [
        "increase local hydrophobic contact and pocket occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "aryl-H",
          "to": "aryl-CH3"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_021",
      "strategy_name": "Delete a pocket-facing methyl",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "substituent_edit",
      "required_motif": [
        "pocket-facing substituent at a fixed core atom"
      ],
      "edit_instruction": "Replace methyl with H at the same attachment atom.",
      "property_liability_or_mechanism": [
        "relieve steric clash or overpacking"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "aryl-CH3",
          "to": "aryl-H"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_022",
      "strategy_name": "Reposition a methyl around the core",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "substituent_edit",
      "required_motif": [
        "pocket-facing substituent at a fixed core atom"
      ],
      "edit_instruction": "Move one existing methyl from the current ring position to a named nonequivalent position while keeping all other attachments fixed.",
      "property_liability_or_mechanism": [
        "redirect hydrophobic occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "4-methyl heteroaryl",
          "to": "5-methyl heteroaryl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_023",
      "strategy_name": "Grow methyl to ethyl in a defined pocket",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "substituent_edit",
      "required_motif": [
        "pocket-facing substituent at a fixed core atom"
      ],
      "edit_instruction": "Replace methyl with ethyl at the same attachment atom.",
      "property_liability_or_mechanism": [
        "fill additional hydrophobic volume"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "aryl-CH3",
          "to": "aryl-CH2CH3"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_024",
      "strategy_name": "Contract ethyl to methyl in a defined pocket",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "substituent_edit",
      "required_motif": [
        "pocket-facing substituent at a fixed core atom"
      ],
      "edit_instruction": "Replace ethyl with methyl at the same attachment atom.",
      "property_liability_or_mechanism": [
        "reduce overpacking and ligand strain"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "aryl-CH2CH3",
          "to": "aryl-CH3"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_025",
      "strategy_name": "Replace methyl with chlorine at a pocket-facing site",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_edit",
      "required_motif": [
        "pocket-facing substituent at a fixed core atom"
      ],
      "edit_instruction": "Replace methyl with chlorine at the same ring carbon.",
      "property_liability_or_mechanism": [
        "change size, polarizability, and hydrophobic contact at fixed vector"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "aryl-CH3",
          "to": "aryl-Cl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_026",
      "strategy_name": "Replace phenyl with pyridyl at fixed attachments",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_system_replacement",
      "required_motif": [
        "phenyl ring at a structurally supported pocket vector"
      ],
      "edit_instruction": "Replace the phenyl ring with pyridyl while preserving the same attachment identity.",
      "property_liability_or_mechanism": [
        "alter topology, polarity, or three-dimensional shape at a fixed vector"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "pyridyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_027",
      "strategy_name": "Replace phenyl with cyclohexenyl at fixed attachments",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_system_replacement",
      "required_motif": [
        "phenyl ring at a structurally supported pocket vector"
      ],
      "edit_instruction": "Replace the phenyl ring with cyclohexenyl while preserving the same attachment identity.",
      "property_liability_or_mechanism": [
        "alter topology, polarity, or three-dimensional shape at a fixed vector"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "cyclohexenyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_028",
      "strategy_name": "Replace phenyl with naphthyl at fixed attachment",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_system_replacement",
      "required_motif": [
        "phenyl ring at a structurally supported pocket vector"
      ],
      "edit_instruction": "Replace the phenyl ring with naphthyl while preserving the same attachment identity.",
      "property_liability_or_mechanism": [
        "alter topology, polarity, or three-dimensional shape at a fixed vector"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "naphthyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_029",
      "strategy_name": "Replace phenyl with bicyclo[1.1.1]pentyl at fixed attachment",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_system_replacement",
      "required_motif": [
        "phenyl ring at a structurally supported pocket vector"
      ],
      "edit_instruction": "Replace the phenyl ring with bicyclo[1.1.1]pentyl while preserving the same attachment identity.",
      "property_liability_or_mechanism": [
        "alter topology, polarity, or three-dimensional shape at a fixed vector"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "bicyclo[1.1.1]pentyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_030",
      "strategy_name": "Replace phenyl with spiro[3.3]heptyl at fixed attachment",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_system_replacement",
      "required_motif": [
        "phenyl ring at a structurally supported pocket vector"
      ],
      "edit_instruction": "Replace the phenyl ring with spiro[3.3]heptyl while preserving the same attachment identity.",
      "property_liability_or_mechanism": [
        "alter topology, polarity, or three-dimensional shape at a fixed vector"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "spiro[3.3]heptyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_031",
      "strategy_name": "Grow a gatekeeper-facing methyl to ethyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "gatekeeper_vector_edit",
      "required_motif": [
        "substituent directed toward the gatekeeper region"
      ],
      "edit_instruction": "Convert methyl to ethyl while keeping the hinge-binding motif and other exits fixed.",
      "property_liability_or_mechanism": [
        "tune steric complementarity near the gatekeeper"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "mutation_sensitivity"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "methyl",
          "to": "ethyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_032",
      "strategy_name": "Contract a gatekeeper-facing ethyl to methyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "gatekeeper_vector_edit",
      "required_motif": [
        "substituent directed toward the gatekeeper region"
      ],
      "edit_instruction": "Convert ethyl to methyl while keeping the hinge-binding motif and other exits fixed.",
      "property_liability_or_mechanism": [
        "tune steric complementarity near the gatekeeper"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "mutation_sensitivity"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "ethyl",
          "to": "methyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_033",
      "strategy_name": "Branch a gatekeeper-facing propyl group",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "gatekeeper_vector_edit",
      "required_motif": [
        "substituent directed toward the gatekeeper region"
      ],
      "edit_instruction": "Convert n-propyl to isopropyl while keeping the hinge-binding motif and other exits fixed.",
      "property_liability_or_mechanism": [
        "tune steric complementarity near the gatekeeper"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "mutation_sensitivity"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "n-propyl",
          "to": "isopropyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_034",
      "strategy_name": "Install chlorine on a gatekeeper-facing vector",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "gatekeeper_vector_edit",
      "required_motif": [
        "substituent directed toward the gatekeeper region"
      ],
      "edit_instruction": "Convert H to Cl while keeping the hinge-binding motif and other exits fixed.",
      "property_liability_or_mechanism": [
        "tune steric complementarity near the gatekeeper"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "mutation_sensitivity"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "H",
          "to": "Cl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_035",
      "strategy_name": "Delete gatekeeper-facing chlorine",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "gatekeeper_vector_edit",
      "required_motif": [
        "substituent directed toward the gatekeeper region"
      ],
      "edit_instruction": "Convert Cl to H while keeping the hinge-binding motif and other exits fixed.",
      "property_liability_or_mechanism": [
        "tune steric complementarity near the gatekeeper"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "mutation_sensitivity"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Cl",
          "to": "H"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_036",
      "strategy_name": "Reposition the gatekeeper-facing substituent vector",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "gatekeeper_vector_edit",
      "required_motif": [
        "substituent directed toward the gatekeeper region"
      ],
      "edit_instruction": "Convert 4-substituted hinge core to 5-substituted hinge core while keeping the hinge-binding motif and other exits fixed.",
      "property_liability_or_mechanism": [
        "tune steric complementarity near the gatekeeper"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the attachment atom, exit vector, and inhibitor mode."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "mutation_sensitivity"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "4-substituted hinge core",
          "to": "5-substituted hinge core"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_037",
      "strategy_name": "Replace a back-pocket cycloalkyl with phenyl",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "back_pocket_edit",
      "required_motif": [
        "type-II-compatible vector entering a supported back pocket"
      ],
      "edit_instruction": "Replace cyclohexyl with phenyl along the same back-pocket trajectory.",
      "property_liability_or_mechanism": [
        "improve DFG-out pocket occupancy or linker hydrogen bonding"
      ],
      "allowed_modification_scope": [
        "non-core_substituent",
        "linker"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve ATP-site head placement, the back-pocket trajectory, and DFG-out compatibility."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "cyclohexyl",
          "to": "phenyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_038",
      "strategy_name": "Replace a back-pocket phenyl with pyridyl",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "back_pocket_edit",
      "required_motif": [
        "type-II-compatible vector entering a supported back pocket"
      ],
      "edit_instruction": "Replace phenyl with pyridyl along the same back-pocket trajectory.",
      "property_liability_or_mechanism": [
        "improve DFG-out pocket occupancy or linker hydrogen bonding"
      ],
      "allowed_modification_scope": [
        "non-core_substituent",
        "linker"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve ATP-site head placement, the back-pocket trajectory, and DFG-out compatibility."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "pyridyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_039",
      "strategy_name": "Replace a back-pocket phenyl with an aryl-ethynyl group",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "back_pocket_edit",
      "required_motif": [
        "type-II-compatible vector entering a supported back pocket"
      ],
      "edit_instruction": "Replace phenyl with phenyl-ethynyl along the same back-pocket trajectory.",
      "property_liability_or_mechanism": [
        "improve DFG-out pocket occupancy or linker hydrogen bonding"
      ],
      "allowed_modification_scope": [
        "non-core_substituent",
        "linker"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve ATP-site head placement, the back-pocket trajectory, and DFG-out compatibility."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "phenyl-ethynyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_040",
      "strategy_name": "Replace a back-pocket phenyl with cyclohexyl",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "back_pocket_edit",
      "required_motif": [
        "type-II-compatible vector entering a supported back pocket"
      ],
      "edit_instruction": "Replace phenyl with cyclohexyl along the same back-pocket trajectory.",
      "property_liability_or_mechanism": [
        "improve DFG-out pocket occupancy or linker hydrogen bonding"
      ],
      "allowed_modification_scope": [
        "non-core_substituent",
        "linker"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve ATP-site head placement, the back-pocket trajectory, and DFG-out compatibility."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "cyclohexyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_041",
      "strategy_name": "Insert an amide before a back-pocket aryl",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "back_pocket_edit",
      "required_motif": [
        "type-II-compatible vector entering a supported back pocket"
      ],
      "edit_instruction": "Replace Ar-Ar' with Ar-CO-NH-Ar' along the same back-pocket trajectory.",
      "property_liability_or_mechanism": [
        "improve DFG-out pocket occupancy or linker hydrogen bonding"
      ],
      "allowed_modification_scope": [
        "non-core_substituent",
        "linker"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve ATP-site head placement, the back-pocket trajectory, and DFG-out compatibility."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-Ar'",
          "to": "Ar-CO-NH-Ar'"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_042",
      "strategy_name": "Insert a urea before a back-pocket aryl",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "back_pocket_edit",
      "required_motif": [
        "type-II-compatible vector entering a supported back pocket"
      ],
      "edit_instruction": "Replace Ar-Ar' with Ar-NH-CO-NH-Ar' along the same back-pocket trajectory.",
      "property_liability_or_mechanism": [
        "improve DFG-out pocket occupancy or linker hydrogen bonding"
      ],
      "allowed_modification_scope": [
        "non-core_substituent",
        "linker"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve ATP-site head placement, the back-pocket trajectory, and DFG-out compatibility."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-Ar'",
          "to": "Ar-NH-CO-NH-Ar'"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_043",
      "strategy_name": "Extend a solvent-front methyl to ethyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "solvent_front_edit",
      "required_motif": [
        "solvent-front substituent on a fixed exit vector"
      ],
      "edit_instruction": "Replace methyl with ethyl at the existing solvent-front attachment.",
      "property_liability_or_mechanism": [
        "tune solvent-front contacts without disturbing the ATP-site core"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "A supported pose places the edited substituent at the solvent front without core clash."
      ],
      "preserve_constraints": [
        "Preserve the core attachment atom and solvent-front exit vector."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "methyl",
          "to": "ethyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_044",
      "strategy_name": "Shorten a solvent-front ethyl to methyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "solvent_front_edit",
      "required_motif": [
        "solvent-front substituent on a fixed exit vector"
      ],
      "edit_instruction": "Replace ethyl with methyl at the existing solvent-front attachment.",
      "property_liability_or_mechanism": [
        "tune solvent-front contacts without disturbing the ATP-site core"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "A supported pose places the edited substituent at the solvent front without core clash."
      ],
      "preserve_constraints": [
        "Preserve the core attachment atom and solvent-front exit vector."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "ethyl",
          "to": "methyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_045",
      "strategy_name": "Branch a solvent-front propyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "solvent_front_edit",
      "required_motif": [
        "solvent-front substituent on a fixed exit vector"
      ],
      "edit_instruction": "Replace n-propyl with isopropyl at the existing solvent-front attachment.",
      "property_liability_or_mechanism": [
        "tune solvent-front contacts without disturbing the ATP-site core"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "A supported pose places the edited substituent at the solvent front without core clash."
      ],
      "preserve_constraints": [
        "Preserve the core attachment atom and solvent-front exit vector."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "n-propyl",
          "to": "isopropyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_046",
      "strategy_name": "Replace solvent-front phenyl with pyridyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "solvent_front_edit",
      "required_motif": [
        "solvent-front substituent on a fixed exit vector"
      ],
      "edit_instruction": "Replace phenyl with pyridyl at the existing solvent-front attachment.",
      "property_liability_or_mechanism": [
        "tune solvent-front contacts without disturbing the ATP-site core"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "A supported pose places the edited substituent at the solvent front without core clash."
      ],
      "preserve_constraints": [
        "Preserve the core attachment atom and solvent-front exit vector."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "pyridyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_047",
      "strategy_name": "Install a dimethylaminomethyl solvent-front tail",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "solvent_front_edit",
      "required_motif": [
        "solvent-front substituent on a fixed exit vector"
      ],
      "edit_instruction": "Replace terminal-H with CH2N(CH3)2 at the existing solvent-front attachment.",
      "property_liability_or_mechanism": [
        "tune solvent-front contacts without disturbing the ATP-site core"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "A supported pose places the edited substituent at the solvent front without core clash."
      ],
      "preserve_constraints": [
        "Preserve the core attachment atom and solvent-front exit vector."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "terminal-H",
          "to": "CH2N(CH3)2"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_048",
      "strategy_name": "Remove a solvent-front piperidinyl group",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "solvent_front_edit",
      "required_motif": [
        "solvent-front substituent on a fixed exit vector"
      ],
      "edit_instruction": "Replace piperidinyl with H at the existing solvent-front attachment.",
      "property_liability_or_mechanism": [
        "tune solvent-front contacts without disturbing the ATP-site core"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "A supported pose places the edited substituent at the solvent front without core clash."
      ],
      "preserve_constraints": [
        "Preserve the core attachment atom and solvent-front exit vector."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperidinyl",
          "to": "H"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_049",
      "strategy_name": "Replace piperidine with morpholine at the solvent front",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "solvent_front_edit",
      "required_motif": [
        "solvent-front substituent on a fixed exit vector"
      ],
      "edit_instruction": "Replace piperidinyl with morpholinyl at the existing solvent-front attachment.",
      "property_liability_or_mechanism": [
        "tune solvent-front contacts without disturbing the ATP-site core"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "A supported pose places the edited substituent at the solvent front without core clash."
      ],
      "preserve_constraints": [
        "Preserve the core attachment atom and solvent-front exit vector."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperidinyl",
          "to": "morpholinyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_050",
      "strategy_name": "Install a hydrogen-bond donor",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "donor_installation",
      "required_motif": [
        "C-H at a structurally defined polar-contact site"
      ],
      "edit_instruction": "Add NH2 at the selected atom.",
      "property_liability_or_mechanism": [
        "edit directional polar recognition and desolvation balance"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "satisfy_hinge_interaction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C-H",
          "to": "C-NH2"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_051",
      "strategy_name": "Install a hydrogen-bond acceptor",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "acceptor_installation",
      "required_motif": [
        "ring C-H at a structurally defined polar-contact site"
      ],
      "edit_instruction": "Replace the selected ring CH with N.",
      "property_liability_or_mechanism": [
        "edit directional polar recognition and desolvation balance"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "satisfy_hinge_interaction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "ring C-H",
          "to": "ring N"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_052",
      "strategy_name": "Reposition a hydrogen-bond donor",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "donor_repositioning",
      "required_motif": [
        "4-amino heteroaryl at a structurally defined polar-contact site"
      ],
      "edit_instruction": "Move the same NH2 group to the named nonequivalent position.",
      "property_liability_or_mechanism": [
        "edit directional polar recognition and desolvation balance"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "satisfy_hinge_interaction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "4-amino heteroaryl",
          "to": "5-amino heteroaryl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_053",
      "strategy_name": "Reposition a hydrogen-bond acceptor",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "acceptor_repositioning",
      "required_motif": [
        "2-aza heteroaryl at a structurally defined polar-contact site"
      ],
      "edit_instruction": "Move the ring N to the named nonequivalent position.",
      "property_liability_or_mechanism": [
        "edit directional polar recognition and desolvation balance"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "satisfy_hinge_interaction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-aza heteroaryl",
          "to": "3-aza heteroaryl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_054",
      "strategy_name": "Delete a hydrogen-bond donor",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "donor_deletion",
      "required_motif": [
        "NH at a structurally defined polar-contact site"
      ],
      "edit_instruction": "Replace NH with CH at the mapped position.",
      "property_liability_or_mechanism": [
        "edit directional polar recognition and desolvation balance"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "NH",
          "to": "CH"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_055",
      "strategy_name": "Delete a hydrogen-bond acceptor",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "acceptor_deletion",
      "required_motif": [
        "ring N at a structurally defined polar-contact site"
      ],
      "edit_instruction": "Replace ring N with CH at the mapped position.",
      "property_liability_or_mechanism": [
        "edit directional polar recognition and desolvation balance"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "ring N",
          "to": "ring CH"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_056",
      "strategy_name": "Mask a primary-amine donor",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "donor_masking",
      "required_motif": [
        "NH2 at a structurally defined polar-contact site"
      ],
      "edit_instruction": "Dimethylate the attached primary amine.",
      "property_liability_or_mechanism": [
        "edit directional polar recognition and desolvation balance"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "NH2",
          "to": "N(CH3)2"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_057",
      "strategy_name": "Mask a pyridine acceptor by quaternization",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "acceptor_masking",
      "required_motif": [
        "pyridine N at a structurally defined polar-contact site"
      ],
      "edit_instruction": "N-methylate the selected pyridine nitrogen.",
      "property_liability_or_mechanism": [
        "edit directional polar recognition and desolvation balance"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "pyridine N",
          "to": "N-methylpyridinium"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_058",
      "strategy_name": "Replace an NH donor with OH",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "donor_bioisostere",
      "required_motif": [
        "NH at a structurally defined polar-contact site"
      ],
      "edit_instruction": "Replace the donor atom NH with OH where valence and attachment permit.",
      "property_liability_or_mechanism": [
        "edit directional polar recognition and desolvation balance"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "NH",
          "to": "OH"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_059",
      "strategy_name": "Replace a carbonyl acceptor with a ring-N acceptor",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "acceptor_bioisostere",
      "required_motif": [
        "amide C=O at a structurally defined polar-contact site"
      ],
      "edit_instruction": "Replace the local carbonyl-containing acceptor motif with a pyridyl N positioned to reproduce the acceptor vector.",
      "property_liability_or_mechanism": [
        "edit directional polar recognition and desolvation balance"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve core attachment atoms and nonedited exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "amide C=O",
          "to": "pyridyl N"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_060",
      "strategy_name": "Delete a buried unsatisfied ether oxygen",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "heteroatom_deletion",
      "required_motif": [
        "buried ether oxygen lacking any compensating hydrogen bond"
      ],
      "edit_instruction": "Replace the ether oxygen with methylene while preserving the two attachment atoms.",
      "property_liability_or_mechanism": [
        "reduce avoidable polar desolvation penalty"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A supported pose buries the ether oxygen without a satisfied polar interaction."
      ],
      "preserve_constraints": [
        "Preserve both neighboring attachment atoms and the linker trajectory."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-O-R'",
          "to": "R-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_061",
      "strategy_name": "Replace a buried unsatisfied ether oxygen with CF2",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "heteroatom_replacement",
      "required_motif": [
        "buried ether oxygen lacking a compensating interaction"
      ],
      "edit_instruction": "Replace O with CF2 while keeping both neighboring attachments fixed.",
      "property_liability_or_mechanism": [
        "remove hydrogen-bond acceptance while approximating local volume"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A supported pose buries the ether oxygen and can accommodate the larger CF2 unit."
      ],
      "preserve_constraints": [
        "Preserve both neighboring attachment atoms and relative linker vectors."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "lipophilicity_increase"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-O-R'",
          "to": "R-CF2-R'"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_062",
      "strategy_name": "Shorten a two-carbon linker by one methylene",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_shortening",
      "required_motif": [
        "-CH2-CH2- connecting two mapped pharmacophore elements"
      ],
      "edit_instruction": "Replace -CH2-CH2- with -CH2- between the same two attachment atoms.",
      "property_liability_or_mechanism": [
        "retune distance, torsion, or preorganization between pharmacophore elements"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A supported pose defines the two linker attachment atoms and desired bound geometry."
      ],
      "preserve_constraints": [
        "Preserve both linker attachment identities and their relative exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "-CH2-CH2-",
          "to": "-CH2-"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_063",
      "strategy_name": "Lengthen a methylene linker by one carbon",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_lengthening",
      "required_motif": [
        "-CH2- connecting two mapped pharmacophore elements"
      ],
      "edit_instruction": "Replace -CH2- with -CH2-CH2- between the same two attachment atoms.",
      "property_liability_or_mechanism": [
        "retune distance, torsion, or preorganization between pharmacophore elements"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A supported pose defines the two linker attachment atoms and desired bound geometry."
      ],
      "preserve_constraints": [
        "Preserve both linker attachment identities and their relative exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "-CH2-",
          "to": "-CH2-CH2-"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_064",
      "strategy_name": "Replace a linker methylene with oxygen",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_atom_replacement",
      "required_motif": [
        "-CH2- connecting two mapped pharmacophore elements"
      ],
      "edit_instruction": "Replace -CH2- with -O- between the same two attachment atoms.",
      "property_liability_or_mechanism": [
        "retune distance, torsion, or preorganization between pharmacophore elements"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A supported pose defines the two linker attachment atoms and desired bound geometry."
      ],
      "preserve_constraints": [
        "Preserve both linker attachment identities and their relative exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "-CH2-",
          "to": "-O-"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_065",
      "strategy_name": "Replace a saturated two-carbon linker with an alkene",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bond_order_editing",
      "required_motif": [
        "-CH2-CH2- connecting two mapped pharmacophore elements"
      ],
      "edit_instruction": "Replace -CH2-CH2- with -CH=CH- between the same two attachment atoms.",
      "property_liability_or_mechanism": [
        "retune distance, torsion, or preorganization between pharmacophore elements"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A supported pose defines the two linker attachment atoms and desired bound geometry."
      ],
      "preserve_constraints": [
        "Preserve both linker attachment identities and their relative exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "-CH2-CH2-",
          "to": "-CH=CH-"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_066",
      "strategy_name": "Cyclize an acyclic linker into a five-membered ring",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "linker_cyclization",
      "required_motif": [
        "acyclic three-atom linker connecting two mapped pharmacophore elements"
      ],
      "edit_instruction": "Replace acyclic three-atom linker with five-membered ring linker between the same two attachment atoms.",
      "property_liability_or_mechanism": [
        "retune distance, torsion, or preorganization between pharmacophore elements"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A supported pose defines the two linker attachment atoms and desired bound geometry."
      ],
      "preserve_constraints": [
        "Preserve both linker attachment identities and their relative exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "acyclic three-atom linker",
          "to": "five-membered ring linker"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_067",
      "strategy_name": "Replace a flexible ethylene segment with trans-cyclopropyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "conformational_restriction",
      "required_motif": [
        "-CH2-CH2- connecting two mapped pharmacophore elements"
      ],
      "edit_instruction": "Replace -CH2-CH2- with trans-cyclopropane-1,2-diyl between the same two attachment atoms.",
      "property_liability_or_mechanism": [
        "retune distance, torsion, or preorganization between pharmacophore elements"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A supported pose defines the two linker attachment atoms and desired bound geometry."
      ],
      "preserve_constraints": [
        "Preserve both linker attachment identities and their relative exit vectors."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "-CH2-CH2-",
          "to": "trans-cyclopropane-1,2-diyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_068",
      "strategy_name": "Invert an existing stereocenter",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "stereochemical_inversion",
      "required_motif": [
        "R-configured center near a bound-state conformational constraint"
      ],
      "edit_instruction": "Convert R-configured center to S-configured center while retaining the same pharmacophore attachments.",
      "property_liability_or_mechanism": [
        "favor a supported bound stereochemistry or reduce conformational entropy"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "A supported pose distinguishes the relevant three-dimensional orientation."
      ],
      "preserve_constraints": [
        "Preserve attachment identities and the stereochemical relationship required by the pose."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-configured center",
          "to": "S-configured center"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_069",
      "strategy_name": "Install a methyl-defined stereocenter",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "stereocenter_installation",
      "required_motif": [
        "CH2 near a bound-state conformational constraint"
      ],
      "edit_instruction": "Convert CH2 to CH(CH3) while retaining the same pharmacophore attachments.",
      "property_liability_or_mechanism": [
        "favor a supported bound stereochemistry or reduce conformational entropy"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "A supported pose distinguishes the relevant three-dimensional orientation."
      ],
      "preserve_constraints": [
        "Preserve attachment identities and the stereochemical relationship required by the pose."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "CH2",
          "to": "CH(CH3)"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_070",
      "strategy_name": "Rigidify a chiral side chain into a seven-membered ring",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "stereochemical_rigidification",
      "required_motif": [
        "acyclic chiral side chain near a bound-state conformational constraint"
      ],
      "edit_instruction": "Convert acyclic chiral side chain to seven-membered chiral ring while retaining the same pharmacophore attachments.",
      "property_liability_or_mechanism": [
        "favor a supported bound stereochemistry or reduce conformational entropy"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "A supported pose distinguishes the relevant three-dimensional orientation."
      ],
      "preserve_constraints": [
        "Preserve attachment identities and the stereochemical relationship required by the pose."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "acyclic chiral side chain",
          "to": "seven-membered chiral ring"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_071",
      "strategy_name": "Replace a fused imidazopyridazine with aminopyrimidine",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "whole_core_scaffold_replacement",
      "required_motif": [
        "fused imidazopyridazine hinge core attached to an ethynyl vector"
      ],
      "edit_instruction": "Replace the fused hinge core with an aminopyrimidine monocycle while retaining the ethynyl attachment and tail trajectory.",
      "property_liability_or_mechanism": [
        "reduce core complexity while preserving hinge and gatekeeper trajectories"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve the ethynyl attachment atom, tail exit vector, and ATP-site orientation."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "imidazopyridazine",
          "to": "aminopyrimidine"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_072",
      "strategy_name": "Install a ring nitrogen to engage an ordered water",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water_network_edit",
      "required_motif": [
        "ring C-H at a structurally defined hydration site"
      ],
      "edit_instruction": "Replace ring C-H with ring N at the same mapped site.",
      "property_liability_or_mechanism": [
        "retain or reorganize a supported water bridge"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "A supported structure identifies the relevant ordered water and edited ligand atom."
      ],
      "preserve_constraints": [
        "Preserve the surrounding pharmacophore and the water-network geometry being targeted."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "ring C-H",
          "to": "ring N"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_073",
      "strategy_name": "Reposition a ring nitrogen within a water network",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water_network_edit",
      "required_motif": [
        "2-aza ring N at a structurally defined hydration site"
      ],
      "edit_instruction": "Replace 2-aza ring N with 3-aza ring N at the same mapped site.",
      "property_liability_or_mechanism": [
        "retain or reorganize a supported water bridge"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "A supported structure identifies the relevant ordered water and edited ligand atom."
      ],
      "preserve_constraints": [
        "Preserve the surrounding pharmacophore and the water-network geometry being targeted."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-aza ring N",
          "to": "3-aza ring N"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_074",
      "strategy_name": "Replace a ring-N water acceptor with a carbonyl acceptor",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water_network_edit",
      "required_motif": [
        "ring N at a structurally defined hydration site"
      ],
      "edit_instruction": "Replace ring N with carbonyl O motif at the same mapped site.",
      "property_liability_or_mechanism": [
        "retain or reorganize a supported water bridge"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "A supported structure identifies the relevant ordered water and edited ligand atom."
      ],
      "preserve_constraints": [
        "Preserve the surrounding pharmacophore and the water-network geometry being targeted."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "ring N",
          "to": "carbonyl O motif"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_075",
      "strategy_name": "Delete a water-network ring acceptor to reorganize hydration",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water_network_edit",
      "required_motif": [
        "ring N at a structurally defined hydration site"
      ],
      "edit_instruction": "Replace ring N with ring CH at the same mapped site.",
      "property_liability_or_mechanism": [
        "retain or reorganize a supported water bridge"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "A supported structure identifies the relevant ordered water and edited ligand atom."
      ],
      "preserve_constraints": [
        "Preserve the surrounding pharmacophore and the water-network geometry being targeted."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "ring N",
          "to": "ring CH"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_076",
      "strategy_name": "Install methyl to displace an unfavorable water",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "water_network_edit",
      "required_motif": [
        "H at a structurally defined hydration site"
      ],
      "edit_instruction": "Replace H with methyl at the same mapped site.",
      "property_liability_or_mechanism": [
        "displace an energetically unfavorable bound water"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A structure and hydration analysis identify a displaceable high-energy water at the edited site."
      ],
      "preserve_constraints": [
        "Preserve the surrounding pharmacophore and avoid creating steric clash."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "H",
          "to": "methyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_077",
      "strategy_name": "Grow methyl to ethyl to displace an unfavorable water",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "water_network_edit",
      "required_motif": [
        "methyl at a structurally defined hydration site"
      ],
      "edit_instruction": "Replace methyl with ethyl at the same mapped site.",
      "property_liability_or_mechanism": [
        "displace an energetically unfavorable bound water"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A structure and hydration analysis identify a displaceable high-energy water at the edited site."
      ],
      "preserve_constraints": [
        "Preserve the surrounding pharmacophore and avoid creating steric clash."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "methyl",
          "to": "ethyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_078",
      "strategy_name": "Add a ring nitrogen to tune hinge-binder microstate",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "atom_replacement",
      "required_motif": [
        "heteroaryl C-H within a tautomeric hinge-binder microenvironment"
      ],
      "edit_instruction": "Replace heteroaryl C-H with heteroaryl N at the defined local site.",
      "property_liability_or_mechanism": [
        "shift the population of the binding-competent protonation or tautomer state"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "The hinge binder has competing protonation or tautomer states and a binding-competent microstate is structurally defined."
      ],
      "preserve_constraints": [
        "Preserve required hinge donor/acceptor geometry and core exit vectors."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "heteroaryl C-H",
          "to": "heteroaryl N"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_079",
      "strategy_name": "Monomethylate an exocyclic amino group to tune microstate",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "donor_edit",
      "required_motif": [
        "NH2 within a tautomeric hinge-binder microenvironment"
      ],
      "edit_instruction": "Replace NH2 with NHCH3 at the defined local site.",
      "property_liability_or_mechanism": [
        "shift the population of the binding-competent protonation or tautomer state"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "The hinge binder has competing protonation or tautomer states and a binding-competent microstate is structurally defined."
      ],
      "preserve_constraints": [
        "Preserve required hinge donor/acceptor geometry and core exit vectors."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "NH2",
          "to": "NHCH3"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_080",
      "strategy_name": "Replace an amide with an amidine to shift protonation",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "acceptor_edit",
      "required_motif": [
        "amide within a tautomeric hinge-binder microenvironment"
      ],
      "edit_instruction": "Replace amide with amidine at the defined local site.",
      "property_liability_or_mechanism": [
        "shift the population of the binding-competent protonation or tautomer state"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "The hinge binder has competing protonation or tautomer states and a binding-competent microstate is structurally defined."
      ],
      "preserve_constraints": [
        "Preserve required hinge donor/acceptor geometry and core exit vectors."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "amide",
          "to": "amidine"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_081",
      "strategy_name": "Install fluorine adjacent to the hinge binder",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "electronic_substitution",
      "required_motif": [
        "H within a tautomeric hinge-binder microenvironment"
      ],
      "edit_instruction": "Replace H with F at the defined local site.",
      "property_liability_or_mechanism": [
        "shift the population of the binding-competent protonation or tautomer state"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "The hinge binder has competing protonation or tautomer states and a binding-competent microstate is structurally defined."
      ],
      "preserve_constraints": [
        "Preserve required hinge donor/acceptor geometry and core exit vectors."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "H",
          "to": "F"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_082",
      "strategy_name": "Relocate a C4 substituent to C5",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "exit_vector_relocation",
      "required_motif": [
        "2-aminopyrimidine hinge core bearing one movable substituent"
      ],
      "edit_instruction": "Move the existing substituent according to C4-R, C5-H -> C4-H, C5-R, keeping its identity unchanged.",
      "property_liability_or_mechanism": [
        "sample nonequivalent pocket trajectories without changing the hinge motif"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve the 2-aminopyrimidine hinge motif, substituent identity, and all other attachments."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "binding_mode_flip"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C4-R, C5-H",
          "to": "C4-H, C5-R"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_083",
      "strategy_name": "Relocate a C4 substituent to C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "exit_vector_relocation",
      "required_motif": [
        "2-aminopyrimidine hinge core bearing one movable substituent"
      ],
      "edit_instruction": "Move the existing substituent according to C4-R, C6-H -> C4-H, C6-R, keeping its identity unchanged.",
      "property_liability_or_mechanism": [
        "sample nonequivalent pocket trajectories without changing the hinge motif"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve the 2-aminopyrimidine hinge motif, substituent identity, and all other attachments."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "binding_mode_flip"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C4-R, C6-H",
          "to": "C4-H, C6-R"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_084",
      "strategy_name": "Relocate a C5 substituent to C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "exit_vector_relocation",
      "required_motif": [
        "2-aminopyrimidine hinge core bearing one movable substituent"
      ],
      "edit_instruction": "Move the existing substituent according to C5-R, C6-H -> C5-H, C6-R, keeping its identity unchanged.",
      "property_liability_or_mechanism": [
        "sample nonequivalent pocket trajectories without changing the hinge motif"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve the 2-aminopyrimidine hinge motif, substituent identity, and all other attachments."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "binding_mode_flip"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C5-R, C6-H",
          "to": "C5-H, C6-R"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_085",
      "strategy_name": "Install a new substituent at C4",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_installation",
      "required_motif": [
        "2-aminopyrimidine hinge core with the named position unsubstituted"
      ],
      "edit_instruction": "Install the chosen pocket-directed substituent only at C4.",
      "property_liability_or_mechanism": [
        "probe a new exit vector while retaining the hinge motif"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve the 2-aminopyrimidine hinge motif and all pre-existing attachments."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C4-H",
          "to": "C4-R"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_086",
      "strategy_name": "Install a new substituent at C5",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_installation",
      "required_motif": [
        "2-aminopyrimidine hinge core with the named position unsubstituted"
      ],
      "edit_instruction": "Install the chosen pocket-directed substituent only at C5.",
      "property_liability_or_mechanism": [
        "probe a new exit vector while retaining the hinge motif"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve the 2-aminopyrimidine hinge motif and all pre-existing attachments."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C5-H",
          "to": "C5-R"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_087",
      "strategy_name": "Install a new substituent at C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_installation",
      "required_motif": [
        "2-aminopyrimidine hinge core with the named position unsubstituted"
      ],
      "edit_instruction": "Install the chosen pocket-directed substituent only at C6.",
      "property_liability_or_mechanism": [
        "probe a new exit vector while retaining the hinge motif"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve the 2-aminopyrimidine hinge motif and all pre-existing attachments."
      ],
      "expected_directional_changes": [
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C6-H",
          "to": "C6-R"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_088",
      "strategy_name": "Annulate a monocyclic hinge core into a fused bicyclic core",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "core_ring_annulation",
      "required_motif": [
        "monocyclic aminopyridine hinge core with mapped exits"
      ],
      "edit_instruction": "Annulate an imidazole ring onto the aminopyridine while remapping the same hinge and exit vectors.",
      "property_liability_or_mechanism": [
        "rigidify the hinge core and alter vector geometry"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "Experimental or strongly supported pose identifies the edited atom at the kinase hinge."
      ],
      "preserve_constraints": [
        "Preserve hinge-contact atoms and map each pre-existing external attachment to the fused core."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "aminopyridine",
          "to": "imidazopyridine"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_089",
      "strategy_name": "Fuse a phenyl and cyclopentyl pocket motif into indane",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_fusion",
      "required_motif": [
        "adjacent phenyl and cyclopentyl pocket elements with compatible attachment geometry"
      ],
      "edit_instruction": "Replace the linked phenyl-cyclopentyl motif with an indanyl fused system preserving external attachments.",
      "property_liability_or_mechanism": [
        "reduce torsional freedom and reshape hydrophobic occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve external attachment identities and the pocket-facing vector."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "phenyl-cyclopentyl",
          "to": "indanyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_090",
      "strategy_name": "Contract a six-membered pocket ring to five members",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_contraction",
      "required_motif": [
        "cyclohexenyl pocket ring with two mapped external attachments"
      ],
      "edit_instruction": "Remove one ring methylene to form cyclopentenyl while preserving mapped attachment identities.",
      "property_liability_or_mechanism": [
        "change ring size, shape, and exit-vector separation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the two external attachment identities and intended pocket trajectory."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "strain_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "cyclohexenyl",
          "to": "cyclopentenyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_091",
      "strategy_name": "Expand a five-membered pocket ring to six members",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_expansion",
      "required_motif": [
        "cyclopentenyl pocket ring with two mapped external attachments"
      ],
      "edit_instruction": "Insert one ring methylene to form cyclohexenyl while preserving mapped attachment identities.",
      "property_liability_or_mechanism": [
        "change ring size, shape, and exit-vector separation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "A supported pose places the edited group in the named pocket with measurable free volume."
      ],
      "preserve_constraints": [
        "Preserve the two external attachment identities and intended pocket trajectory."
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "cyclopentenyl",
          "to": "cyclohexenyl"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_092",
      "strategy_name": "Replace a methylene gatekeeper linker with ethynyl",
      "strategy_tier": "special_case",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "alkyne_linker_replacement",
      "required_motif": [
        "diaryl linker traversing a sterically restricted gatekeeper region"
      ],
      "edit_instruction": "Replace the linking CH2 unit with C≡C while preserving both aryl attachment atoms.",
      "property_liability_or_mechanism": [
        "create a narrow linear trajectory past a bulky gatekeeper"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A supported pose defines the two linker attachment atoms and desired bound geometry."
      ],
      "preserve_constraints": [
        "Preserve both aryl attachment identities and the downstream back-pocket trajectory."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode",
        "improve_pocket_occupancy"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "metabolic_instability"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-CH2-Ar'",
          "to": "Ar-C≡C-Ar'"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_093",
      "strategy_name": "Reverse a type-II amide linker",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "amide_orientation_reversal",
      "required_motif": [
        "type-II aryl amide with fixed ATP-site and back-pocket attachments"
      ],
      "edit_instruction": "Reverse the amide orientation without changing the two aryl attachment identities.",
      "property_liability_or_mechanism": [
        "reorient donor and acceptor vectors toward DFG-out polar contacts"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A supported pose defines the two linker attachment atoms and desired bound geometry."
      ],
      "preserve_constraints": [
        "Preserve ATP-site head placement, both linker attachments, and DFG-out trajectory."
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode",
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CO-NH-Ar'",
          "to": "Ar-NH-CO-Ar'"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_094",
      "strategy_name": "Install an ortho ring nitrogen to create pseudo-cyclization",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "intramolecular_hydrogen_bond_preorganization",
      "required_motif": [
        "phenyl adjacent to a linker NH in a geometry capable of a six-membered intramolecular hydrogen bond"
      ],
      "edit_instruction": "Replace the ortho phenyl CH with ring N to enable an intramolecular N···H-N contact in the binding-competent conformation.",
      "property_liability_or_mechanism": [
        "preorganize the ligand through an intramolecular hydrogen bond"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "A supported conformation places the new ring N within intramolecular hydrogen-bond distance of the linker NH."
      ],
      "preserve_constraints": [
        "Preserve the hinge motif, linker attachment, and pocket-facing exit vector."
      ],
      "expected_directional_changes": [
        "increase_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "microstate_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "ortho-unsubstituted phenyl-NH linker",
          "to": "2-pyridyl-NH linker"
        }
      ]
    },
    {
      "strategy_id": "TK_INHIB_095",
      "strategy_name": "Install an acrylamide warhead on a solvent-front aniline",
      "strategy_tier": "special_case",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "covalent_warhead_installation",
      "required_motif": [
        "solvent-front aniline NH2 positioned toward a noncatalytic cysteine"
      ],
      "edit_instruction": "Acylate the aniline with acryloyl to place an acrylamide electrophile toward the mapped cysteine.",
      "property_liability_or_mechanism": [
        "enable covalent bond formation after reversible recognition"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "A co-structure or validated model places the acrylamide beta-carbon within productive geometry of the target cysteine."
      ],
      "preserve_constraints": [
        "Preserve reversible ATP-site recognition and avoid moving the core pose."
      ],
      "expected_directional_changes": [
        "decrease_biochemical_IC50"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "reactivity_risk"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-NH2",
          "to": "Ar-NH-CO-CH=CH2"
        }
      ]
    }
  ]
}
```