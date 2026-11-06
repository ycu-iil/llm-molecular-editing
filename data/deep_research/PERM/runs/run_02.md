## 1. Compact research and operation audit

search_scope: precision mode; three-pass English-language literature search covering Caco-2/Papp, passive transcellular permeability, ionization, exposed polarity/EPSA, bioisosteres, IMHB/conformation, size/shape, lipophilicity balance, efflux, and assay confounding; primary articles, matched-pair/property studies, and reviews.  
sources: sources_included=22; sources_used_directly=22; full_primary_results_examined=1; review_depth={full-text examined:1, abstract/figure examined:21, metadata screened:0, secondary citation only:0}.  
operations: seed_parents_accounted=21/21; regression_anchors_accounted=29/29; prompt_seed_children_audited=101; discovered_operations_audited=21; explicit_seed_alternatives_registered=yes; resolved_no_atomic_child_directives=[PERM-OPEN-001, PERM-OPEN-002, PERM-OPEN-003, PERM-OPEN-004, PERM-OPEN-005, PERM-OPEN-006]; all_prompt_seed_targeted_searches_completed=yes.  
retained: higher_level_ids=[CACO2_PERM_001, CACO2_PERM_002, CACO2_PERM_003, CACO2_PERM_004, CACO2_PERM_005, CACO2_PERM_006, CACO2_PERM_007, CACO2_PERM_008, CACO2_PERM_009, CACO2_PERM_010, CACO2_PERM_011, CACO2_PERM_012, CACO2_PERM_013, CACO2_PERM_014, CACO2_PERM_015]; retained_higher_level=15; concrete_retained=119; concrete_retained_by_evidence_basis={direct_Caco2:0, permeability_proxy:14, physicochemical_rationale:30, medicinal_chemistry_heuristic:38, mechanistic_hypothesis:37}.  
disposition: concrete_candidates_examined=122; exact_operational_duplicates_merged=3; excluded_chemically_invalid=0; excluded_mechanistically_indefensible=0; excluded_evidence_unverified=0; excluded_out_of_scope=0.  
higher_level_without_concrete: 0; final_expansion_new_operations: 0.  
candidate_equation: 122 = 119 + 3 + 0 + 0 + 0 + 0.  
source_reconciliation: sources_included=22; sources_used_directly=22; evidence-table row count=22; supported_strategy_id union count=134; frozen_strategy_id count=134; unsupported_frozen_strategy_ids=[]; unknown_supported_strategy_ids=[]; JSON_strategy_ids=frozen_strategy_ids=yes; duplicate_final_operation_signatures=[].  
source_exclusion_audit: blocked_sources=10; overlaps_detected=0; blocked_sources_used=0  
untracked_screening: early discovery-result identification, nonincluded metadata screening, and citation-chain triage were not prospectively tracked; no reconstructed counts reported.  
search_limitations: exact-operation evidence is sparse for many edits, so lower-confidence cards remain family/mechanism-grounded; heterogeneous Caco-2 conditions prevent direct_AtoB upgrading; PAMPA/EPSA/other-cell evidence stays proxy; uptake/paracellular/formulation/oral-only/prodrug advice is not treated as a general molecular-permeability strategy.

| operation_id | atomic_operation | disposition | final_ref |
| ------------ | ---------------- | ----------- | --------- |
| PERM-SEED-01.01 | aliphatic alcohol C-OH -> C-H; hydroxyl deletion | retained_strategy_id | CACO2_PERM_016 |
| PERM-SEED-01.02 | aliphatic alcohol C-OH -> C-F; hydroxyl-to-fluorine replacement | retained_strategy_id | CACO2_PERM_017 |
| PERM-SEED-01.03 | aliphatic alcohol C-OH -> C-OR (R=C1-C2 alkyl); O-alkyl masking | retained_strategy_id | CACO2_PERM_018 |
| PERM-SEED-02.01 | phenol Ar-OH -> Ar-H; phenolic hydroxyl deletion | retained_strategy_id | CACO2_PERM_019 |
| PERM-SEED-02.02 | phenol Ar-OH -> Ar-F; phenolic hydroxyl-to-fluorine replacement | retained_strategy_id | CACO2_PERM_020 |
| PERM-SEED-02.03 | phenol Ar-OH -> Ar-OR (R=C1-C2 alkyl); O-alkyl masking | retained_strategy_id | CACO2_PERM_021 |
| PERM-SEED-02.04 | hydroxyphenyl ring -> pyridyl ring with ring N at the phenolic-polarity vector; whole-ring bioisosteric replacement | retained_strategy_id | CACO2_PERM_022 |
| PERM-SEED-02.05 | hydroxyphenyl ring -> 2-aminopyridinyl ring preserving donor exit vector; whole-ring bioisosteric replacement | retained_strategy_id | CACO2_PERM_023 |
| PERM-SEED-02.06 | hydroxyphenyl ring -> 2-aminopyrimidinyl ring preserving donor exit vector; whole-ring bioisosteric replacement | retained_strategy_id | CACO2_PERM_024 |
| PERM-SEED-03.01 | secondary amide C(O)NH -> tertiary N-alkyl amide C(O)N(R); N-alkylation | retained_strategy_id | CACO2_PERM_025 |
| PERM-SEED-03.02 | secondary amide R-C(O)-NH-R' -> ester R-C(O)-O-R'; amide-to-ester replacement | retained_strategy_id | CACO2_PERM_026 |
| PERM-SEED-03.03 | secondary amide R-C(O)-NH-R' -> carbamate R-O-C(O)-NH-R'; amide-to-carbamate replacement | retained_strategy_id | CACO2_PERM_027 |
| PERM-SEED-03.04 | secondary amide linkage -> 1,2,4-oxadiazole ring preserving two terminal attachments; amide bioisosteric replacement | retained_strategy_id | CACO2_PERM_028 |
| PERM-SEED-03.05 | secondary amide R-C(O)-NH-R' -> alpha-trifluoromethylamine R-CH(CF3)-NH-R'; amide bioisosteric replacement | retained_strategy_id | CACO2_PERM_029 |
| PERM-SEED-04.01 | secondary cyclic amine N-H -> N-C1-C2 alkyl cyclic amine; N-alkylation | retained_strategy_id | CACO2_PERM_030 |
| PERM-SEED-04.02 | secondary acyclic amine N-H -> N-C1-C2 alkyl amine; N-alkylation | retained_strategy_id | CACO2_PERM_031 |
| PERM-SEED-05.01 | piperidine ring CH2 opposite N -> N; piperidine-to-piperazine ring atom replacement | retained_strategy_id | CACO2_PERM_032 |
| PERM-SEED-05.02 | piperazine ring N opposite retained N -> CH2; piperazine-to-piperidine ring atom replacement | retained_strategy_id | CACO2_PERM_033 |
| PERM-SEED-05.03 | piperidine ring CH2 opposite N -> O; piperidine-to-morpholine ring atom replacement | retained_strategy_id | CACO2_PERM_034 |
| PERM-SEED-05.04 | morpholine ring O -> CH2; morpholine-to-piperidine ring atom replacement | retained_strategy_id | CACO2_PERM_035 |
| PERM-SEED-05.05 | piperazine ring N opposite retained N -> O; piperazine-to-morpholine ring atom replacement | retained_strategy_id | CACO2_PERM_036 |
| PERM-SEED-05.06 | morpholine ring O -> N-H; morpholine-to-piperazine ring atom replacement | retained_strategy_id | CACO2_PERM_037 |
| PERM-SEED-05.07 | morpholine ring oxygen opposite N -> 4,4-difluoropiperidine ring with the same N and external attachments; ring-oxygen-to-difluoromethylene replacement | retained_strategy_id | CACO2_PERM_038 |
| PERM-SEED-06.01 | secondary sulfonamide SO2NH -> N-alkyl sulfonamide SO2N(R); N-alkylation | retained_strategy_id | CACO2_PERM_039 |
| PERM-SEED-06.02 | sulfonamide R-SO2-NH-R' -> sulfone R-SO2-R'; sulfonamide-to-sulfone replacement | retained_strategy_id | CACO2_PERM_040 |
| PERM-SEED-06.03 | N-methyl sulfonamide R-SO2-NHMe -> methyl sulfone R-SO2-Me; N-to-carbon replacement | retained_strategy_id | CACO2_PERM_041 |
| PERM-SEED-06.04 | sulfonamide R-SO2-NH-R' -> amide R-C(O)-NH-R'; sulfonamide-to-amide replacement | retained_strategy_id | CACO2_PERM_042 |
| PERM-SEED-07.01 | urea NH site -> N-C1-C2 alkyl urea; N-alkylation | retained_strategy_id | CACO2_PERM_043 |
| PERM-SEED-07.02 | thiourea NH site -> N-C1-C2 alkyl thiourea; N-alkylation | retained_strategy_id | CACO2_PERM_044 |
| PERM-SEED-07.03 | 1,3-disubstituted urea R-NH-C(O)-NH-R' -> amide R-C(O)-NH-R'; urea-to-amide replacement | retained_strategy_id | CACO2_PERM_045 |
| PERM-SEED-07.04 | 1,3-disubstituted urea R-NH-C(O)-NH-R' -> carbamate R-O-C(O)-NH-R'; urea-to-carbamate replacement | retained_strategy_id | CACO2_PERM_046 |
| PERM-SEED-07.05 | 1,3-disubstituted thiourea R-NH-C(S)-NH-R' -> amide R-C(O)-NH-R'; thiourea-to-amide replacement | retained_strategy_id | CACO2_PERM_047 |
| PERM-SEED-07.06 | 1,3-disubstituted thiourea R-NH-C(S)-NH-R' -> carbamate R-O-C(O)-NH-R'; thiourea-to-carbamate replacement | retained_strategy_id | CACO2_PERM_048 |
| PERM-SEED-08.01 | acyclic ether C-O-C -> C-CH2-C; ether oxygen-to-methylene replacement | retained_strategy_id | CACO2_PERM_049 |
| PERM-SEED-08.02 | acyclic ether C-O-C -> C-CF2-C; ether oxygen-to-difluoromethylene replacement | retained_strategy_id | CACO2_PERM_050 |
| PERM-SEED-08.03 | acyclic ether C-O-C -> C-S-C; ether oxygen-to-sulfur replacement | retained_strategy_id | CACO2_PERM_051 |
| PERM-SEED-08.04 | two-carbon ether linker C-O-C -> direct C-C bond; ether-oxygen deletion with flank reconnection | retained_strategy_id | CACO2_PERM_052 |
| PERM-SEED-08.05 | nonessential ether-containing spacer -> direct bond between conserved flanks; complete spacer deletion | retained_strategy_id | CACO2_PERM_053 |
| PERM-SEED-09.01 | one carboxylic acid in a polycarboxylic scaffold -> H at that substituent site; redundant acid deletion | retained_strategy_id | CACO2_PERM_054 |
| PERM-SEED-09.02 | alpha-methylene carboxylic acid R-CH2-CO2H -> alpha,alpha-dimethyl acid R-C(Me)2-CO2H; alpha substitution | retained_strategy_id | CACO2_PERM_055 |
| PERM-SEED-09.03 | carboxylic acid R-CO2H -> primary amide R-CONH2; neutral bioisosteric replacement | retained_strategy_id | CACO2_PERM_056 |
| PERM-SEED-09.04 | carboxylic acid R-CO2H -> 5-R-1,3,4-oxadiazol-2(3H)-one; acidic bioisosteric replacement | retained_strategy_id | CACO2_PERM_057 |
| PERM-SEED-09.05 | carboxylic acid -> 2,4-oxazolidinedione attached through C5; acidic bioisosteric replacement | retained_strategy_id | CACO2_PERM_058 |
| PERM-SEED-09.06 | carboxylic acid R-CO2H -> 1H-tetrazol-5-yl; acidic bioisosteric replacement | retained_strategy_id | CACO2_PERM_059 |
| PERM-SEED-10.01 | amidine R-C(=NH)NH2 -> primary amine R-CH2-NH2; basicity-lowering functional-group replacement | retained_strategy_id | CACO2_PERM_060 |
| PERM-SEED-10.02 | amidine R-C(=NH)NH2 -> amide R-CONH2; neutral bioisosteric replacement | retained_strategy_id | CACO2_PERM_061 |
| PERM-SEED-10.03 | guanidine R-NH-C(=NH)NH2 -> amine R-NH2; basicity-and-polarity-lowering replacement | retained_strategy_id | CACO2_PERM_062 |
| PERM-SEED-10.04 | guanidine R-NH-C(=NH)NH2 -> urea R-NH-C(O)NH2; neutralization-oriented bioisosteric replacement | retained_strategy_id | CACO2_PERM_063 |
| PERM-SEED-11.01 | zwitterionic carboxylic acid center R-CO2H -> amide R-CONH2; anionic-center neutralization | retained_strategy_id | CACO2_PERM_064 |
| PERM-SEED-11.02 | zwitterionic protonatable N-H amine -> N-acyl amide; cationic-center masking | retained_strategy_id | CACO2_PERM_065 |
| PERM-SEED-11.03 | quaternary ammonium N(R)4+ -> tertiary amine N(R)3; N-dealkylative permanent-cation removal | retained_strategy_id | CACO2_PERM_066 |
| PERM-SEED-11.04 | permanent sulfonate R-SO3- -> sulfonamide R-SO2NH2; permanent-anion neutralization | retained_strategy_id | CACO2_PERM_067 |
| PERM-SEED-12.01 | flexible alkyl linker -(CH2)n- -> -(CH2)n-1- with fixed terminal attachments; one-carbon linker shortening | retained_strategy_id | CACO2_PERM_068 |
| PERM-SEED-12.02 | nonbinding linker atom X between two conserved flanks -> direct flank-flank bond; single linker-atom deletion | retained_strategy_id | CACO2_PERM_069 |
| PERM-SEED-12.03 | rotatable linker C-C single bond -> C=C double bond with fixed terminal attachments; bond-order rigidification | retained_strategy_id | CACO2_PERM_070 |
| PERM-SEED-12.04 | flexible acyclic linker between two fixed terminal attachment atoms -> 3-6-membered carbocycle connecting the same terminal attachment atoms; linker cyclization | retained_strategy_id | CACO2_PERM_071 |
| PERM-SEED-12.05 | two adjacent nonfused rings -> fused bicyclic ring system retaining external attachment identities; ring fusion | retained_strategy_id | CACO2_PERM_072 |
| PERM-SEED-12.06 | flexible saturated ring with two fixed external attachments -> methylene-bridged bicyclic ring retaining the same attachment atoms; bridge installation for conformational restriction | retained_strategy_id | CACO2_PERM_073 |
| PERM-SEED-12.07 | nonessential multiatom spacer between two pharmacophore elements -> direct bond; spacer deletion | retained_strategy_id | CACO2_PERM_074 |
| PERM-SEED-13.01 | N,N-diethylamino substituent at a fixed pharmacophore attachment -> morpholin-4-yl substituent at the same pharmacophore attachment; amine-class replacement | retained_strategy_id | CACO2_PERM_075 |
| PERM-SEED-13.02 | amine-adjacent carbon-bound H -> F; proximal electron-withdrawing fluorination | retained_strategy_id | CACO2_PERM_076 |
| PERM-SEED-13.03 | beta-methylene next to a basic amine -> ether oxygen; carbon-to-heteroatom basicity attenuation | retained_strategy_id | CACO2_PERM_077 |
| PERM-SEED-13.04 | piperidine ring CH2 opposite N -> O; piperidine-to-morpholine ring atom replacement | exact_duplicate_of | CACO2_PERM_034 |
| PERM-SEED-13.05 | piperidine ring -> pyridine ring preserving the N attachment position and external vectors; saturated-to-aromatic N-heterocycle replacement | retained_strategy_id | CACO2_PERM_078 |
| PERM-SEED-14.01 | aryl H adjacent to a carboxylic acid -> F; local electronic acid-pKa tuning | retained_strategy_id | CACO2_PERM_079 |
| PERM-SEED-14.02 | phenyl carboxylic-acid ring CH at a fixed position -> N; heteroatom editing for acid-pKa tuning | retained_strategy_id | CACO2_PERM_080 |
| PERM-SEED-14.03 | carboxylic acid R-CO2H -> 1H-tetrazol-5-yl; acidic bioisosteric replacement | exact_duplicate_of | CACO2_PERM_059 |
| PERM-SEED-15.01 | C-H near an existing H-bond acceptor -> C-NH2 at a geometry supporting IMHB; amino-donor installation | retained_strategy_id | CACO2_PERM_081 |
| PERM-SEED-15.02 | C-H near an existing H-bond acceptor -> C-OH at a geometry supporting IMHB; hydroxy-donor installation | retained_strategy_id | CACO2_PERM_082 |
| PERM-SEED-15.03 | aryl CH near an existing H-bond donor -> ring N at a geometry supporting IMHB; azaaryl-acceptor installation | retained_strategy_id | CACO2_PERM_083 |
| PERM-SEED-15.04 | aryl C-H geometrically proximal to an existing H-bond donor -> aryl C-COCH3 at the same site and geometry; acetyl acceptor installation | retained_strategy_id | CACO2_PERM_084 |
| PERM-SEED-15.05 | aryl NH2 donor at one defined ring position -> same aryl NH2 donor at one adjacent nonequivalent ring position; donor relocation for IMHB | retained_strategy_id | CACO2_PERM_085 |
| PERM-SEED-15.06 | aryl carbonyl acceptor at one defined ring position -> same aryl carbonyl acceptor at one adjacent nonequivalent ring position; acceptor relocation for IMHB | retained_strategy_id | CACO2_PERM_086 |
| PERM-SEED-15.07 | IMHB-capable donor-acceptor pair separated by a flexible linker -> one-atom-shorter linker favoring a closed geometry; linker editing | retained_strategy_id | CACO2_PERM_087 |
| PERM-SEED-15.08 | IMHB-capable flexible donor-acceptor ring topology -> methylene-bridged donor-acceptor ring system retaining the donor, acceptor, and external attachments; bridge installation favoring the folded IMHB state | retained_strategy_id | CACO2_PERM_088 |
| PERM-SEED-16.01 | nonessential peripheral substituent -> H; substituent trimming | retained_strategy_id | CACO2_PERM_089 |
| PERM-SEED-16.02 | single nonpharmacophoric scaffold methylene between two conserved scaffold atoms -> direct bond between those two conserved scaffold atoms; scaffold-atom deletion | retained_strategy_id | CACO2_PERM_090 |
| PERM-SEED-16.03 | saturated n-membered ring -> saturated (n-1)-membered ring retaining two external attachments; ring contraction | retained_strategy_id | CACO2_PERM_091 |
| PERM-SEED-16.04 | one defined stereocenter configuration -> opposite configuration with unchanged connectivity; stereochemical inversion | retained_strategy_id | CACO2_PERM_092 |
| PERM-SEED-16.05 | phenyl ring with mapped external attachment positions -> cyclohex-1-enyl ring preserving the mapped attachment positions; partial saturation | retained_strategy_id | CACO2_PERM_093 |
| PERM-SEED-16.06 | flexible acyclic linker between two fixed terminal attachment atoms -> 3-6-membered carbocycle connecting the same terminal attachment atoms; linker cyclization | exact_duplicate_of | CACO2_PERM_071 |
| PERM-SEED-17.01 | C-H at a noncore substituent site -> C-CH3; bounded methyl installation | retained_strategy_id | CACO2_PERM_094 |
| PERM-SEED-17.02 | nonessential alkyl substituent -> H; hydrophobe deletion | retained_strategy_id | CACO2_PERM_095 |
| PERM-SEED-17.03 | ethyl substituent -> methyl substituent at the same attachment atom; hydrophobe contraction | retained_strategy_id | CACO2_PERM_096 |
| PERM-SEED-17.04 | isopropyl substituent -> cyclopropyl substituent at the same attachment atom; hydrophobe replacement | retained_strategy_id | CACO2_PERM_097 |
| PERM-SEED-17.05 | aryl C-H at a nonpolar site -> aryl C-F; halogen installation | retained_strategy_id | CACO2_PERM_098 |
| PERM-SEED-17.06 | aryl C-F at a nonpolar site -> aryl C-H; halogen deletion | retained_strategy_id | CACO2_PERM_099 |
| PERM-SEED-17.07 | aryl C-Cl -> aryl C-F at the same position; halogen replacement | retained_strategy_id | CACO2_PERM_100 |
| PERM-SEED-18.01 | aryl CH geometrically proximal to an existing aryl NH donor -> ring N; proximal azaaryl acceptor installation | retained_strategy_id | CACO2_PERM_101 |
| PERM-SEED-18.02 | azaaryl ring N at one nonequivalent position -> same ring N at another nonequivalent position; acceptor relocation for IMHB | retained_strategy_id | CACO2_PERM_102 |
| PERM-SEED-18.03 | aminophenol ring -> aminopyridyl ring with phenolic OH deleted and ring N installed while preserving the NH donor and external attachments; whole-ring replacement | retained_strategy_id | CACO2_PERM_103 |
| PERM-SEED-19.01 | internal alkyl CH2 -> CF2 with unchanged carbon skeleton and attachments; skeleton-preserving difluorination | retained_strategy_id | CACO2_PERM_104 |
| PERM-SEED-19.02 | ethyl substituent -CH2CH3 -> 1,1-difluoroethyl -CF2CH3; skeleton-preserving difluorination | retained_strategy_id | CACO2_PERM_105 |
| PERM-SEED-19.03 | selected carbon-bound H substituent site -> C-CF2H; difluoromethyl installation | retained_strategy_id | CACO2_PERM_106 |
| PERM-SEED-19.04 | selected carbon-bound H substituent site -> C-CF3; trifluoromethyl installation | retained_strategy_id | CACO2_PERM_107 |
| PERM-SEED-19.05 | methyl substituent -CH3 -> trifluoromethyl -CF3 at the same carbon skeleton site; methyl fluorination | retained_strategy_id | CACO2_PERM_108 |
| PERM-SEED-19.06 | isopropyl substituent -CH(CH3)2 -> 1,1-difluoroethyl -CF2CH3; skeleton-changing whole-substituent replacement | retained_strategy_id | CACO2_PERM_109 |
| PERM-SEED-20.01 | aryl H adjacent to a basic nitrogen motif -> F; local electronic fluorination | retained_strategy_id | CACO2_PERM_110 |
| PERM-SEED-20.02 | aryl H adjacent to an acidic motif -> F; local electronic fluorination | retained_strategy_id | CACO2_PERM_111 |
| PERM-SEED-20.03 | aryl H adjacent to a strongly polar neutral motif -> F; local hydrogen-bond-strength and electronic tuning | retained_strategy_id | CACO2_PERM_112 |
| PERM-SEED-21.01 | urea R-NH-C(O)-NH-R' -> N-cyanoguanidine R-NH-C(=N-CN)-NH-R' with both terminal attachments preserved; noncyclic isosteric replacement | retained_strategy_id | CACO2_PERM_113 |
| PERM-DISC-001 | phenol Ar-OH -> aryl-CF2H at the phenolic substituent position; phenol-to-difluoromethyl bioisosteric replacement | retained_strategy_id | CACO2_PERM_114 |
| PERM-DISC-002 | amine-adjacent methylene C-CH2-N -> C-CF2-N; local difluoromethylene replacement | retained_strategy_id | CACO2_PERM_115 |
| PERM-DISC-003 | aryl ortho-H beside an existing aryl NH donor -> F; local fluorination next to donor | retained_strategy_id | CACO2_PERM_116 |
| PERM-DISC-004 | aryl methoxy Ar-OCH3 -> aryl difluoromethoxy Ar-OCF2H; methoxy fluorination | retained_strategy_id | CACO2_PERM_117 |
| PERM-DISC-005 | aryl methyl sulfone Ar-SO2CH3 -> aryl difluoromethyl sulfone Ar-SO2CF2H; methyl-sulfone fluorination | retained_strategy_id | CACO2_PERM_118 |
| PERM-DISC-006 | monosubstituted phenyl ring -> 2-pyrimidinyl ring preserving external attachment; whole-ring aza replacement | retained_strategy_id | CACO2_PERM_119 |
| PERM-DISC-007 | monosubstituted phenyl ring -> 3-pyridazinyl ring preserving external attachment; whole-ring aza replacement | retained_strategy_id | CACO2_PERM_120 |
| PERM-DISC-008 | monosubstituted phenyl ortho-CH -> N; phenyl-to-2-pyridyl CH-to-N insertion | retained_strategy_id | CACO2_PERM_121 |
| PERM-DISC-009 | monosubstituted phenyl meta-CH -> N; phenyl-to-3-pyridyl CH-to-N insertion | retained_strategy_id | CACO2_PERM_122 |
| PERM-DISC-010 | monosubstituted phenyl para-CH -> N; phenyl-to-4-pyridyl CH-to-N insertion | retained_strategy_id | CACO2_PERM_123 |
| PERM-DISC-011 | 2-pyridyl ring N -> CH; 2-pyridyl-to-phenyl N-to-CH deletion | retained_strategy_id | CACO2_PERM_124 |
| PERM-DISC-012 | 3-pyridyl ring N -> CH; 3-pyridyl-to-phenyl N-to-CH deletion | retained_strategy_id | CACO2_PERM_125 |
| PERM-DISC-013 | 4-pyridyl ring N -> CH; 4-pyridyl-to-phenyl N-to-CH deletion | retained_strategy_id | CACO2_PERM_126 |
| PERM-DISC-014 | 2-pyridyl ring N -> 3-pyridyl ring N with fixed external attachment; ring-N relocation | retained_strategy_id | CACO2_PERM_127 |
| PERM-DISC-015 | 2-pyridyl ring N -> 4-pyridyl ring N with fixed external attachment; ring-N relocation | retained_strategy_id | CACO2_PERM_128 |
| PERM-DISC-016 | 3-pyridyl ring N -> 4-pyridyl ring N with fixed external attachment; ring-N relocation | retained_strategy_id | CACO2_PERM_129 |
| PERM-DISC-017 | primary amine C-NH2 -> C-H; primary-amine deletion | retained_strategy_id | CACO2_PERM_130 |
| PERM-DISC-018 | nitrile C-CN -> C-Cl at the same substituent site; nitrile-to-chloride replacement | retained_strategy_id | CACO2_PERM_131 |
| PERM-DISC-019 | primary amine C-NH2 -> C-OH; amine-to-alcohol replacement | retained_strategy_id | CACO2_PERM_132 |
| PERM-DISC-020 | carbon-bound bromide C-Br -> C-Cl at the same site; halogen replacement | retained_strategy_id | CACO2_PERM_133 |
| PERM-DISC-021 | isopropyl substituent -> tert-butyl substituent at the same attachment atom; hydrophobe expansion | retained_strategy_id | CACO2_PERM_134 |

## 2. Compact evidence

| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | ---------------------- | ------------ | ---------------------- | ---------- |
| S01 | [S01] Wang D et al. “ADMET evaluation in drug discovery: 21. Application and industrial validation of machine learning algorithms for Caco-2 permeability prediction.” *Journal of Cheminformatics*. 2025. DOI: 10.1186/s13321-025-00947-z. citeturn22view0turn24view0 | primary article; mixed-source Caco-2 logPapp MMP analysis; donor/amine, hydrocarbon, aromatic-N, size and several exact aggregate transformations | full-text examined | CACO2_PERM_002, CACO2_PERM_004, CACO2_PERM_011, CACO2_PERM_030, CACO2_PERM_031, CACO2_PERM_052, CACO2_PERM_053, CACO2_PERM_056, CACO2_PERM_068, CACO2_PERM_069, CACO2_PERM_074, CACO2_PERM_089, CACO2_PERM_090, CACO2_PERM_091, CACO2_PERM_094, CACO2_PERM_095, CACO2_PERM_096, CACO2_PERM_097, CACO2_PERM_100, CACO2_PERM_119, CACO2_PERM_120, CACO2_PERM_121, CACO2_PERM_122, CACO2_PERM_123, CACO2_PERM_124, CACO2_PERM_125, CACO2_PERM_126, CACO2_PERM_127, CACO2_PERM_128, CACO2_PERM_129, CACO2_PERM_130, CACO2_PERM_131, CACO2_PERM_132, CACO2_PERM_133, CACO2_PERM_134 | Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2. |
| S02 | [S02] Ecker AK et al. “Bioisostere Effects on the EPSA of Common Permeability-Limiting Groups.” *ACS Medicinal Chemistry Letters*. 2022. DOI: 10.1021/acsmedchemlett.2c00114. citeturn15search12turn18search2 | primary article; experimental EPSA exposed-polarity proxy; matched amide, phenol, and carboxylic-acid transformations | abstract/figure examined | CACO2_PERM_003, CACO2_PERM_008, CACO2_PERM_020, CACO2_PERM_022, CACO2_PERM_023, CACO2_PERM_024, CACO2_PERM_025, CACO2_PERM_026, CACO2_PERM_027, CACO2_PERM_028, CACO2_PERM_029, CACO2_PERM_054, CACO2_PERM_055, CACO2_PERM_103, CACO2_PERM_114 | Accessible abstract/figure/result excerpts only; EPSA is a permeability-relevant exposed-polarity proxy, not Caco-2 A-to-B. |
| S03 | [S03] Kenny PW. “Hydrogen Bond Donors in Drug Design.” *Journal of Medicinal Chemistry*. 2022. DOI: 10.1021/acs.jmedchem.2c01147. citeturn19search1 | review/perspective; medicinal-chemistry HBD matched-pair principles including donor masking by N-alkylation | abstract/figure examined | CACO2_PERM_001, CACO2_PERM_016, CACO2_PERM_018, CACO2_PERM_019, CACO2_PERM_021, CACO2_PERM_039, CACO2_PERM_043, CACO2_PERM_044 | Abstract/figure only; bounded HBD-family support, not operation-specific Caco-2 evidence. |
| S04 | [S04] Morgenthaler M et al. “Predicting and Tuning Physicochemical Properties in Lead Optimization: Amine Basicities.” *ChemMedChem*. 2007;2:1100-1115. DOI: 10.1002/cmdc.200700059. citeturn25search1turn25search5 | review/analysis; established amine-basicity tuning by heteroatom, ring-class, and electronic changes | abstract/figure examined | CACO2_PERM_005, CACO2_PERM_032, CACO2_PERM_033, CACO2_PERM_034, CACO2_PERM_035, CACO2_PERM_036, CACO2_PERM_037, CACO2_PERM_075, CACO2_PERM_077, CACO2_PERM_078 | Abstract/result excerpts only; supports pKa physicochemistry rather than direct permeability matched pairs. |
| S05 | [S05] Gillis EP et al. “Applications of Fluorine in Medicinal Chemistry.” *Journal of Medicinal Chemistry*. 2015;58:8315-8359. DOI: 10.1021/acs.jmedchem.5b00258. citeturn25search3 | review; fluorination effects on pKa, conformation, lipophilicity, and membrane-permeability-relevant physicochemistry | abstract/figure examined | CACO2_PERM_017, CACO2_PERM_038, CACO2_PERM_050, CACO2_PERM_098, CACO2_PERM_099, CACO2_PERM_104, CACO2_PERM_105, CACO2_PERM_106, CACO2_PERM_107, CACO2_PERM_108, CACO2_PERM_109, CACO2_PERM_117, CACO2_PERM_118 | Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations. |
| S06 | [S06] Shah P, Westwell AD. “The role of fluorine in medicinal chemistry.” *Journal of Enzyme Inhibition and Medicinal Chemistry*. 2007. DOI: 10.1080/14756360701425014. citeturn25search2 | review; fluorine-induced basicity attenuation and membrane-permeation rationale | abstract/figure examined | CACO2_PERM_076, CACO2_PERM_079, CACO2_PERM_110, CACO2_PERM_111, CACO2_PERM_115 | Abstract only; local pKa mechanism is supported, but exact site-specific Caco-2 effects are context dependent. |
| S07 | [S07] “Modulation of the H-Bond Basicity of Functional Groups by α-Fluorine-Containing Moieties.” *Journal of Medicinal Chemistry*. 2021. DOI: 10.1021/acs.jmedchem.0c01868. citeturn5search7 | primary physicochemical study; α-fluorination changes hydrogen-bond basicity of bounded functional-group families | abstract/figure examined | CACO2_PERM_112, CACO2_PERM_116 | Abstract/result excerpt only; physicochemical support, not cellular-permeability measurement. |
| S08 | [S08] Charifson PS, Walters WP. “Acidic and Basic Drugs in Medicinal Chemistry: A Perspective.” *Journal of Medicinal Chemistry*. 2014;57:9701-9717. DOI: 10.1021/jm501000a. citeturn26search1 | perspective/review; ionization, acid/base pKa, and charge-state design principles | abstract/figure examined | CACO2_PERM_006, CACO2_PERM_007, CACO2_PERM_064, CACO2_PERM_065, CACO2_PERM_066, CACO2_PERM_067, CACO2_PERM_080 | Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes. |
| S09 | [S09] Lassalas P et al. “Structure Property Relationships of Carboxylic Acid Isosteres.” *Journal of Medicinal Chemistry*. 2016. DOI: 10.1021/acs.jmedchem.5b01963. citeturn15search5 | primary structure-property study; experimental PAMPA and physicochemical behavior of acidic isosteres | abstract/figure examined | CACO2_PERM_057, CACO2_PERM_058 | Abstract/result excerpt only; PAMPA is a passive-permeability proxy and does not capture Caco-2 transporters. |
| S10 | [S10] Bredael K et al. “Carboxylic Acid Bioisosteres in Medicinal Chemistry: Synthesis and Properties.” *Journal of Chemistry*. 2022. DOI: 10.1155/2022/2164558. citeturn27search11 | review; carboxylic-acid bioisostere pKa, lipophilicity, and permeability trade-offs including tetrazoles | abstract/figure examined | CACO2_PERM_059 | Abstract/figure only; family-level physicochemical support, with permeability dependent on residual ionization and lipophilicity. |
| S11 | [S11] Giordanetto F et al. “Intramolecular Hydrogen Bond Expectations in Medicinal Chemistry.” *ACS Medicinal Chemistry Letters*. 2017. DOI: 10.1021/acsmedchemlett.7b00002. citeturn19search5 | matched-pair/structural analysis; defined donor/acceptor edits that create or remove IMHB opportunity | abstract/figure examined | CACO2_PERM_081, CACO2_PERM_082, CACO2_PERM_083, CACO2_PERM_084, CACO2_PERM_085, CACO2_PERM_086, CACO2_PERM_101, CACO2_PERM_102 | Abstract/figure only; supports IMHB-capable transformation families and geometry, not guaranteed permeability gain. |
| S12 | [S12] Caron G, Kihlberg J, Ermondi G. “Intramolecular hydrogen bonding: An opportunity for improved design in medicinal chemistry.” *Medicinal Research Reviews*. 2019. DOI: 10.1002/med.21562. citeturn0search6 | review; IMHB, desolvation, and permeability mechanism including conformational shielding | abstract/figure examined | CACO2_PERM_087 | Abstract only; mechanistic/family support rather than exact-operation evidence. |
| S13 | [S13] Over B et al. “Impact of Stereospecific Intramolecular Hydrogen Bonding on Cell Permeability and Physicochemical Properties.” *Journal of Medicinal Chemistry*. 2014. DOI: 10.1021/jm500059t. citeturn0search0 | primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding | abstract/figure examined | CACO2_PERM_009, CACO2_PERM_088, CACO2_PERM_092 | Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures. |
| S14 | [S14] Tyagi M et al. “What Is in a Structure? Cell Permeability and Solubility of Series of Macrocycles and Linear Matched Pairs.” *Journal of Medicinal Chemistry*. 2026;69:15702-15730. DOI: 10.1021/acs.jmedchem.6c00830. citeturn21search4turn21search7 | primary article; permeability, solubility, and conformational analysis showing dynamic structure/intramolecular interactions can dominate permeability | abstract/figure examined | CACO2_PERM_010, CACO2_PERM_013, CACO2_PERM_093 | Abstract/figure only; much of the study is macrocycle/bRo5, so only transferable conformational/shape principles and linear matched-pair context are used. |
| S15 | [S15] Fredlund L et al. “In Vitro Intrinsic Permeability: A Transporter-Independent Measure of Caco-2 Cell Permeability in Drug Design and Development.” *Molecular Pharmaceutics*. 2017. DOI: 10.1021/acs.molpharmaceut.6b01059. citeturn21search1turn21search8 | primary methods article; transporter-inhibited Caco-2 framework separating passive intrinsic permeability from transporter-confounded apparent permeability | abstract/figure examined | CACO2_PERM_014 | Abstract only; supports endpoint interpretation and the passive-permeability design principle, not a specific molecular matched pair. |
| S16 | [S16] Meanwell NA. “The Influence of Bioisosteres in Drug Design.” Bibliographic details and DOI: needs verification. citeturn27search1turn29search3 | review; bounded medicinal-chemistry bioisosteres including ether oxygen-to-methylene and guanidine/amidine replacement families | abstract/figure examined | CACO2_PERM_040, CACO2_PERM_041, CACO2_PERM_042, CACO2_PERM_049, CACO2_PERM_060, CACO2_PERM_061, CACO2_PERM_062, CACO2_PERM_063 | Accessible review excerpts only; family-level heuristic/mechanistic support, not exact Caco-2 evidence; bibliographic metadata require verification. |
| S17 | [S17] Ronchetti R et al. “Recent advances in urea- and thiourea-containing compounds: focus on innovative approaches in medicinal chemistry and organic synthesis.” *RSC Medicinal Chemistry*. 2021. DOI: 10.1039/D1MD00058F. citeturn27search7 | review; bounded urea/thiourea bioisosteric replacement families | abstract/figure examined | CACO2_PERM_045, CACO2_PERM_046, CACO2_PERM_047, CACO2_PERM_048 | Abstract only; medicinal-chemistry family support, not permeability-specific matched-pair evidence. |
| S18 | [S18] Dunkern T et al. IMPDH-inhibitor medicinal-chemistry study; title details: needs verification. *Journal of Enzyme Inhibition and Medicinal Chemistry*. DOI: 10.3109/14756366.2013.793184. citeturn15search23 | primary medicinal-chemistry series; urea replacement identified N-cyanoguanidine as a defined alternative | abstract/figure examined | CACO2_PERM_113 | Accessible result excerpt only; supports the exact replacement as medicinal-chemistry precedent, not a permeability endpoint; title details require verification. |
| S19 | [S19] Pedro de Sena MP et al. “The Use of Conformational Restriction in Medicinal Chemistry.” 2019. Journal/DOI: needs verification. citeturn27search10turn27search3 | review; bond-order, cyclization, fusion, and ring-based conformational-restriction principles | abstract/figure examined | CACO2_PERM_012, CACO2_PERM_070, CACO2_PERM_071, CACO2_PERM_072, CACO2_PERM_073 | Abstract only; general medicinal-chemistry heuristic rather than operation-specific permeability evidence; bibliographic details require verification. |
| S20 | [S20] Tang K et al. “Harnessing the cyclization strategy for new drug discovery.” 2022. Journal/DOI: needs verification. citeturn28search15 | review; small-molecule cyclization as a defined conformational-restriction operation | abstract/figure examined | CACO2_PERM_071 | Abstract only; supports cyclization as medicinal-chemistry practice, not a universal permeability increase; bibliographic details require verification. |
| S21 | [S21] “Turning the Sulfur Dial: Systematic Thioether Exploration in Medicinal Chemistry.” *Journal of Medicinal Chemistry*. 2026. DOI: 10.1021/acs.jmedchem.6c01226. citeturn7search13 | medicinal-chemistry analysis; sulfur substitution alters lipophilicity and permeability-relevant behavior | abstract/figure examined | CACO2_PERM_051 | Abstract/result excerpt only; family-level support for O-to-S exploration, with oxidation/metabolic liabilities and no exact Caco-2 matched pair used. |
| S22 | [S22] Desai PV et al. “How hydrogen bonds impact P-glycoprotein transport and permeability.” *Bioorganic & Medicinal Chemistry Letters*. 2012. DOI: needs verification. citeturn19search12 | medicinal-chemistry analysis; hydrogen bonding, P-glycoprotein transport, and permeability | abstract/figure examined | CACO2_PERM_015 | Abstract only; transporter-specific mechanism, not a general passive-permeability rule; DOI requires verification. |

direct_Caco2: 0; no strategy met the primary-result verification criteria.

## 3. Final machine-readable JSON strategy library

```json
{
  "target_property": "Caco2_AtoB_apparent_permeability",
  "library_name": "Caco2_AtoB_apparent_permeability_strategy_library",
  "library_version": "draft_v0.3",
  "description": "LLM-ready molecular transformation strategy library for improving Caco-2 apical-to-basolateral apparent permeability of small molecules in hit-to-lead and lead optimization.",
  "strategies": [
    {
      "strategy_id": "CACO2_PERM_001",
      "strategy_name": "Reduce exposed hydrogen-bond donation",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "donor_removal_or_masking",
      "required_motif": [
        "solvent-exposed hydrogen-bond donor not essential for binding"
      ],
      "edit_instruction": "Remove or mask one exposed donor while preserving the local pharmacophore.",
      "property_liability_or_mechanism": [
        "exposed HBD increases hydration and membrane-entry desolvation cost"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "the donor is not a required target interaction"
      ],
      "preserve_constraints": [
        "retain attachment vector and potency-driving contacts"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "reduce_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-OH",
          "to": "R-CH3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_002",
      "strategy_name": "Reduce exposed hydrogen-bond acceptance",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "acceptor_deletion_or_replacement",
      "required_motif": [
        "solvent-exposed HBA not essential for binding"
      ],
      "edit_instruction": "Delete or replace one exposed acceptor with a less polar bounded isostere.",
      "property_liability_or_mechanism": [
        "exposed HBA increases hydration and polar surface"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the acceptor is dispensable and charge state remains acceptable"
      ],
      "preserve_constraints": [
        "retain terminal attachment identities and binding vectors"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "reduce_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-O-R'",
          "to": "R-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_003",
      "strategy_name": "Reduce exposed polar surface with matched bioisosteres",
      "strategy_tier": "core",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "exposed_polarity_bioisosterism",
      "required_motif": [
        "permeability-limiting amide, phenol, or carboxylic-acid motif"
      ],
      "edit_instruction": "Replace the polar motif with an experimentally lower-exposed-polarity isostere while preserving required vectors.",
      "property_liability_or_mechanism": [
        "high exposed polar surface increases desolvation penalty"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the replacement preserves the required interaction pattern"
      ],
      "preserve_constraints": [
        "preserve terminal attachments and essential polar geometry"
      ],
      "expected_directional_changes": [
        "decrease_exposed_polar_surface"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(O)-NH-R'",
          "to": "R-C(O)-O-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_004",
      "strategy_name": "Search the polarity-lipophilicity permeability optimum",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "bounded_hydrophobe_tuning",
      "required_motif": [
        "nonessential substituent site permitting a small hydrophobe edit"
      ],
      "edit_instruction": "Make one bounded hydrophobe edit and compare permeability with solubility and logD rather than maximizing lipophilicity.",
      "property_liability_or_mechanism": [
        "Caco-2 Papp reflects a balance of lipophilicity, ionization, polarity, size, and aqueous behavior"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "a local series can bracket lower and higher hydrophobicity"
      ],
      "preserve_constraints": [
        "keep core connectivity and binding vectors fixed"
      ],
      "expected_directional_changes": [
        "tune_logD",
        "search_permeability_solubility_optimum"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-H",
          "to": "Ar-CH3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_005",
      "strategy_name": "Increase neutral fraction by attenuating excessive basic pKa",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "basic_pKa_attenuation",
      "required_motif": [
        "strongly basic amine implicated in low passive permeability"
      ],
      "edit_instruction": "Lower amine basicity with a defined ring, heteroatom, aromaticity, or proximal-electronic edit.",
      "property_liability_or_mechanism": [
        "lower basic pKa can increase neutral fraction available for transcellular diffusion"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "near-complete protonation is not required for target binding"
      ],
      "preserve_constraints": [
        "preserve the pharmacophoric nitrogen position when required"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "increase_neutral_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperidine",
          "to": "morpholine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_006",
      "strategy_name": "Tune acidic-group ionization without assuming neutralization is beneficial",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "acidic_pKa_or_isostere_tuning",
      "required_motif": [
        "acidic group required or tolerated by the pharmacophore"
      ],
      "edit_instruction": "Tune the acidic group with local electronics or a defined acidic isostere and preserve the intended charge state.",
      "property_liability_or_mechanism": [
        "acid ionization alters neutral fraction, hydration, and transporter recognition"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the acidic function cannot simply be deleted"
      ],
      "preserve_constraints": [
        "preserve acidic pharmacophore position and intended charge function"
      ],
      "expected_directional_changes": [
        "tune_acidic_pKa",
        "tune_neutral_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CO2H",
          "to": "Ar-tetrazol-5-yl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_007",
      "strategy_name": "Remove permanent charge or zwitterionic character when pharmacology permits",
      "strategy_tier": "special_case",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "charge_center_neutralization",
      "required_motif": [
        "permanently charged or zwitterionic motif not essential for target binding"
      ],
      "edit_instruction": "Neutralize one defined charge center by a chemically valid dealkylation, masking, or functional-group replacement.",
      "property_liability_or_mechanism": [
        "persistent ionic hydration strongly penalizes passive transcellular diffusion"
      ],
      "allowed_modification_scope": [
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "the charge center is not required for potency, localization, or uptake"
      ],
      "preserve_constraints": [
        "avoid creating a new permanent charge"
      ],
      "expected_directional_changes": [
        "reduce_formal_charge",
        "increase_neutral_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R4N+",
          "to": "R3N"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_008",
      "strategy_name": "Reduce desolvation penalty by local polarity shielding",
      "strategy_tier": "core",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "polarity_shielding",
      "required_motif": [
        "polar group whose exposed-state hydration is not required for recognition"
      ],
      "edit_instruction": "Reduce solvent exposure by a local bioisostere or intramolecular interaction without simply maximizing hydrophobicity.",
      "property_liability_or_mechanism": [
        "membrane entry requires desolvation and exposed polarity can dominate the penalty"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "a shielded conformation remains compatible with target binding"
      ],
      "preserve_constraints": [
        "preserve essential polar interactions in the bound state"
      ],
      "expected_directional_changes": [
        "reduce_exposed_polarity",
        "reduce_desolvation_penalty"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "secondary amide",
          "to": "N-methyl amide"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_009",
      "strategy_name": "Enable intramolecular hydrogen-bond shielding",
      "strategy_tier": "core",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "intramolecular_hydrogen_bond_enablement",
      "required_motif": [
        "donor-acceptor topology capable of a low-strain intramolecular hydrogen bond"
      ],
      "edit_instruction": "Install, relocate, or conformationally align one complementary donor or acceptor to favor a folded shielded state.",
      "property_liability_or_mechanism": [
        "IMHB can hide polar atoms from solvent and reduce desolvation cost"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "a geometrically credible closed state exists"
      ],
      "preserve_constraints": [
        "retain external attachments and required target interactions"
      ],
      "expected_directional_changes": [
        "increase_intramolecular_Hbond_probability",
        "reduce_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "o-CH-aryl-NH-R",
          "to": "o-N-aryl-NH-R"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_010",
      "strategy_name": "Promote conformational polarity shielding",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "conformational_polarity_control",
      "required_motif": [
        "flexible polar scaffold capable of exposed and shielded conformations"
      ],
      "edit_instruction": "Bias solution conformations toward transiently shielded polar states while retaining access to the bioactive geometry.",
      "property_liability_or_mechanism": [
        "dynamic exposed polarity can decouple permeability from static TPSA"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a plausible folded state is accessible"
      ],
      "preserve_constraints": [
        "do not lock exclusively into a nonbinding conformation"
      ],
      "expected_directional_changes": [
        "reduce_dynamically_exposed_polarity",
        "reduce_conformational_entropy"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "flexible donor-acceptor linker",
          "to": "cyclized folded analogue"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_011",
      "strategy_name": "Trim nonessential molecular size",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "molecular_size_reduction",
      "required_motif": [
        "nonbinding atom, spacer, or substituent outside the minimal pharmacophore"
      ],
      "edit_instruction": "Delete the smallest nonessential structural element while preserving required vectors.",
      "property_liability_or_mechanism": [
        "molecular size can magnify polarity and diffusion liabilities"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "SAR or structure identifies expendable atoms"
      ],
      "preserve_constraints": [
        "preserve pharmacophore spacing within tolerated geometry"
      ],
      "expected_directional_changes": [
        "decrease_molecular_size",
        "decrease_molecular_weight"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-CH2-R'",
          "to": "R-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_012",
      "strategy_name": "Reduce conformational flexibility",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "conformational_restriction",
      "required_motif": [
        "flexible linker or side chain with nonessential rotatable bonds"
      ],
      "edit_instruction": "Remove one rotatable degree of freedom while preserving endpoint vectors.",
      "property_liability_or_mechanism": [
        "restriction can favor permeability-compatible conformations and lower conformational cost"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the target-bound geometry tolerates the restriction"
      ],
      "preserve_constraints": [
        "preserve terminal attachment identities and relative exit vectors"
      ],
      "expected_directional_changes": [
        "reduce_rotatable_bonds"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-CH2-R'",
          "to": "R-CH=CH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_013",
      "strategy_name": "Alter three-dimensional shape to change polar-group exposure",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "shape_editing",
      "required_motif": [
        "shape-tunable ring or stereocenter with preserved pharmacophoric attachments"
      ],
      "edit_instruction": "Change one shape variable at a time to alter polar-group exposure without moving required attachments.",
      "property_liability_or_mechanism": [
        "3D shape reorganizes intramolecular interactions and solvent exposure"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "target geometry has demonstrable shape tolerance"
      ],
      "preserve_constraints": [
        "preserve external attachment identities and regiochemistry"
      ],
      "expected_directional_changes": [
        "alter_three_dimensional_shape"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl ring",
          "to": "cyclohex-1-enyl ring"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_014",
      "strategy_name": "Favor intrinsic passive transcellular permeability",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "passive_permeability_design",
      "required_motif": [
        "small molecule with evidence that low intrinsic passive flux limits Caco-2 A-to-B Papp"
      ],
      "edit_instruction": "Apply a defined charge, polarity, size, or conformational edit that lowers membrane-entry cost.",
      "property_liability_or_mechanism": [
        "intrinsic transcellular permeability is distinct from transporter-confounded apparent Caco-2 flux"
      ],
      "allowed_modification_scope": [
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "passive permeability remains limiting after solubility, recovery, and efflux are considered"
      ],
      "preserve_constraints": [
        "avoid creating a new solubility bottleneck"
      ],
      "expected_directional_changes": [
        "increase_intrinsic_passive_permeability"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "strongly basic piperidine",
          "to": "less basic morpholine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_015",
      "strategy_name": "Reduce efflux liability by editing a defined polar recognition feature",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "efflux_recognition_feature_editing",
      "required_motif": [
        "defined polar recognition feature in a confirmed efflux-substrate series"
      ],
      "edit_instruction": "Mask one verified recognition feature while preserving passive-permeability drivers.",
      "property_liability_or_mechanism": [
        "efflux can lower apparent A-to-B Papp independently of intrinsic diffusion"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "bidirectional or inhibitor data demonstrate transporter-mediated asymmetry"
      ],
      "preserve_constraints": [
        "preserve target pharmacophore and independently monitor passive permeability"
      ],
      "expected_directional_changes": [
        "reduce_efflux_susceptibility"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-C(O)-NH-R'",
          "to": "R-C(O)-N(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_016",
      "strategy_name": "aliphatic alcohol C-OH -> C-H; hydroxyl deletion",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "deletion",
      "required_motif": [
        "aliphatic alcohol C-OH"
      ],
      "edit_instruction": "Replace the selected aliphatic C-OH with C-H.",
      "property_liability_or_mechanism": [
        "removes an exposed HBD/HBA and lowers desolvation cost"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the hydroxyl is nonbinding and not needed for solubility"
      ],
      "preserve_constraints": [
        "retain carbon skeleton and stereochemistry at unaffected centers"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "reduce_HBA_count"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH(OH)-R'",
          "to": "R-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_017",
      "strategy_name": "aliphatic alcohol C-OH -> C-F; hydroxyl-to-fluorine replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "atom_replacement",
      "required_motif": [
        "aliphatic alcohol C-OH"
      ],
      "edit_instruction": "Replace the hydroxyl substituent with fluorine at the same carbon.",
      "property_liability_or_mechanism": [
        "removes HBD character while retaining a compact electronegative substituent"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the OH donor is dispensable and local stereochemistry can be preserved"
      ],
      "preserve_constraints": [
        "retain carbon skeleton and mapped attachment"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "change_local_electronics"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH(OH)-R'",
          "to": "R-CH(F)-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_018",
      "strategy_name": "aliphatic alcohol C-OH -> C-OR (R=C1-C2 alkyl); O-alkyl masking",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "masking",
      "required_motif": [
        "aliphatic alcohol C-OH"
      ],
      "edit_instruction": "O-alkylate the selected alcohol with a C1-C2 alkyl group.",
      "property_liability_or_mechanism": [
        "removes HBD character while retaining the ether oxygen"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "steric growth at oxygen is tolerated"
      ],
      "preserve_constraints": [
        "retain the alcohol-bearing carbon and its attachments"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-OH",
          "to": "R-CH2-OCH3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_019",
      "strategy_name": "phenol Ar-OH -> Ar-H; phenolic hydroxyl deletion",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "deletion",
      "required_motif": [
        "phenol Ar-OH"
      ],
      "edit_instruction": "Replace the phenolic OH with hydrogen.",
      "property_liability_or_mechanism": [
        "removes an exposed donor and acceptor"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "phenolic hydrogen bonding is not required for potency"
      ],
      "preserve_constraints": [
        "retain aromatic attachment pattern"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "reduce_HBA_count"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-OH",
          "to": "Ar-H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_020",
      "strategy_name": "phenol Ar-OH -> Ar-F; phenolic hydroxyl-to-fluorine replacement",
      "strategy_tier": "core",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "atom_replacement",
      "required_motif": [
        "phenol Ar-OH"
      ],
      "edit_instruction": "Replace phenolic OH with fluorine at the same aromatic carbon.",
      "property_liability_or_mechanism": [
        "removes HBD character and sharply changes exposed polarity while retaining a small substituent"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the OH is not an indispensable binding donor"
      ],
      "preserve_constraints": [
        "retain ring substitution pattern"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "reduce_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-OH",
          "to": "Ar-F"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_021",
      "strategy_name": "phenol Ar-OH -> Ar-OR (R=C1-C2 alkyl); O-alkyl masking",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "masking",
      "required_motif": [
        "phenol Ar-OH"
      ],
      "edit_instruction": "O-alkylate the phenol with a C1-C2 alkyl group.",
      "property_liability_or_mechanism": [
        "removes phenolic HBD character"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the additional steric volume is tolerated"
      ],
      "preserve_constraints": [
        "retain aromatic substitution pattern"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-OH",
          "to": "Ar-OCH3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_022",
      "strategy_name": "hydroxyphenyl ring -> pyridyl ring with ring N at the phenolic-polarity vector; whole-ring bioisosteric replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "whole_ring_replacement",
      "required_motif": [
        "hydroxyphenyl ring with fixed external attachments"
      ],
      "edit_instruction": "Replace the hydroxyphenyl ring by a pyridyl ring positioning N at the former phenolic polarity vector.",
      "property_liability_or_mechanism": [
        "converts a donor-containing phenol into an acceptor-only azaaryl polarity pattern"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "external attachment mapping is unique"
      ],
      "preserve_constraints": [
        "preserve external attachment identities and vectors"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "redistribute_HBA_vector"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "hydroxyphenyl",
          "to": "pyridyl with N at the mapped OH polarity vector"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_023",
      "strategy_name": "hydroxyphenyl ring -> 2-aminopyridinyl ring preserving donor exit vector; whole-ring bioisosteric replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "whole_ring_replacement",
      "required_motif": [
        "hydroxyphenyl ring with a donor pharmacophore vector"
      ],
      "edit_instruction": "Replace the ring with 2-aminopyridinyl while preserving the donor and external vectors.",
      "property_liability_or_mechanism": [
        "reorganizes donor/acceptor topology and exposed polarity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the 2-amino donor can replace the phenolic donor function"
      ],
      "preserve_constraints": [
        "preserve external attachments and donor exit vector"
      ],
      "expected_directional_changes": [
        "redistribute_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "hydroxyphenyl",
          "to": "2-aminopyridinyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_024",
      "strategy_name": "hydroxyphenyl ring -> 2-aminopyrimidinyl ring preserving donor exit vector; whole-ring bioisosteric replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "whole_ring_replacement",
      "required_motif": [
        "hydroxyphenyl ring with a donor pharmacophore vector"
      ],
      "edit_instruction": "Replace the ring with 2-aminopyrimidinyl while preserving donor and external vectors.",
      "property_liability_or_mechanism": [
        "reorganizes donor/acceptor topology and local electronics"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the more heteroatom-rich ring does not introduce excessive exposed polarity"
      ],
      "preserve_constraints": [
        "preserve external attachments and donor exit vector"
      ],
      "expected_directional_changes": [
        "redistribute_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "hydroxyphenyl",
          "to": "2-aminopyrimidinyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_025",
      "strategy_name": "secondary amide C(O)NH -> tertiary N-alkyl amide C(O)N(R); N-alkylation",
      "strategy_tier": "core",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "N_alkylation",
      "required_motif": [
        "secondary amide C(O)NH"
      ],
      "edit_instruction": "N-alkylate the amide with a small C1-C2 alkyl group.",
      "property_liability_or_mechanism": [
        "removes an amide donor and can lower exposed polarity"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "amide NH is not a required target donor"
      ],
      "preserve_constraints": [
        "retain carbonyl position and terminal attachments"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "reduce_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "conformational_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-C(O)-NH-R'",
          "to": "R-C(O)-N(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_026",
      "strategy_name": "secondary amide R-C(O)-NH-R' -> ester R-C(O)-O-R'; amide-to-ester replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "secondary amide R-C(O)-NH-R'"
      ],
      "edit_instruction": "Replace the amide NH by oxygen to form the corresponding ester.",
      "property_liability_or_mechanism": [
        "removes HBD character and can reduce exposed polar surface"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "amide donor recognition is dispensable"
      ],
      "preserve_constraints": [
        "preserve both terminal attachments"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "reduce_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "hydrolytic_instability",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-C(O)-NH-R'",
          "to": "R-C(O)-O-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_027",
      "strategy_name": "secondary amide R-C(O)-NH-R' -> carbamate R-O-C(O)-NH-R'; amide-to-carbamate replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "secondary amide R-C(O)-NH-R'"
      ],
      "edit_instruction": "Replace the carbon-side amide attachment with oxygen to form the mapped carbamate.",
      "property_liability_or_mechanism": [
        "changes dipole, conformational preference, and exposed polarity"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the mapped carbamate topology is compatible with the binding geometry"
      ],
      "preserve_constraints": [
        "preserve terminal attachment identities"
      ],
      "expected_directional_changes": [
        "redistribute_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "hydrolytic_instability"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-C(O)-NH-R'",
          "to": "R-O-C(O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_028",
      "strategy_name": "secondary amide linkage -> 1,2,4-oxadiazole ring preserving two terminal attachments; amide bioisosteric replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "heterocycle_bioisostere",
      "required_motif": [
        "secondary amide linkage with two mapped terminal attachments"
      ],
      "edit_instruction": "Replace the amide linkage with a 1,2,4-oxadiazole preserving both attachment identities.",
      "property_liability_or_mechanism": [
        "removes HBD character and rigidifies the linker"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the heteroaromatic geometry reproduces the required vectors"
      ],
      "preserve_constraints": [
        "preserve both terminal attachments and their ordering"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "reduce_rotatable_bonds"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(O)-NH-R'",
          "to": "R-1,2,4-oxadiazolyl-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_029",
      "strategy_name": "secondary amide R-C(O)-NH-R' -> alpha-trifluoromethylamine R-CH(CF3)-NH-R'; amide bioisosteric replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "functional_group_bioisostere",
      "required_motif": [
        "secondary amide R-C(O)-NH-R'"
      ],
      "edit_instruction": "Replace the amide with the mapped alpha-trifluoromethylamine.",
      "property_liability_or_mechanism": [
        "changes donor strength, acceptor count, local lipophilicity, and exposed polarity"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "loss of the amide carbonyl acceptor is tolerated"
      ],
      "preserve_constraints": [
        "preserve both terminal attachments and stereochemistry if introduced"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "change_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "pKa_shift",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(O)-NH-R'",
          "to": "R-CH(CF3)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_030",
      "strategy_name": "secondary cyclic amine N-H -> N-C1-C2 alkyl cyclic amine; N-alkylation",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "N_alkylation",
      "required_motif": [
        "secondary cyclic amine N-H"
      ],
      "edit_instruction": "N-alkylate the cyclic amine with a C1-C2 alkyl group.",
      "property_liability_or_mechanism": [
        "removes HBD character and changes basicity/lipophilicity"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the N-H donor is not required for binding"
      ],
      "preserve_constraints": [
        "retain ring size and nitrogen position"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count"
      ],
      "tradeoff_watchlist": [
        "pKa_shift",
        "hERG_risk"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperidine N-H",
          "to": "N-methylpiperidine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_031",
      "strategy_name": "secondary acyclic amine N-H -> N-C1-C2 alkyl amine; N-alkylation",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "N_alkylation",
      "required_motif": [
        "secondary acyclic amine N-H"
      ],
      "edit_instruction": "N-alkylate the amine with a C1-C2 alkyl group.",
      "property_liability_or_mechanism": [
        "removes HBD character while changing pKa and lipophilicity"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "tertiary amine formation preserves the pharmacophore"
      ],
      "preserve_constraints": [
        "retain both pre-existing N substituent identities"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count"
      ],
      "tradeoff_watchlist": [
        "pKa_shift",
        "hERG_risk"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-NH-R'",
          "to": "R-N(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_032",
      "strategy_name": "piperidine ring CH2 opposite N -> N; piperidine-to-piperazine ring atom replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "ring_atom_replacement",
      "required_motif": [
        "piperidine ring with mapped external attachments"
      ],
      "edit_instruction": "Replace the carbon opposite piperidine nitrogen by nitrogen.",
      "property_liability_or_mechanism": [
        "adds a ring nitrogen and changes basicity, polarity, and solvation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "higher polarity is acceptable and pKa attenuation is desired"
      ],
      "preserve_constraints": [
        "preserve external attachment atoms and ring vectors"
      ],
      "expected_directional_changes": [
        "tune_basic_pKa",
        "increase_HBA_count"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperidine",
          "to": "piperazine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_033",
      "strategy_name": "piperazine ring N opposite retained N -> CH2; piperazine-to-piperidine ring atom replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "ring_atom_replacement",
      "required_motif": [
        "piperazine ring with one retained mapped nitrogen"
      ],
      "edit_instruction": "Replace the nonretained piperazine nitrogen by CH2.",
      "property_liability_or_mechanism": [
        "removes a ring HBA/basic center and lowers exposed polarity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the deleted nitrogen is not required for binding"
      ],
      "preserve_constraints": [
        "preserve retained nitrogen and external ring attachments"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperazine",
          "to": "piperidine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_034",
      "strategy_name": "piperidine ring CH2 opposite N -> O; piperidine-to-morpholine ring atom replacement",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "ring_atom_replacement",
      "required_motif": [
        "piperidine ring with mapped external attachments"
      ],
      "edit_instruction": "Replace the carbon opposite nitrogen with oxygen to form morpholine.",
      "property_liability_or_mechanism": [
        "typically attenuates amine basicity while introducing a neutral ether acceptor"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "lower basic pKa is desirable"
      ],
      "preserve_constraints": [
        "preserve nitrogen position and external attachment vectors"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "increase_neutral_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperidine",
          "to": "morpholine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_035",
      "strategy_name": "morpholine ring O -> CH2; morpholine-to-piperidine ring atom replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "ring_atom_replacement",
      "required_motif": [
        "morpholine ring with mapped external attachments"
      ],
      "edit_instruction": "Replace morpholine oxygen with CH2.",
      "property_liability_or_mechanism": [
        "removes an HBA but generally increases amine basicity and lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "HBA deletion is desirable and higher protonation is tolerable"
      ],
      "preserve_constraints": [
        "preserve nitrogen and external attachment vectors"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "increase_basic_pKa"
      ],
      "tradeoff_watchlist": [
        "charged_fraction_increase",
        "hERG_risk"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "morpholine",
          "to": "piperidine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_036",
      "strategy_name": "piperazine ring N opposite retained N -> O; piperazine-to-morpholine ring atom replacement",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "ring_atom_replacement",
      "required_motif": [
        "piperazine ring with one retained mapped nitrogen"
      ],
      "edit_instruction": "Replace the nonretained ring nitrogen by oxygen.",
      "property_liability_or_mechanism": [
        "removes one basic center and can reduce charged fraction"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "one piperazine nitrogen is nonessential"
      ],
      "preserve_constraints": [
        "preserve retained nitrogen and external attachments"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "reduce_charged_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperazine",
          "to": "morpholine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_037",
      "strategy_name": "morpholine ring O -> N-H; morpholine-to-piperazine ring atom replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "ring_atom_replacement",
      "required_motif": [
        "morpholine ring with mapped external attachments"
      ],
      "edit_instruction": "Replace morpholine oxygen by N-H.",
      "property_liability_or_mechanism": [
        "adds a basic/donor nitrogen and substantially changes ionization"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "added basicity is expected to improve the intended permeability-solubility balance"
      ],
      "preserve_constraints": [
        "preserve the original ring nitrogen and external attachments"
      ],
      "expected_directional_changes": [
        "increase_HBD_count",
        "increase_basicity"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "efflux_risk"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "morpholine",
          "to": "piperazine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_038",
      "strategy_name": "morpholine ring oxygen opposite N -> 4,4-difluoropiperidine ring with the same N and external attachments; ring-oxygen-to-difluoromethylene replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "ring_atom_replacement",
      "required_motif": [
        "morpholine ring oxygen opposite N"
      ],
      "edit_instruction": "Replace ring oxygen by CF2 to give the mapped 4,4-difluoropiperidine.",
      "property_liability_or_mechanism": [
        "removes an ether HBA while fluorine retains strong inductive influence on amine basicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "ether HBA deletion and pKa tuning are both desired"
      ],
      "preserve_constraints": [
        "preserve ring nitrogen and external attachment vectors"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "tune_basic_pKa"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "lipophilicity_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "morpholine",
          "to": "4,4-difluoropiperidine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_039",
      "strategy_name": "secondary sulfonamide SO2NH -> N-alkyl sulfonamide SO2N(R); N-alkylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "N_alkylation",
      "required_motif": [
        "secondary sulfonamide SO2NH"
      ],
      "edit_instruction": "N-alkylate the sulfonamide with a small alkyl group.",
      "property_liability_or_mechanism": [
        "removes a sulfonamide HBD while retaining the strongly polar SO2 group"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "sulfonamide NH is not a required donor"
      ],
      "preserve_constraints": [
        "preserve sulfur attachments"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-SO2-NH-R'",
          "to": "R-SO2-N(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_040",
      "strategy_name": "sulfonamide R-SO2-NH-R' -> sulfone R-SO2-R'; sulfonamide-to-sulfone replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "sulfonamide R-SO2-NH-R'"
      ],
      "edit_instruction": "Replace sulfonamide nitrogen with the mapped carbon attachment to form a sulfone.",
      "property_liability_or_mechanism": [
        "removes HBD character while retaining sulfonyl acceptors"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the sulfonamide donor is nonessential"
      ],
      "preserve_constraints": [
        "preserve both terminal attachment identities"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "conformational_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-SO2-NH-R'",
          "to": "R-SO2-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_041",
      "strategy_name": "N-methyl sulfonamide R-SO2-NHMe -> methyl sulfone R-SO2-Me; N-to-carbon replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "atom_replacement",
      "required_motif": [
        "N-methyl sulfonamide R-SO2-NHMe"
      ],
      "edit_instruction": "Replace the sulfonamide N-Me unit with methyl to give R-SO2-Me.",
      "property_liability_or_mechanism": [
        "removes sulfonamide HBD and nitrogen"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the N-methyl substituent is not independently pharmacophoric"
      ],
      "preserve_constraints": [
        "preserve R-SO2 attachment"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "reduce_HBA_count"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-SO2-NHMe",
          "to": "R-SO2-Me"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_042",
      "strategy_name": "sulfonamide R-SO2-NH-R' -> amide R-C(O)-NH-R'; sulfonamide-to-amide replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "sulfonamide R-SO2-NH-R'"
      ],
      "edit_instruction": "Replace SO2NH with the mapped amide C(O)NH linkage.",
      "property_liability_or_mechanism": [
        "reduces heteroatom count and changes dipole/exposed polarity"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "amide geometry can preserve the pharmacophore"
      ],
      "preserve_constraints": [
        "preserve both terminal attachment identities"
      ],
      "expected_directional_changes": [
        "reduce_or_redistribute_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-SO2-NH-R'",
          "to": "R-C(O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_043",
      "strategy_name": "urea NH site -> N-C1-C2 alkyl urea; N-alkylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "N_alkylation",
      "required_motif": [
        "urea NH site"
      ],
      "edit_instruction": "N-alkylate one uniquely selected urea NH with a C1-C2 alkyl group.",
      "property_liability_or_mechanism": [
        "removes one HBD from a highly polar urea"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the edited NH is uniquely selected and nonessential for binding"
      ],
      "preserve_constraints": [
        "preserve carbonyl and both terminal attachments"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "conformational_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-NH-C(O)-NH-R'",
          "to": "R-N(CH3)-C(O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_044",
      "strategy_name": "thiourea NH site -> N-C1-C2 alkyl thiourea; N-alkylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "N_alkylation",
      "required_motif": [
        "thiourea NH site"
      ],
      "edit_instruction": "N-alkylate one uniquely selected thiourea NH.",
      "property_liability_or_mechanism": [
        "removes one HBD while retaining the thiocarbonyl"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the edited NH is nonessential"
      ],
      "preserve_constraints": [
        "preserve thiocarbonyl and terminal attachments"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-NH-C(S)-NH-R'",
          "to": "R-N(CH3)-C(S)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_045",
      "strategy_name": "1,3-disubstituted urea R-NH-C(O)-NH-R' -> amide R-C(O)-NH-R'; urea-to-amide replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "1,3-disubstituted urea R-NH-C(O)-NH-R'"
      ],
      "edit_instruction": "Replace the mapped urea linkage with an amide while preserving terminal identities.",
      "property_liability_or_mechanism": [
        "reduces donor and acceptor complexity and exposed polarity"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "one urea-side pharmacophore interaction is dispensable"
      ],
      "preserve_constraints": [
        "preserve both terminal attachment identities"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "reduce_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "geometry_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-NH-C(O)-NH-R'",
          "to": "R-C(O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_046",
      "strategy_name": "1,3-disubstituted urea R-NH-C(O)-NH-R' -> carbamate R-O-C(O)-NH-R'; urea-to-carbamate replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "1,3-disubstituted urea R-NH-C(O)-NH-R'"
      ],
      "edit_instruction": "Replace one mapped urea nitrogen by oxygen to form the carbamate.",
      "property_liability_or_mechanism": [
        "removes one HBD and changes dipole/conformation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the removed urea NH is nonessential"
      ],
      "preserve_constraints": [
        "preserve both terminal attachments"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "hydrolytic_instability"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-NH-C(O)-NH-R'",
          "to": "R-O-C(O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_047",
      "strategy_name": "1,3-disubstituted thiourea R-NH-C(S)-NH-R' -> amide R-C(O)-NH-R'; thiourea-to-amide replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "1,3-disubstituted thiourea R-NH-C(S)-NH-R'"
      ],
      "edit_instruction": "Replace the mapped thiourea linkage with an amide.",
      "property_liability_or_mechanism": [
        "reduces donor count and changes sulfur-dependent lipophilicity/polarizability"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "thiourea-specific target interactions are dispensable"
      ],
      "preserve_constraints": [
        "preserve both terminal attachment identities"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "change_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "geometry_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-NH-C(S)-NH-R'",
          "to": "R-C(O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_048",
      "strategy_name": "1,3-disubstituted thiourea R-NH-C(S)-NH-R' -> carbamate R-O-C(O)-NH-R'; thiourea-to-carbamate replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "1,3-disubstituted thiourea R-NH-C(S)-NH-R'"
      ],
      "edit_instruction": "Replace the mapped thiourea with the corresponding carbamate.",
      "property_liability_or_mechanism": [
        "reduces donor count and replaces sulfur with oxygen"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "thiourea-specific interactions are nonessential"
      ],
      "preserve_constraints": [
        "preserve both terminal attachments"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "change_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "hydrolytic_instability"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-NH-C(S)-NH-R'",
          "to": "R-O-C(O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_049",
      "strategy_name": "acyclic ether C-O-C -> C-CH2-C; ether oxygen-to-methylene replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "atom_replacement",
      "required_motif": [
        "acyclic ether C-O-C"
      ],
      "edit_instruction": "Replace ether oxygen by CH2 while preserving both carbon attachments.",
      "property_liability_or_mechanism": [
        "removes an HBA and lowers exposed polarity"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "ether oxygen is not a required binding acceptor"
      ],
      "preserve_constraints": [
        "preserve both flank identities and linker direction"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-O-R'",
          "to": "R-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_050",
      "strategy_name": "acyclic ether C-O-C -> C-CF2-C; ether oxygen-to-difluoromethylene replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "atom_replacement",
      "required_motif": [
        "acyclic ether C-O-C"
      ],
      "edit_instruction": "Replace ether oxygen by CF2 while preserving the two carbon flanks.",
      "property_liability_or_mechanism": [
        "removes an ether HBA while retaining a compact electronegative linker center"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the increased linker length/geometry remains acceptable"
      ],
      "preserve_constraints": [
        "preserve flank identities and ordering"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "change_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-O-R'",
          "to": "R-CF2-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_051",
      "strategy_name": "acyclic ether C-O-C -> C-S-C; ether oxygen-to-sulfur replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "atom_replacement",
      "required_motif": [
        "acyclic ether C-O-C"
      ],
      "edit_instruction": "Replace ether oxygen with sulfur.",
      "property_liability_or_mechanism": [
        "increases polarizability/lipophilicity and alters hydrogen-bond acceptance"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "oxidative liability is manageable"
      ],
      "preserve_constraints": [
        "preserve both linker attachment identities"
      ],
      "expected_directional_changes": [
        "increase_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "metabolic_instability",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-O-R'",
          "to": "R-S-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_052",
      "strategy_name": "two-carbon ether linker C-O-C -> direct C-C bond; ether-oxygen deletion with flank reconnection",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_atom_deletion",
      "required_motif": [
        "ether oxygen connecting two conserved carbon flanks"
      ],
      "edit_instruction": "Delete the ether oxygen and directly connect the two mapped carbon flanks.",
      "property_liability_or_mechanism": [
        "removes an HBA and shortens the linker"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "shortened spacing remains compatible with binding"
      ],
      "preserve_constraints": [
        "preserve flank identities and reconnect those exact atoms"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "decrease_molecular_size"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "geometry_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-O-CH2-R'",
          "to": "R-CH2-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_053",
      "strategy_name": "nonessential ether-containing spacer -> direct bond between conserved flanks; complete spacer deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "spacer_deletion",
      "required_motif": [
        "nonessential ether-containing spacer between two conserved flanks"
      ],
      "edit_instruction": "Delete the complete spacer and directly connect its two mapped flanks.",
      "property_liability_or_mechanism": [
        "reduces molecular size, HBA count, and flexibility"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the spacer is demonstrably nonbinding"
      ],
      "preserve_constraints": [
        "connect the same two terminal atoms"
      ],
      "expected_directional_changes": [
        "decrease_molecular_size",
        "reduce_rotatable_bonds"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "strain_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "Ar-CH2-O-CH2-Ar'",
          "to": "Ar-Ar'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_054",
      "strategy_name": "one carboxylic acid in a polycarboxylic scaffold -> H at that substituent site; redundant acid deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "acid_deletion",
      "required_motif": [
        "polycarboxylic scaffold containing a nonessential carboxylic acid"
      ],
      "edit_instruction": "Delete one uniquely selected redundant carboxylic acid and replace its attachment by H.",
      "property_liability_or_mechanism": [
        "reduces anionic charge and strong hydration when multiple acids are present"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the selected acid is not required for target binding"
      ],
      "preserve_constraints": [
        "retain all other acidic groups and scaffold attachments"
      ],
      "expected_directional_changes": [
        "reduce_anionic_fraction",
        "reduce_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-(CO2H)2",
          "to": "R-CO2H with one mapped CO2H replaced by H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_055",
      "strategy_name": "alpha-methylene carboxylic acid R-CH2-CO2H -> alpha,alpha-dimethyl acid R-C(Me)2-CO2H; alpha substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "alpha_substitution",
      "required_motif": [
        "alpha-methylene carboxylic acid R-CH2-CO2H"
      ],
      "edit_instruction": "Replace both alpha hydrogens by methyl groups.",
      "property_liability_or_mechanism": [
        "sterically modifies acid solvation and tunes local lipophilicity/electronics"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the alpha carbon tolerates substitution"
      ],
      "preserve_constraints": [
        "retain the carboxylic acid and R attachment"
      ],
      "expected_directional_changes": [
        "tune_exposed_acid_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-CO2H",
          "to": "R-C(CH3)2-CO2H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_056",
      "strategy_name": "carboxylic acid R-CO2H -> primary amide R-CONH2; neutral bioisosteric replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "carboxylic acid R-CO2H"
      ],
      "edit_instruction": "Replace the acid with the corresponding primary amide.",
      "property_liability_or_mechanism": [
        "removes an anionic center at physiological pH but retains a polar carbonyl motif"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the negative charge is not required for pharmacology"
      ],
      "preserve_constraints": [
        "preserve carbonyl attachment position"
      ],
      "expected_directional_changes": [
        "reduce_anionic_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CO2H",
          "to": "R-CONH2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_057",
      "strategy_name": "carboxylic acid R-CO2H -> 5-R-1,3,4-oxadiazol-2(3H)-one; acidic bioisosteric replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "acidic_bioisostere",
      "required_motif": [
        "carboxylic acid R-CO2H"
      ],
      "edit_instruction": "Replace the acid with a 5-R-1,3,4-oxadiazol-2(3H)-one.",
      "property_liability_or_mechanism": [
        "changes acidity, exposed polarity, and lipophilicity while retaining an acidic pharmacophore"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "an acidic target interaction must be retained"
      ],
      "preserve_constraints": [
        "preserve the acid pharmacophore vector through C5"
      ],
      "expected_directional_changes": [
        "change_acidic_pKa",
        "reduce_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CO2H",
          "to": "5-R-1,3,4-oxadiazol-2(3H)-one"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_058",
      "strategy_name": "carboxylic acid -> 2,4-oxazolidinedione attached through C5; acidic bioisosteric replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "acidic_bioisostere",
      "required_motif": [
        "carboxylic acid with replaceable acidic pharmacophore"
      ],
      "edit_instruction": "Replace the acid with a C5-attached 2,4-oxazolidinedione.",
      "property_liability_or_mechanism": [
        "retains acidity while changing exposed polarity and membrane-partition behavior"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "an acidic interaction is required and the larger ring is tolerated"
      ],
      "preserve_constraints": [
        "preserve the acidic-group exit vector through C5"
      ],
      "expected_directional_changes": [
        "change_acidic_pKa",
        "reduce_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CO2H",
          "to": "R-C5-2,4-oxazolidinedione"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_059",
      "strategy_name": "carboxylic acid R-CO2H -> 1H-tetrazol-5-yl; acidic bioisosteric replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "acidic_bioisostere",
      "required_motif": [
        "carboxylic acid R-CO2H"
      ],
      "edit_instruction": "Replace the acid with a 1H-tetrazol-5-yl group.",
      "property_liability_or_mechanism": [
        "retains acidity but changes pKa, lipophilicity, H-bonding, and charge delocalization"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "an acidic pharmacophore must be retained"
      ],
      "preserve_constraints": [
        "preserve the mapped acidic-group attachment vector"
      ],
      "expected_directional_changes": [
        "tune_acidic_pKa"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "solubility_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CO2H",
          "to": "R-tetrazol-5-yl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_060",
      "strategy_name": "amidine R-C(=NH)NH2 -> primary amine R-CH2-NH2; basicity-lowering functional-group replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "amidine R-C(=NH)NH2"
      ],
      "edit_instruction": "Replace amidine by a primary aminomethyl group at the same R attachment.",
      "property_liability_or_mechanism": [
        "reduces extreme basicity and heteroatom count"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "full amidinium charge is not essential for binding"
      ],
      "preserve_constraints": [
        "preserve the principal cationic pharmacophore vector"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "reduce_charged_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=NH)NH2",
          "to": "R-CH2-NH2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_061",
      "strategy_name": "amidine R-C(=NH)NH2 -> amide R-CONH2; neutral bioisosteric replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "amidine R-C(=NH)NH2"
      ],
      "edit_instruction": "Replace amidine by the corresponding primary amide.",
      "property_liability_or_mechanism": [
        "removes a strongly basic cationic center"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "cationic target recognition is dispensable"
      ],
      "preserve_constraints": [
        "preserve carbonyl-equivalent attachment position"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "reduce_charged_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=NH)NH2",
          "to": "R-CONH2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_062",
      "strategy_name": "guanidine R-NH-C(=NH)NH2 -> amine R-NH2; basicity-and-polarity-lowering replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "guanidine R-NH-C(=NH)NH2"
      ],
      "edit_instruction": "Replace the guanidino substituent by an amino substituent.",
      "property_liability_or_mechanism": [
        "reduces basicity, donor/acceptor count, and persistent cationic hydration"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the guanidinium interaction is not essential"
      ],
      "preserve_constraints": [
        "preserve attachment to R"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "reduce_charged_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-NH-C(=NH)NH2",
          "to": "R-NH2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_063",
      "strategy_name": "guanidine R-NH-C(=NH)NH2 -> urea R-NH-C(O)NH2; neutralization-oriented bioisosteric replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "guanidine R-NH-C(=NH)NH2"
      ],
      "edit_instruction": "Replace the guanidine imino nitrogen by carbonyl oxygen to give the corresponding urea.",
      "property_liability_or_mechanism": [
        "converts a strongly basic motif to a predominantly neutral urea"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "permanent/high protonation is not required for potency"
      ],
      "preserve_constraints": [
        "preserve both terminal N attachments"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "reduce_charged_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "exposed_polarity"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-NH-C(=NH)NH2",
          "to": "R-NH-C(O)NH2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_064",
      "strategy_name": "zwitterionic carboxylic acid center R-CO2H -> amide R-CONH2; anionic-center neutralization",
      "strategy_tier": "special_case",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "charge_neutralization",
      "required_motif": [
        "carboxylic-acid center participating in a zwitterionic molecule"
      ],
      "edit_instruction": "Replace the selected carboxylic acid by the corresponding amide.",
      "property_liability_or_mechanism": [
        "removes the anionic half of a zwitterion"
      ],
      "allowed_modification_scope": [
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "the acid charge is not required for target binding"
      ],
      "preserve_constraints": [
        "retain the cationic center and remaining pharmacophore"
      ],
      "expected_directional_changes": [
        "reduce_formal_charge",
        "reduce_zwitterionic_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CO2H",
          "to": "R-CONH2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_065",
      "strategy_name": "zwitterionic protonatable N-H amine -> N-acyl amide; cationic-center masking",
      "strategy_tier": "special_case",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "charge_neutralization",
      "required_motif": [
        "protonatable N-H amine forming the cationic center of a zwitterion"
      ],
      "edit_instruction": "N-acylate the selected amine to convert it to an amide.",
      "property_liability_or_mechanism": [
        "suppresses amine basicity and cation formation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the basic center is not pharmacologically required"
      ],
      "preserve_constraints": [
        "retain the anionic center and mapped N attachment"
      ],
      "expected_directional_changes": [
        "reduce_cationic_fraction",
        "reduce_zwitterionic_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-NH-R'",
          "to": "R-N(C(O)CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_066",
      "strategy_name": "quaternary ammonium N(R)4+ -> tertiary amine N(R)3; N-dealkylative permanent-cation removal",
      "strategy_tier": "special_case",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "N_dealkylation",
      "required_motif": [
        "quaternary ammonium N(R)4+"
      ],
      "edit_instruction": "Remove one nonessential N-alkyl substituent to give a tertiary amine.",
      "property_liability_or_mechanism": [
        "converts permanent positive charge into pH-dependent protonation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "one N substituent is nonessential and tertiary amine pharmacology is acceptable"
      ],
      "preserve_constraints": [
        "retain the three pharmacophoric N substituents"
      ],
      "expected_directional_changes": [
        "remove_permanent_positive_charge",
        "increase_neutral_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "NMe4+",
          "to": "NMe3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_067",
      "strategy_name": "permanent sulfonate R-SO3- -> sulfonamide R-SO2NH2; permanent-anion neutralization",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "charge_neutralization",
      "required_motif": [
        "permanent sulfonate R-SO3-"
      ],
      "edit_instruction": "Replace sulfonate with the corresponding primary sulfonamide.",
      "property_liability_or_mechanism": [
        "removes permanent negative charge but retains substantial polarity"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the sulfonate charge is not required for activity"
      ],
      "preserve_constraints": [
        "retain sulfur attachment to R"
      ],
      "expected_directional_changes": [
        "remove_permanent_negative_charge"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "exposed_polarity"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-SO3-",
          "to": "R-SO2NH2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_068",
      "strategy_name": "flexible alkyl linker -(CH2)n- -> -(CH2)n-1- with fixed terminal attachments; one-carbon linker shortening",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_shortening",
      "required_motif": [
        "flexible alkyl linker with at least one nonbinding methylene"
      ],
      "edit_instruction": "Delete one uniquely selected methylene while reconnecting the same terminal groups.",
      "property_liability_or_mechanism": [
        "reduces molecular size and conformational flexibility"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "shorter pharmacophore spacing remains tolerated"
      ],
      "preserve_constraints": [
        "preserve terminal attachment identities"
      ],
      "expected_directional_changes": [
        "decrease_molecular_size",
        "reduce_rotatable_bonds"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "strain_increase"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-CH2-CH2-R'",
          "to": "R-CH2-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_069",
      "strategy_name": "nonbinding linker atom X between two conserved flanks -> direct flank-flank bond; single linker-atom deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_atom_deletion",
      "required_motif": [
        "one nonbinding linker atom between two conserved flanks"
      ],
      "edit_instruction": "Delete the selected linker atom and directly connect its two neighbors.",
      "property_liability_or_mechanism": [
        "reduces size and can remove polarity or flexibility"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "both flanks can form a chemically valid direct bond"
      ],
      "preserve_constraints": [
        "reconnect the exact two original neighboring atoms"
      ],
      "expected_directional_changes": [
        "decrease_molecular_size"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "geometry_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-O-CH2-R'",
          "to": "R-CH2-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_070",
      "strategy_name": "rotatable linker C-C single bond -> C=C double bond with fixed terminal attachments; bond-order rigidification",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "bond_order_edit",
      "required_motif": [
        "rotatable linker C-C single bond with compatible substitution"
      ],
      "edit_instruction": "Convert the selected single bond to the corresponding alkene.",
      "property_liability_or_mechanism": [
        "removes one rotatable bond and fixes relative vectors"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a defined alkene geometry matches the desired conformation"
      ],
      "preserve_constraints": [
        "preserve both terminal attachments and specified E/Z geometry"
      ],
      "expected_directional_changes": [
        "reduce_rotatable_bonds"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-CH2-R'",
          "to": "R-CH=CH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_071",
      "strategy_name": "flexible acyclic linker between two fixed terminal attachment atoms -> 3-6-membered carbocycle connecting the same terminal attachment atoms; linker cyclization",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "cyclization",
      "required_motif": [
        "flexible acyclic linker with two fixed terminal attachment atoms"
      ],
      "edit_instruction": "Cyclize the linker into a 3-6-membered carbocycle using the same two terminal attachment atoms.",
      "property_liability_or_mechanism": [
        "reduces flexibility and can shield polar groups by shape control"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "one ring size uniquely satisfies the required vector geometry"
      ],
      "preserve_constraints": [
        "preserve terminal attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "reduce_rotatable_bonds"
      ],
      "tradeoff_watchlist": [
        "synthetic_complexity_increase",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "flexible four-atom linker",
          "to": "cyclobutane linker connecting the same terminals"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_072",
      "strategy_name": "two adjacent nonfused rings -> fused bicyclic ring system retaining external attachment identities; ring fusion",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_fusion",
      "required_motif": [
        "two adjacent nonfused rings with mapped external attachments"
      ],
      "edit_instruction": "Fuse the two rings while retaining their mapped external attachment identities.",
      "property_liability_or_mechanism": [
        "reduces conformational freedom and alters 3D shape"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "a fused topology reproduces the bioactive vector arrangement"
      ],
      "preserve_constraints": [
        "preserve external attachment identities and mapped ring orientation"
      ],
      "expected_directional_changes": [
        "reduce_conformational_flexibility"
      ],
      "tradeoff_watchlist": [
        "synthetic_complexity_increase",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "two linked cyclopentyl rings",
          "to": "fused bicyclic analogue with matched exits"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_073",
      "strategy_name": "flexible saturated ring with two fixed external attachments -> methylene-bridged bicyclic ring retaining the same attachment atoms; bridge installation for conformational restriction",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bridge_installation",
      "required_motif": [
        "flexible saturated ring with two fixed external attachments"
      ],
      "edit_instruction": "Install a methylene bridge between defined nonadjacent ring atoms.",
      "property_liability_or_mechanism": [
        "restricts ring conformations and can alter polar-group exposure"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "a unique bridge placement favors the desired conformation"
      ],
      "preserve_constraints": [
        "preserve original external attachment atoms and vectors"
      ],
      "expected_directional_changes": [
        "reduce_conformational_flexibility"
      ],
      "tradeoff_watchlist": [
        "synthetic_complexity_increase",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "disubstituted cyclohexane",
          "to": "methylene-bridged bicyclic analogue"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_074",
      "strategy_name": "nonessential multiatom spacer between two pharmacophore elements -> direct bond; spacer deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "spacer_deletion",
      "required_motif": [
        "nonessential multiatom spacer between two pharmacophore elements"
      ],
      "edit_instruction": "Delete the complete spacer and directly connect its terminal pharmacophore atoms.",
      "property_liability_or_mechanism": [
        "reduces size and flexibility"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "direct connection preserves tolerated pharmacophore geometry"
      ],
      "preserve_constraints": [
        "connect the exact original terminal atoms"
      ],
      "expected_directional_changes": [
        "decrease_molecular_size",
        "reduce_rotatable_bonds"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "strain_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "Ar-CH2-CH2-Ar'",
          "to": "Ar-Ar'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_075",
      "strategy_name": "N,N-diethylamino substituent at a fixed pharmacophore attachment -> morpholin-4-yl substituent at the same pharmacophore attachment; amine-class replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "amine_class_replacement",
      "required_motif": [
        "N,N-diethylamino substituent at a fixed pharmacophore attachment"
      ],
      "edit_instruction": "Replace N,N-diethylamino by morpholin-4-yl at the same attachment.",
      "property_liability_or_mechanism": [
        "typically lowers amine basicity and lipophilicity"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the terminal amine class is substitutable"
      ],
      "preserve_constraints": [
        "preserve the pharmacophore attachment atom and exit vector"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-N(CH2CH3)2",
          "to": "R-morpholin-4-yl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_076",
      "strategy_name": "amine-adjacent carbon-bound H -> F; proximal electron-withdrawing fluorination",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "fluorine_installation",
      "required_motif": [
        "carbon-bound H alpha to a basic amine"
      ],
      "edit_instruction": "Replace one uniquely selected amine-adjacent H with F.",
      "property_liability_or_mechanism": [
        "inductive fluorine can attenuate amine basicity"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the fluorinated stereochemical outcome is defined"
      ],
      "preserve_constraints": [
        "preserve carbon skeleton and amine attachment"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "increase_neutral_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "stereochemical_complexity"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-NR2",
          "to": "R-CHF-NR2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_077",
      "strategy_name": "beta-methylene next to a basic amine -> ether oxygen; carbon-to-heteroatom basicity attenuation",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "atom_replacement",
      "required_motif": [
        "beta-methylene next to a basic amine"
      ],
      "edit_instruction": "Replace the beta methylene by ether oxygen while retaining the amine and terminal attachments.",
      "property_liability_or_mechanism": [
        "proximal oxygen lowers amine basicity inductively"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "added HBA polarity does not dominate the pKa benefit"
      ],
      "preserve_constraints": [
        "preserve amine position and terminal vector"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "increase_HBA_count"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-Omitted-CH2-CH2-NR2",
          "to": "R-O-CH2-NR2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_078",
      "strategy_name": "piperidine ring -> pyridine ring preserving the N attachment position and external vectors; saturated-to-aromatic N-heterocycle replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "whole_ring_replacement",
      "required_motif": [
        "piperidine ring with mapped external attachments"
      ],
      "edit_instruction": "Replace piperidine by the correspondingly attached pyridine.",
      "property_liability_or_mechanism": [
        "converts a strongly basic saturated amine into a much less basic aromatic nitrogen"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "loss of protonated amine pharmacology is acceptable"
      ],
      "preserve_constraints": [
        "preserve N position and external ring vectors"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "reduce_charged_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "shape_change"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "4-substituted piperidine",
          "to": "4-substituted pyridine"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_079",
      "strategy_name": "aryl H adjacent to a carboxylic acid -> F; local electronic acid-pKa tuning",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "fluorine_installation",
      "required_motif": [
        "aryl H adjacent to a carboxylic acid"
      ],
      "edit_instruction": "Replace the selected acid-adjacent aryl H by F.",
      "property_liability_or_mechanism": [
        "local inductive substitution shifts acid pKa and lipophilicity"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the exact aryl position relative to the acid is uniquely defined"
      ],
      "preserve_constraints": [
        "retain the carboxylic acid and ring attachments"
      ],
      "expected_directional_changes": [
        "shift_acidic_pKa"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "charge_fraction_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "o-H-C6H4-CO2H",
          "to": "o-F-C6H4-CO2H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_080",
      "strategy_name": "phenyl carboxylic-acid ring CH at a fixed position -> N; heteroatom editing for acid-pKa tuning",
      "strategy_tier": "special_case",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "ring_CH_to_N",
      "required_motif": [
        "phenyl carboxylic-acid ring CH at a uniquely mapped position"
      ],
      "edit_instruction": "Replace the selected phenyl CH by ring nitrogen.",
      "property_liability_or_mechanism": [
        "aza substitution changes acid electronics, HBA count, and lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the added HBA is acceptable and the position is uniquely selected"
      ],
      "preserve_constraints": [
        "preserve carboxylic acid and external ring attachments"
      ],
      "expected_directional_changes": [
        "shift_acidic_pKa",
        "increase_HBA_count"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "benzoic-acid ring CH",
          "to": "pyridine-carboxylic-acid ring N"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_081",
      "strategy_name": "C-H near an existing H-bond acceptor -> C-NH2 at a geometry supporting IMHB; amino-donor installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "donor_installation",
      "required_motif": [
        "C-H geometrically proximal to an existing H-bond acceptor"
      ],
      "edit_instruction": "Install NH2 at the selected site only when a low-strain donor-to-acceptor IMHB geometry is predicted.",
      "property_liability_or_mechanism": [
        "a new donor can paradoxically lower exposed polarity when predominantly internally satisfied"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the new NH2 has a uniquely supported IMHB geometry"
      ],
      "preserve_constraints": [
        "preserve the pre-existing acceptor and external attachments"
      ],
      "expected_directional_changes": [
        "increase_intramolecular_Hbond_probability"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "acceptor-proximal Ar-H",
          "to": "acceptor-proximal Ar-NH2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_082",
      "strategy_name": "C-H near an existing H-bond acceptor -> C-OH at a geometry supporting IMHB; hydroxy-donor installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "donor_installation",
      "required_motif": [
        "C-H geometrically proximal to an existing H-bond acceptor"
      ],
      "edit_instruction": "Install OH only at a site capable of a low-strain intramolecular donor-to-acceptor contact.",
      "property_liability_or_mechanism": [
        "IMHB may shield the installed donor, but exposed OH can otherwise worsen permeability"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "closed-state geometry is strongly favored"
      ],
      "preserve_constraints": [
        "preserve the existing acceptor and attachment pattern"
      ],
      "expected_directional_changes": [
        "increase_intramolecular_Hbond_probability"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "solubility_change"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "acceptor-proximal Ar-H",
          "to": "acceptor-proximal Ar-OH"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_083",
      "strategy_name": "aryl CH near an existing H-bond donor -> ring N at a geometry supporting IMHB; azaaryl-acceptor installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "acceptor_installation",
      "required_motif": [
        "aryl CH geometrically proximal to an existing H-bond donor"
      ],
      "edit_instruction": "Replace the selected aryl CH by N to enable a donor-to-ring-N IMHB.",
      "property_liability_or_mechanism": [
        "ring N can shield an existing donor through intramolecular satisfaction"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "a credible donor-to-N geometry exists"
      ],
      "preserve_constraints": [
        "preserve the donor and all external ring attachments"
      ],
      "expected_directional_changes": [
        "increase_intramolecular_Hbond_probability"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "o-CH-phenyl-NH-R",
          "to": "o-N-pyridyl-NH-R"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_084",
      "strategy_name": "aryl C-H geometrically proximal to an existing H-bond donor -> aryl C-COCH3 at the same site and geometry; acetyl acceptor installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "acceptor_installation",
      "required_motif": [
        "aryl C-H geometrically proximal to an existing H-bond donor"
      ],
      "edit_instruction": "Install an acetyl group at the selected site to present a carbonyl acceptor toward the donor.",
      "property_liability_or_mechanism": [
        "a carbonyl acceptor can internally satisfy and shield the donor"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "acetyl geometry supports IMHB without steric conflict"
      ],
      "preserve_constraints": [
        "preserve existing donor and external attachments"
      ],
      "expected_directional_changes": [
        "increase_intramolecular_Hbond_probability"
      ],
      "tradeoff_watchlist": [
        "molecular_weight_increase",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "donor-proximal Ar-H",
          "to": "donor-proximal Ar-COCH3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_085",
      "strategy_name": "aryl NH2 donor at one defined ring position -> same aryl NH2 donor at one adjacent nonequivalent ring position; donor relocation for IMHB",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "donor_relocation",
      "required_motif": [
        "aryl NH2 donor with one defined adjacent relocation site"
      ],
      "edit_instruction": "Move the NH2 from its current position to the specified adjacent nonequivalent position.",
      "property_liability_or_mechanism": [
        "regiochemical relocation can enable intramolecular donor-acceptor closure"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "only one relocation provides the intended IMHB geometry"
      ],
      "preserve_constraints": [
        "preserve ring identity and all external attachments"
      ],
      "expected_directional_changes": [
        "increase_intramolecular_Hbond_probability"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "3-aminoaryl",
          "to": "2-aminoaryl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_086",
      "strategy_name": "aryl carbonyl acceptor at one defined ring position -> same aryl carbonyl acceptor at one adjacent nonequivalent ring position; acceptor relocation for IMHB",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "acceptor_relocation",
      "required_motif": [
        "aryl carbonyl acceptor with one defined adjacent relocation site"
      ],
      "edit_instruction": "Move the carbonyl substituent to the adjacent site that enables the specified IMHB.",
      "property_liability_or_mechanism": [
        "regiochemical relocation can shield an existing donor"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the relocated acceptor uniquely supports a low-strain closed state"
      ],
      "preserve_constraints": [
        "preserve ring identity, donor, and external attachments"
      ],
      "expected_directional_changes": [
        "increase_intramolecular_Hbond_probability"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "3-acetylaryl",
          "to": "2-acetylaryl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_087",
      "strategy_name": "IMHB-capable donor-acceptor pair separated by a flexible linker -> one-atom-shorter linker favoring a closed geometry; linker editing",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_shortening",
      "required_motif": [
        "IMHB-capable donor-acceptor pair separated by a flexible linker"
      ],
      "edit_instruction": "Delete one linker atom when shortening is predicted to favor the closed IMHB geometry.",
      "property_liability_or_mechanism": [
        "geometry rather than donor/acceptor count can determine effective polarity"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "shortening increases closed-state probability without excessive strain"
      ],
      "preserve_constraints": [
        "preserve donor, acceptor, and terminal attachment identities"
      ],
      "expected_directional_changes": [
        "increase_intramolecular_Hbond_probability",
        "reduce_rotatable_bonds"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "strain_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "donor-(CH2)3-acceptor",
          "to": "donor-(CH2)2-acceptor"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_088",
      "strategy_name": "IMHB-capable flexible donor-acceptor ring topology -> methylene-bridged donor-acceptor ring system retaining the donor, acceptor, and external attachments; bridge installation favoring the folded IMHB state",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "bridge_installation",
      "required_motif": [
        "flexible donor-acceptor ring topology capable of IMHB"
      ],
      "edit_instruction": "Install a methylene bridge that biases the same donor and acceptor toward the folded state.",
      "property_liability_or_mechanism": [
        "conformational restriction can convert potential IMHB into predominantly shielded polarity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the bridge favors the closed state and the target-bound geometry"
      ],
      "preserve_constraints": [
        "preserve donor, acceptor, and all external attachments"
      ],
      "expected_directional_changes": [
        "reduce_dynamic_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "synthetic_complexity_increase",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "flexible IMHB-capable ring",
          "to": "methylene-bridged IMHB-capable bicyclic ring"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_089",
      "strategy_name": "nonessential peripheral substituent -> H; substituent trimming",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_deletion",
      "required_motif": [
        "nonessential peripheral substituent"
      ],
      "edit_instruction": "Replace the selected peripheral substituent by H.",
      "property_liability_or_mechanism": [
        "reduces molecular size and can improve the polarity-lipophilicity balance"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "SAR identifies the substituent as nonbinding"
      ],
      "preserve_constraints": [
        "retain scaffold and all other substituents"
      ],
      "expected_directional_changes": [
        "decrease_molecular_size"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CH3",
          "to": "Ar-H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_090",
      "strategy_name": "single nonpharmacophoric scaffold methylene between two conserved scaffold atoms -> direct bond between those two conserved scaffold atoms; scaffold-atom deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "scaffold_atom_deletion",
      "required_motif": [
        "single nonpharmacophoric scaffold methylene between two conserved atoms"
      ],
      "edit_instruction": "Delete that methylene and directly connect its two scaffold neighbors.",
      "property_liability_or_mechanism": [
        "reduces size and may rigidify the scaffold"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the contracted scaffold remains chemically valid and pharmacophorically aligned"
      ],
      "preserve_constraints": [
        "connect the same two neighboring scaffold atoms"
      ],
      "expected_directional_changes": [
        "decrease_molecular_size"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "strain_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "A-CH2-B scaffold segment",
          "to": "A-B contracted scaffold segment"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_091",
      "strategy_name": "saturated n-membered ring -> saturated (n-1)-membered ring retaining two external attachments; ring contraction",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_contraction",
      "required_motif": [
        "saturated ring with two mapped external attachments"
      ],
      "edit_instruction": "Contract the ring by one atom while retaining the two mapped attachment identities.",
      "property_liability_or_mechanism": [
        "reduces size and changes 3D vectors/conformation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the contracted ring reproduces acceptable exit vectors"
      ],
      "preserve_constraints": [
        "preserve attachment identities and relative regiochemistry"
      ],
      "expected_directional_changes": [
        "decrease_molecular_size",
        "change_three_dimensional_shape"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "strain_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "disubstituted cyclohexane",
          "to": "correspondingly disubstituted cyclopentane"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_092",
      "strategy_name": "one defined stereocenter configuration -> opposite configuration with unchanged connectivity; stereochemical inversion",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "stereochemical_inversion",
      "required_motif": [
        "one defined stereocenter whose inversion changes accessible conformation"
      ],
      "edit_instruction": "Invert the selected stereocenter without changing connectivity.",
      "property_liability_or_mechanism": [
        "stereochemistry can control IMHB formation and dynamic exposed polarity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "both stereoisomers remain compatible with target pharmacology"
      ],
      "preserve_constraints": [
        "preserve all connectivity and every other stereocenter"
      ],
      "expected_directional_changes": [
        "change_dynamic_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "(R)-configured center",
          "to": "(S)-configured center"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_093",
      "strategy_name": "phenyl ring with mapped external attachment positions -> cyclohex-1-enyl ring preserving the mapped attachment positions; partial saturation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "partial_saturation",
      "required_motif": [
        "phenyl ring with mapped external attachment positions"
      ],
      "edit_instruction": "Replace the phenyl by the correspondingly attached cyclohex-1-enyl ring.",
      "property_liability_or_mechanism": [
        "changes planarity, 3D shape, conformational freedom, and polar-group exposure"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the mapped attachments have an unambiguous saturated-ring correspondence"
      ],
      "preserve_constraints": [
        "preserve attachment identities and relative regiochemistry"
      ],
      "expected_directional_changes": [
        "change_three_dimensional_shape"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "mapped phenyl",
          "to": "mapped cyclohex-1-enyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_094",
      "strategy_name": "C-H at a noncore substituent site -> C-CH3; bounded methyl installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_installation",
      "required_motif": [
        "C-H at a noncore substituent site"
      ],
      "edit_instruction": "Install methyl at the selected noncore site.",
      "property_liability_or_mechanism": [
        "small hydrophobe addition can increase membrane partitioning but may reduce solubility"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the parent is below the local lipophilicity optimum"
      ],
      "preserve_constraints": [
        "retain core pharmacophore and all other substitution"
      ],
      "expected_directional_changes": [
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-H",
          "to": "Ar-CH3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_095",
      "strategy_name": "nonessential alkyl substituent -> H; hydrophobe deletion",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_deletion",
      "required_motif": [
        "nonessential alkyl substituent"
      ],
      "edit_instruction": "Delete the alkyl substituent and replace its attachment by H.",
      "property_liability_or_mechanism": [
        "can recover solubility when excessive lipophilicity suppresses apparent permeability"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the series is above the permeability-solubility lipophilicity optimum"
      ],
      "preserve_constraints": [
        "retain the pharmacophore"
      ],
      "expected_directional_changes": [
        "decrease_cLogP"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "membrane_partition_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-ethyl",
          "to": "Ar-H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_096",
      "strategy_name": "ethyl substituent -> methyl substituent at the same attachment atom; hydrophobe contraction",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_contraction",
      "required_motif": [
        "ethyl substituent"
      ],
      "edit_instruction": "Contract ethyl to methyl without moving the attachment atom.",
      "property_liability_or_mechanism": [
        "makes a small downward adjustment in size and lipophilicity"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the ethyl group is not required to occupy a binding pocket"
      ],
      "preserve_constraints": [
        "preserve the same attachment atom"
      ],
      "expected_directional_changes": [
        "decrease_cLogP",
        "decrease_molecular_size"
      ],
      "tradeoff_watchlist": [
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2CH3",
          "to": "R-CH3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_097",
      "strategy_name": "isopropyl substituent -> cyclopropyl substituent at the same attachment atom; hydrophobe replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_replacement",
      "required_motif": [
        "isopropyl substituent"
      ],
      "edit_instruction": "Replace isopropyl by cyclopropyl at the same attachment atom.",
      "property_liability_or_mechanism": [
        "changes shape, rotatable freedom, lipophilicity, and metabolic profile with similar carbon count"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the hydrophobic pocket tolerates compact ring shape"
      ],
      "preserve_constraints": [
        "preserve the attachment atom"
      ],
      "expected_directional_changes": [
        "tune_cLogP",
        "reduce_rotatable_bonds"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH(CH3)2",
          "to": "R-cyclopropyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_098",
      "strategy_name": "aryl C-H at a nonpolar site -> aryl C-F; halogen installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "fluorine_installation",
      "required_motif": [
        "aryl C-H at a nonpolar site"
      ],
      "edit_instruction": "Replace the selected aryl H with F.",
      "property_liability_or_mechanism": [
        "small fluorine substitution tunes lipophilicity and local electronics"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the site is remote from ionization-sensitive motifs"
      ],
      "preserve_constraints": [
        "preserve ring attachment pattern"
      ],
      "expected_directional_changes": [
        "change_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-H",
          "to": "Ar-F"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_099",
      "strategy_name": "aryl C-F at a nonpolar site -> aryl C-H; halogen deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "halogen_deletion",
      "required_motif": [
        "aryl C-F at a nonpolar site"
      ],
      "edit_instruction": "Replace the selected aryl F by H.",
      "property_liability_or_mechanism": [
        "tests whether fluorine-induced electronics or lipophilicity are beyond the local optimum"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "fluorine is not required for potency or metabolic blocking"
      ],
      "preserve_constraints": [
        "preserve ring substitution pattern"
      ],
      "expected_directional_changes": [
        "change_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "metabolic_instability",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-F",
          "to": "Ar-H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_100",
      "strategy_name": "aryl C-Cl -> aryl C-F at the same position; halogen replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "halogen_replacement",
      "required_motif": [
        "aryl C-Cl"
      ],
      "edit_instruction": "Replace chlorine with fluorine at the identical aryl position.",
      "property_liability_or_mechanism": [
        "reduces steric size and typically lowers hydrophobic surface while retaining halogen substitution"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "chlorine is not making a size-specific binding interaction"
      ],
      "preserve_constraints": [
        "preserve the exact aryl position"
      ],
      "expected_directional_changes": [
        "tune_cLogP"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-Cl",
          "to": "Ar-F"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_101",
      "strategy_name": "aryl CH geometrically proximal to an existing aryl NH donor -> ring N; proximal azaaryl acceptor installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_CH_to_N",
      "required_motif": [
        "aryl CH geometrically proximal to an existing aryl NH donor"
      ],
      "edit_instruction": "Replace only the proximal aryl CH by ring N while preserving the existing NH donor.",
      "property_liability_or_mechanism": [
        "creates a local acceptor that can internally satisfy the donor"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the donor-to-N geometry is low strain and uniquely mapped"
      ],
      "preserve_constraints": [
        "preserve NH donor and all external ring attachments"
      ],
      "expected_directional_changes": [
        "increase_intramolecular_Hbond_probability"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "o-CH-phenyl-NH-R",
          "to": "o-N-pyridyl-NH-R"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_102",
      "strategy_name": "azaaryl ring N at one nonequivalent position -> same ring N at another nonequivalent position; acceptor relocation for IMHB",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_N_relocation",
      "required_motif": [
        "azaaryl ring with one mapped N and a fixed external attachment"
      ],
      "edit_instruction": "Relocate the ring nitrogen to one specified nonequivalent position.",
      "property_liability_or_mechanism": [
        "changes acceptor geometry without changing heteroatom count"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "one position uniquely creates the intended donor-to-N geometry"
      ],
      "preserve_constraints": [
        "preserve ring size and external attachment identity"
      ],
      "expected_directional_changes": [
        "relocate_HBA_vector"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-pyridyl topology",
          "to": "3-pyridyl topology"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_103",
      "strategy_name": "aminophenol ring -> aminopyridyl ring with phenolic OH deleted and ring N installed while preserving the NH donor and external attachments; whole-ring replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "whole_ring_replacement",
      "required_motif": [
        "aminophenol ring with mapped NH donor and external attachments"
      ],
      "edit_instruction": "Replace the aminophenol ring by an aminopyridyl ring that retains NH donor and mapped attachments.",
      "property_liability_or_mechanism": [
        "removes phenolic OH while replacing its polarity with a ring N acceptor"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the aminopyridyl topology preserves the binding donor vector"
      ],
      "preserve_constraints": [
        "preserve NH donor and external attachment identities"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "redistribute_HBA_vector"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "aminophenol",
          "to": "aminopyridyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_104",
      "strategy_name": "internal alkyl CH2 -> CF2 with unchanged carbon skeleton and attachments; skeleton-preserving difluorination",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "CH2_to_CF2",
      "required_motif": [
        "internal alkyl CH2 with two fixed carbon attachments"
      ],
      "edit_instruction": "Replace both hydrogens on the selected methylene with fluorine.",
      "property_liability_or_mechanism": [
        "changes local lipophilicity, dipole, conformation, and neighboring pKa without changing carbon skeleton"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the selected methylene is uniquely mapped"
      ],
      "preserve_constraints": [
        "preserve both carbon attachments and skeleton"
      ],
      "expected_directional_changes": [
        "change_local_electronics",
        "change_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "conformational_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-R'",
          "to": "R-CF2-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_105",
      "strategy_name": "ethyl substituent -CH2CH3 -> 1,1-difluoroethyl -CF2CH3; skeleton-preserving difluorination",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "CH2_to_CF2",
      "required_motif": [
        "ethyl substituent -CH2CH3"
      ],
      "edit_instruction": "Replace the attachment-side CH2 with CF2.",
      "property_liability_or_mechanism": [
        "changes local electronics and lipophilicity without changing carbon count"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the ethyl carbon skeleton must be preserved"
      ],
      "preserve_constraints": [
        "preserve attachment atom and terminal CH3"
      ],
      "expected_directional_changes": [
        "change_lipophilicity",
        "change_local_electronics"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2CH3",
          "to": "R-CF2CH3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_106",
      "strategy_name": "selected carbon-bound H substituent site -> C-CF2H; difluoromethyl installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "difluoromethyl_installation",
      "required_motif": [
        "uniquely selected carbon-bound H substituent site"
      ],
      "edit_instruction": "Replace the selected H by a CF2H substituent.",
      "property_liability_or_mechanism": [
        "adds a compact fluoroalkyl group with distinctive lipophilicity and weak donor character"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "bounded hydrophobe growth is desired at that specific site"
      ],
      "preserve_constraints": [
        "preserve all other substitution and attachment mapping"
      ],
      "expected_directional_changes": [
        "change_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-H",
          "to": "Ar-CF2H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_107",
      "strategy_name": "selected carbon-bound H substituent site -> C-CF3; trifluoromethyl installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "trifluoromethyl_installation",
      "required_motif": [
        "uniquely selected carbon-bound H substituent site"
      ],
      "edit_instruction": "Replace the selected H by CF3.",
      "property_liability_or_mechanism": [
        "adds a strongly lipophilic electron-withdrawing substituent"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the parent is below the local lipophilicity optimum"
      ],
      "preserve_constraints": [
        "preserve all other substitution"
      ],
      "expected_directional_changes": [
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "metabolic_toxicity"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-H",
          "to": "Ar-CF3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_108",
      "strategy_name": "methyl substituent -CH3 -> trifluoromethyl -CF3 at the same carbon skeleton site; methyl fluorination",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "methyl_to_CF3",
      "required_motif": [
        "methyl substituent -CH3"
      ],
      "edit_instruction": "Replace all three methyl hydrogens by fluorine.",
      "property_liability_or_mechanism": [
        "strongly changes lipophilicity and local electronics without adding carbon"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the same carbon attachment must be retained"
      ],
      "preserve_constraints": [
        "preserve carbon skeleton and attachment atom"
      ],
      "expected_directional_changes": [
        "increase_cLogP",
        "change_local_electronics"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CH3",
          "to": "Ar-CF3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_109",
      "strategy_name": "isopropyl substituent -CH(CH3)2 -> 1,1-difluoroethyl -CF2CH3; skeleton-changing whole-substituent replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "whole_substituent_replacement",
      "required_motif": [
        "isopropyl substituent -CH(CH3)2"
      ],
      "edit_instruction": "Replace the complete isopropyl substituent by 1,1-difluoroethyl.",
      "property_liability_or_mechanism": [
        "changes carbon skeleton, shape, lipophilicity, and electronics"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the hydrophobic substituent is shape-tolerant"
      ],
      "preserve_constraints": [
        "preserve only the parent attachment atom"
      ],
      "expected_directional_changes": [
        "change_lipophilicity",
        "change_three_dimensional_shape"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH(CH3)2",
          "to": "R-CF2CH3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_110",
      "strategy_name": "aryl H adjacent to a basic nitrogen motif -> F; local electronic fluorination",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "fluorine_installation",
      "required_motif": [
        "aryl H adjacent to a basic nitrogen motif"
      ],
      "edit_instruction": "Replace the uniquely selected adjacent aryl H by F.",
      "property_liability_or_mechanism": [
        "local inductive fluorination can attenuate nearby basicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the fluorine position is electronically coupled to the basic center"
      ],
      "preserve_constraints": [
        "preserve basic nitrogen and ring attachments"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "basic-N-adjacent Ar-H",
          "to": "basic-N-adjacent Ar-F"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_111",
      "strategy_name": "aryl H adjacent to an acidic motif -> F; local electronic fluorination",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "fluorine_installation",
      "required_motif": [
        "aryl H adjacent to an acidic motif"
      ],
      "edit_instruction": "Replace the uniquely selected acid-adjacent aryl H by F.",
      "property_liability_or_mechanism": [
        "inductive fluorination can shift acidic pKa and therefore the neutral/anionic fraction"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the selected site is electronically coupled to the acidic group"
      ],
      "preserve_constraints": [
        "preserve the acidic motif and all external ring attachments"
      ],
      "expected_directional_changes": [
        "shift_acidic_pKa"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "charge_fraction_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "acid-adjacent Ar-H",
          "to": "acid-adjacent Ar-F"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_112",
      "strategy_name": "aryl H adjacent to a strongly polar neutral motif -> F; local hydrogen-bond-strength and electronic tuning",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "fluorine_installation",
      "required_motif": [
        "aryl H adjacent to a strongly polar neutral motif"
      ],
      "edit_instruction": "Replace the uniquely selected adjacent aryl H by F.",
      "property_liability_or_mechanism": [
        "fluorine can modulate neighboring H-bond basicity and local dipole"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the fluorine site is electronically coupled to the polar group"
      ],
      "preserve_constraints": [
        "preserve the polar motif and ring attachment pattern"
      ],
      "expected_directional_changes": [
        "tune_local_Hbond_strength"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "polar-group-adjacent Ar-H",
          "to": "polar-group-adjacent Ar-F"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_113",
      "strategy_name": "urea R-NH-C(O)-NH-R' -> N-cyanoguanidine R-NH-C(=N-CN)-NH-R' with both terminal attachments preserved; noncyclic isosteric replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "noncyclic_bioisostere",
      "required_motif": [
        "1,3-disubstituted urea R-NH-C(O)-NH-R'"
      ],
      "edit_instruction": "Replace the urea carbonyl center with the mapped N-cyanoguanidine center while preserving both terminal N attachments.",
      "property_liability_or_mechanism": [
        "changes donor count, acceptor strength, tautomerism, and basicity"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "both urea terminal attachments must be retained"
      ],
      "preserve_constraints": [
        "preserve both terminal N-R identities and do not attach through the nitrile carbon"
      ],
      "expected_directional_changes": [
        "change_HBD_HBA_count_and_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "pKa_shift",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-NH-C(O)-NH-R'",
          "to": "R-NH-C(=N-CN)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_114",
      "strategy_name": "phenol Ar-OH -> aryl-CF2H at the phenolic substituent position; phenol-to-difluoromethyl bioisosteric replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "permeability_proxy",
      "primary_edit_type": "functional_group_bioisostere",
      "required_motif": [
        "phenol Ar-OH"
      ],
      "edit_instruction": "Replace phenolic OH with CF2H at the identical aromatic position.",
      "property_liability_or_mechanism": [
        "removes the phenolic HBA and changes donor strength, lipophilicity, and exposed polarity"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "a weak donor surrogate can replace phenol pharmacology"
      ],
      "preserve_constraints": [
        "preserve aromatic attachment position"
      ],
      "expected_directional_changes": [
        "reduce_exposed_polarity",
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-OH",
          "to": "Ar-CF2H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_115",
      "strategy_name": "amine-adjacent methylene C-CH2-N -> C-CF2-N; local difluoromethylene replacement",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "CH2_to_CF2",
      "required_motif": [
        "methylene directly adjacent to a basic amine"
      ],
      "edit_instruction": "Replace the amine-adjacent CH2 by CF2 while preserving both attachments.",
      "property_liability_or_mechanism": [
        "strong inductive fluorination can reduce amine basicity"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the CF2 geometry is compatible with binding"
      ],
      "preserve_constraints": [
        "preserve carbon skeleton and amine position"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "increase_neutral_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "conformational_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-NR2",
          "to": "R-CF2-NR2"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_116",
      "strategy_name": "aryl ortho-H beside an existing aryl NH donor -> F; local fluorination next to donor",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "fluorine_installation",
      "required_motif": [
        "aryl ortho-H beside an existing aryl NH donor"
      ],
      "edit_instruction": "Replace the ortho-H by F without modifying the NH donor.",
      "property_liability_or_mechanism": [
        "local fluorine can alter donor strength, conformation, and lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the ortho position is uniquely mapped"
      ],
      "preserve_constraints": [
        "preserve NH donor and all external ring attachments"
      ],
      "expected_directional_changes": [
        "tune_local_Hbond_strength"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "o-H-Ar-NH-R",
          "to": "o-F-Ar-NH-R"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_117",
      "strategy_name": "aryl methoxy Ar-OCH3 -> aryl difluoromethoxy Ar-OCF2H; methoxy fluorination",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "methyl_fluorination",
      "required_motif": [
        "aryl methoxy Ar-OCH3"
      ],
      "edit_instruction": "Replace the methoxy methyl CH3 by CF2H.",
      "property_liability_or_mechanism": [
        "changes ether basicity, dipole, lipophilicity, and metabolic susceptibility"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the methoxy attachment and oxygen are required or preferred"
      ],
      "preserve_constraints": [
        "preserve Ar-O attachment"
      ],
      "expected_directional_changes": [
        "change_lipophilicity",
        "tune_HBA_strength"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-OCH3",
          "to": "Ar-OCF2H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_118",
      "strategy_name": "aryl methyl sulfone Ar-SO2CH3 -> aryl difluoromethyl sulfone Ar-SO2CF2H; methyl-sulfone fluorination",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "methyl_fluorination",
      "required_motif": [
        "aryl methyl sulfone Ar-SO2CH3"
      ],
      "edit_instruction": "Replace the sulfone methyl CH3 by CF2H.",
      "property_liability_or_mechanism": [
        "changes sulfone-adjacent electronics and lipophilicity without removing SO2"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the sulfone pharmacophore must remain"
      ],
      "preserve_constraints": [
        "preserve Ar-SO2 attachment"
      ],
      "expected_directional_changes": [
        "change_lipophilicity",
        "change_local_electronics"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-SO2CH3",
          "to": "Ar-SO2CF2H"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_119",
      "strategy_name": "monosubstituted phenyl ring -> 2-pyrimidinyl ring preserving external attachment; whole-ring aza replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "whole_ring_aza_replacement",
      "required_motif": [
        "monosubstituted phenyl ring"
      ],
      "edit_instruction": "Replace phenyl by 2-pyrimidinyl at the same external attachment.",
      "property_liability_or_mechanism": [
        "adds two ring HBAs and lowers lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "added polarity serves a defined pKa, solubility, or binding objective"
      ],
      "preserve_constraints": [
        "preserve the single external attachment identity"
      ],
      "expected_directional_changes": [
        "increase_HBA_count",
        "decrease_cLogP"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-phenyl",
          "to": "R-2-pyrimidinyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_120",
      "strategy_name": "monosubstituted phenyl ring -> 3-pyridazinyl ring preserving external attachment; whole-ring aza replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "whole_ring_aza_replacement",
      "required_motif": [
        "monosubstituted phenyl ring"
      ],
      "edit_instruction": "Replace phenyl by 3-pyridazinyl at the same external attachment.",
      "property_liability_or_mechanism": [
        "adds two adjacent ring nitrogens and lowers lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "added acceptor polarity has a defined compensating benefit"
      ],
      "preserve_constraints": [
        "preserve the external attachment identity"
      ],
      "expected_directional_changes": [
        "increase_HBA_count",
        "decrease_cLogP"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-phenyl",
          "to": "R-3-pyridazinyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_121",
      "strategy_name": "monosubstituted phenyl ortho-CH -> N; phenyl-to-2-pyridyl CH-to-N insertion",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_CH_to_N",
      "required_motif": [
        "monosubstituted phenyl ortho-CH"
      ],
      "edit_instruction": "Replace the ortho ring CH by N.",
      "property_liability_or_mechanism": [
        "adds an HBA, lowers lipophilicity, and changes local electronics"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the ortho N serves a defined pKa, IMHB, solubility, or binding purpose"
      ],
      "preserve_constraints": [
        "preserve the phenyl external attachment"
      ],
      "expected_directional_changes": [
        "increase_HBA_count",
        "decrease_cLogP"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "monosubstituted phenyl",
          "to": "2-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_122",
      "strategy_name": "monosubstituted phenyl meta-CH -> N; phenyl-to-3-pyridyl CH-to-N insertion",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_CH_to_N",
      "required_motif": [
        "monosubstituted phenyl meta-CH"
      ],
      "edit_instruction": "Replace the meta ring CH by N.",
      "property_liability_or_mechanism": [
        "adds an HBA and changes lipophilicity/electronics"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the meta N has a defined compensating design purpose"
      ],
      "preserve_constraints": [
        "preserve the external attachment"
      ],
      "expected_directional_changes": [
        "increase_HBA_count",
        "decrease_cLogP"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "monosubstituted phenyl",
          "to": "3-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_123",
      "strategy_name": "monosubstituted phenyl para-CH -> N; phenyl-to-4-pyridyl CH-to-N insertion",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_CH_to_N",
      "required_motif": [
        "monosubstituted phenyl para-CH"
      ],
      "edit_instruction": "Replace the para ring CH by N.",
      "property_liability_or_mechanism": [
        "adds an HBA and changes lipophilicity/electronics"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the para N has a defined compensating design purpose"
      ],
      "preserve_constraints": [
        "preserve the external attachment"
      ],
      "expected_directional_changes": [
        "increase_HBA_count",
        "decrease_cLogP"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "monosubstituted phenyl",
          "to": "4-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_124",
      "strategy_name": "2-pyridyl ring N -> CH; 2-pyridyl-to-phenyl N-to-CH deletion",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_N_to_CH",
      "required_motif": [
        "2-pyridyl ring with fixed external attachment"
      ],
      "edit_instruction": "Replace the ring N by CH to give the corresponding phenyl.",
      "property_liability_or_mechanism": [
        "removes an exposed HBA and increases lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "ring N is not required for binding, pKa control, or solubility"
      ],
      "preserve_constraints": [
        "preserve external attachment identity"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-pyridyl",
          "to": "phenyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_125",
      "strategy_name": "3-pyridyl ring N -> CH; 3-pyridyl-to-phenyl N-to-CH deletion",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_N_to_CH",
      "required_motif": [
        "3-pyridyl ring with fixed external attachment"
      ],
      "edit_instruction": "Replace the ring N by CH.",
      "property_liability_or_mechanism": [
        "removes an HBA and increases lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "ring N is nonessential"
      ],
      "preserve_constraints": [
        "preserve external attachment identity"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "3-pyridyl",
          "to": "phenyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_126",
      "strategy_name": "4-pyridyl ring N -> CH; 4-pyridyl-to-phenyl N-to-CH deletion",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_N_to_CH",
      "required_motif": [
        "4-pyridyl ring with fixed external attachment"
      ],
      "edit_instruction": "Replace the ring N by CH.",
      "property_liability_or_mechanism": [
        "removes an HBA and increases lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "ring N is nonessential"
      ],
      "preserve_constraints": [
        "preserve external attachment identity"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "4-pyridyl",
          "to": "phenyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_127",
      "strategy_name": "2-pyridyl ring N -> 3-pyridyl ring N with fixed external attachment; ring-N relocation",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_N_relocation",
      "required_motif": [
        "2-pyridyl ring with one fixed external attachment"
      ],
      "edit_instruction": "Move ring N from position 2 to position 3.",
      "property_liability_or_mechanism": [
        "changes HBA vector, local electronics, and potential IMHB without changing heteroatom count"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the external attachment is fixed and N position is the only edited variable"
      ],
      "preserve_constraints": [
        "preserve ring size and external attachment identity"
      ],
      "expected_directional_changes": [
        "relocate_HBA_vector"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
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
      "strategy_id": "CACO2_PERM_128",
      "strategy_name": "2-pyridyl ring N -> 4-pyridyl ring N with fixed external attachment; ring-N relocation",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_N_relocation",
      "required_motif": [
        "2-pyridyl ring with one fixed external attachment"
      ],
      "edit_instruction": "Move ring N from position 2 to position 4.",
      "property_liability_or_mechanism": [
        "changes HBA vector and local electronics"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the external attachment remains fixed"
      ],
      "preserve_constraints": [
        "preserve ring size and external attachment identity"
      ],
      "expected_directional_changes": [
        "relocate_HBA_vector"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-pyridyl",
          "to": "4-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_129",
      "strategy_name": "3-pyridyl ring N -> 4-pyridyl ring N with fixed external attachment; ring-N relocation",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_N_relocation",
      "required_motif": [
        "3-pyridyl ring with one fixed external attachment"
      ],
      "edit_instruction": "Move ring N from position 3 to position 4.",
      "property_liability_or_mechanism": [
        "changes HBA vector and local electronics without changing heteroatom count"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the external attachment remains fixed"
      ],
      "preserve_constraints": [
        "preserve ring size and external attachment identity"
      ],
      "expected_directional_changes": [
        "relocate_HBA_vector"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "3-pyridyl",
          "to": "4-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_130",
      "strategy_name": "primary amine C-NH2 -> C-H; primary-amine deletion",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional_group_deletion",
      "required_motif": [
        "nonessential primary amine C-NH2"
      ],
      "edit_instruction": "Replace the selected primary amine by H.",
      "property_liability_or_mechanism": [
        "removes HBD/HBA/basic charge liability and strongly lowers polarity"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the amine is not required for potency, solubility, or uptake"
      ],
      "preserve_constraints": [
        "retain the underlying carbon skeleton"
      ],
      "expected_directional_changes": [
        "reduce_HBD_count",
        "reduce_basic_charge_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-NH2",
          "to": "R-CH3"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_131",
      "strategy_name": "nitrile C-CN -> C-Cl at the same substituent site; nitrile-to-chloride replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "nitrile C-CN at a nonessential substituent site"
      ],
      "edit_instruction": "Replace nitrile by chlorine at the same attachment site.",
      "property_liability_or_mechanism": [
        "removes a strong HBA/dipole and increases hydrophobic character"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "nitrile is not a required binding interaction"
      ],
      "preserve_constraints": [
        "preserve the substituent attachment position"
      ],
      "expected_directional_changes": [
        "reduce_HBA_count",
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CN",
          "to": "Ar-Cl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_132",
      "strategy_name": "primary amine C-NH2 -> C-OH; amine-to-alcohol replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "functional_group_replacement",
      "required_motif": [
        "primary amine C-NH2"
      ],
      "edit_instruction": "Replace the primary amino substituent by hydroxyl at the same carbon.",
      "property_liability_or_mechanism": [
        "removes basic charge while retaining a compact donor/acceptor"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "cationic amine recognition is dispensable"
      ],
      "preserve_constraints": [
        "preserve carbon skeleton and attachment"
      ],
      "expected_directional_changes": [
        "decrease_basic_pKa",
        "reduce_charged_fraction"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-NH2",
          "to": "R-CH2-OH"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_133",
      "strategy_name": "carbon-bound bromide C-Br -> C-Cl at the same site; halogen replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "halogen_replacement",
      "required_motif": [
        "carbon-bound bromide C-Br"
      ],
      "edit_instruction": "Replace Br by Cl at the identical carbon.",
      "property_liability_or_mechanism": [
        "reduces halogen size and tunes lipophilicity/polarizability"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "Br is not making a size-specific interaction"
      ],
      "preserve_constraints": [
        "preserve the exact substitution site"
      ],
      "expected_directional_changes": [
        "change_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-Br",
          "to": "R-Cl"
        }
      ]
    },
    {
      "strategy_id": "CACO2_PERM_134",
      "strategy_name": "isopropyl substituent -> tert-butyl substituent at the same attachment atom; hydrophobe expansion",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "hydrophobe_expansion",
      "required_motif": [
        "isopropyl substituent"
      ],
      "edit_instruction": "Replace isopropyl by tert-butyl at the same attachment atom.",
      "property_liability_or_mechanism": [
        "bounded hydrophobe growth tests whether membrane partitioning remains below its local optimum"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "solubility and lipophilicity headroom are present"
      ],
      "preserve_constraints": [
        "preserve the substituent attachment atom"
      ],
      "expected_directional_changes": [
        "increase_cLogP"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "hERG_risk"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH(CH3)2",
          "to": "R-C(CH3)3"
        }
      ]
    }
  ]
}
```