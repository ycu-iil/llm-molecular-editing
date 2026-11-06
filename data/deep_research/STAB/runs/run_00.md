## 1. Compact research and operation audit

search_scope: human-liver-microsomal oxidative, hydrolytic, conjugative, soft-spot, matched-pair, bioisostere, isotope, steric/electronic, ring/linker/topology, ionization/lipophilicity, metabolic-switching, and assay-confounding evidence; primary medicinal-chemistry, metabolism, ADME, and assay-method sources prioritized
sources: sources_included=27; sources_used_directly=22; full_primary_results_examined=0
operations: seed_parents_accounted=13/13; regression_anchors_accounted=0/0; prompt_seed_children_audited=105; discovered_operations_audited=9; explicit_seed_alternatives_registered=yes; resolved_no_atomic_child_directives=[STAB-OPEN-003, STAB-OPEN-010, STAB-OPEN-013]; all_prompt_seed_targeted_searches_completed=yes
retained: higher_level_ids=[HLM_STAB_001,HLM_STAB_002,HLM_STAB_003,HLM_STAB_004,HLM_STAB_005,HLM_STAB_006,HLM_STAB_007,HLM_STAB_008]; retained_higher_level=8; concrete_retained=94; concrete_retained_by_evidence_basis={direct_HLM:0,metabolism_proxy:1,physicochemical_rationale:2,medicinal_chemistry_heuristic:18,mechanistic_hypothesis:73}
disposition: concrete_candidates_examined=114; exact_operational_duplicates_merged=9; excluded_chemically_invalid=0; excluded_mechanistically_indefensible=0; excluded_evidence_unverified=11; excluded_out_of_scope=0
higher_level_without_concrete: 0
final_expansion_new_operations: 0
candidate_equation: 114 = 94 + 9 + 0 + 0 + 11 + 0
source_reconciliation: sources_included=27; sources_used_directly=22; evidence-table row count=27; supported_strategy_id union count=102; frozen_strategy_id count=102; unsupported_frozen_strategy_ids=[]; unknown_supported_strategy_ids=[]
source_exclusion_audit: blocked_sources=9; overlaps_detected=0; blocked_sources_used=0
untracked_screening: broad discovery, citation-result screening, and rejected-result counts before evidence-table inclusion were not prospectively tracked; search_limitations: no source reached full-primary-result examination, so direct_HLM=0; several primary sources were available only as abstracts/result excerpts and a small number have incomplete bibliographic metadata; no-atomic-child directives=[STAB-OPEN-003,STAB-OPEN-010,STAB-OPEN-013]

| operation_id | atomic_operation | disposition | final_ref |
| ------------ | ---------------- | ----------- | --------- |
| STAB-SEED-01.01 | oxidation-prone aryl C-H -> aryl C-F; H-to-F substitution | retained_strategy_id | HLM_STAB_009 |
| STAB-SEED-01.02 | oxidation-prone aryl C-H -> aryl C-Cl; H-to-Cl substitution | retained_strategy_id | HLM_STAB_010 |
| STAB-SEED-01.03 | oxidation-prone aryl C-H -> aryl C-CN; H-to-CN substitution | retained_strategy_id | HLM_STAB_011 |
| STAB-SEED-01.04 | ortho phenyl C-H -> ortho pyridyl N; ring-carbon-to-nitrogen replacement | retained_strategy_id | HLM_STAB_012 |
| STAB-SEED-01.05 | meta phenyl C-H -> meta pyridyl N; ring-carbon-to-nitrogen replacement | retained_strategy_id | HLM_STAB_013 |
| STAB-SEED-01.06 | para phenyl C-H -> para pyridyl N; ring-carbon-to-nitrogen replacement | retained_strategy_id | HLM_STAB_014 |
| STAB-SEED-01.07 | electron-rich disubstituted phenyl -> attachment-matched pyridyl; aryl-to-heteroaryl replacement | retained_strategy_id | HLM_STAB_015 |
| STAB-SEED-01.08 | electron-rich disubstituted phenyl -> attachment-matched pyrimidyl; aryl-to-heteroaryl replacement | retained_strategy_id | HLM_STAB_016 |
| STAB-SEED-02.01 | benzylic Ar-CH2-R -> Ar-CF2-R; benzylic carbon fluorination | retained_strategy_id | HLM_STAB_017 |
| STAB-SEED-02.02 | benzylic Ar-CH2-R -> Ar-C(CH3)2-R; geminal methyl substitution | retained_strategy_id | HLM_STAB_018 |
| STAB-SEED-02.03 | benzylic Ar-CH2-R -> Ar-C(=O)-R; methylene-to-carbonyl replacement | retained_strategy_id | HLM_STAB_019 |
| STAB-SEED-02.04 | benzylic Ar-CH2-R -> Ar-O-R; methylene-to-oxygen replacement | retained_strategy_id | HLM_STAB_020 |
| STAB-SEED-02.05 | benzylic Ar-CH2-R -> Ar-NH-R; methylene-to-nitrogen replacement | retained_strategy_id | HLM_STAB_021 |
| STAB-SEED-02.06 | benzylic Ar-CH2-R -> attachment-matched 1,1-disubstituted cyclopropane; cyclopropyl replacement | retained_strategy_id | HLM_STAB_022 |
| STAB-SEED-02.07 | benzylic Ar-CH2-R -> Ar-R; benzylic-center deletion | retained_strategy_id | HLM_STAB_023 |
| STAB-SEED-03.01 | allylic C-H -> allylic C-F; fluorination | retained_strategy_id | HLM_STAB_024 |
| STAB-SEED-03.02 | aliphatic C-H -> aliphatic C-F; fluorination | retained_strategy_id | HLM_STAB_025 |
| STAB-SEED-03.03 | allylic C-H -> allylic C-D; deuterium substitution | retained_strategy_id | HLM_STAB_026 |
| STAB-SEED-03.04 | aliphatic C-H -> aliphatic C-D; deuterium substitution | retained_strategy_id | HLM_STAB_027 |
| STAB-SEED-03.05 | linear allylic chain -> branched allylic chain; branching | retained_strategy_id | HLM_STAB_028 |
| STAB-SEED-03.06 | linear aliphatic chain -> branched aliphatic chain; branching | retained_strategy_id | HLM_STAB_029 |
| STAB-SEED-03.07 | allylic CH2 -> allylic CH(CH3); mono-methyl substitution | retained_strategy_id | HLM_STAB_030 |
| STAB-SEED-03.08 | aliphatic CH2 -> aliphatic CH(CH3); mono-methyl substitution | retained_strategy_id | HLM_STAB_031 |
| STAB-SEED-03.09 | three-carbon allylic segment -> attachment-matched cyclopropyl segment; cyclization | retained_strategy_id | HLM_STAB_032 |
| STAB-SEED-03.10 | n-propyl segment -> attachment-matched cyclopropyl segment; cyclization | retained_strategy_id | HLM_STAB_033 |
| STAB-SEED-03.11 | allylic methylene segment -> one-carbon-shorter unsaturated segment; carbon deletion | retained_strategy_id | HLM_STAB_034 |
| STAB-SEED-03.12 | aliphatic methylene segment -> one-carbon-shorter saturated segment; carbon deletion | retained_strategy_id | HLM_STAB_035 |
| STAB-SEED-04.01 | aryl O-CH2-R ether -> aryl CH2-R analogue; oxygen-to-carbon linkage replacement | retained_strategy_id | HLM_STAB_036 |
| STAB-SEED-04.02 | aryl O-CH3 ether -> aryl O-CF3 ether; methyl-to-trifluoromethyl substitution | retained_strategy_id | HLM_STAB_037 |
| STAB-SEED-04.03 | O-alkyl ether -> attachment-matched O-cycloalkyl ether; alkyl-to-cycloalkyl substitution | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-04.04 | aryl O-alkyl ether -> aryl O-C(=O)-NH-alkyl carbamate; ether-to-carbamate replacement | retained_strategy_id | HLM_STAB_038 |
| STAB-SEED-04.05 | aryl O-alkyl ether -> aryl O-pyridyl ether; alkyl-to-heteroaryl substitution | retained_strategy_id | HLM_STAB_039 |
| STAB-SEED-05.01 | acyclic N-alkyl amine -> attachment-matched azetidine; ring closure | retained_strategy_id | HLM_STAB_040 |
| STAB-SEED-05.02 | acyclic N-alkyl amine -> attachment-matched pyrrolidine; ring closure | retained_strategy_id | HLM_STAB_041 |
| STAB-SEED-05.03 | N-ethyl amine -> N-isopropyl amine; alpha-carbon branching | retained_strategy_id | HLM_STAB_042 |
| STAB-SEED-05.04 | N-alkyl amine -> attachment-matched amide; amine-to-amide replacement | retained_strategy_id | HLM_STAB_043 |
| STAB-SEED-05.05 | N-alkyl amine -> attachment-matched carbamate; amine-to-carbamate replacement | retained_strategy_id | HLM_STAB_044 |
| STAB-SEED-05.06 | N-alkyl amine -> attachment-matched sulfonamide; amine-to-sulfonamide replacement | retained_strategy_id | HLM_STAB_045 |
| STAB-SEED-05.07 | N-alkyl amine -> dealkylated amine; N-substituent deletion | retained_strategy_id | HLM_STAB_046 |
| STAB-SEED-06.01 | oxidation-prone aminoalkyl substituent -> hydrogen or direct scaffold bond; aminoalkyl deletion | retained_strategy_id | HLM_STAB_047 |
| STAB-SEED-06.02 | basic aminoalkyl beta-C-H -> beta-C-F; beta-fluorination | retained_strategy_id | HLM_STAB_048 |
| STAB-SEED-06.03 | piperidine ring CH2 -> morpholine ring O; ring-carbon-to-oxygen replacement | retained_strategy_id | HLM_STAB_049 |
| STAB-SEED-06.04 | amine-adjacent alpha-CH2 -> alpha-CH(CH3); mono-methyl substitution | retained_strategy_id | HLM_STAB_050 |
| STAB-SEED-06.05 | amine-adjacent alpha-CH2 -> alpha-C(CH3)2; geminal methyl substitution | retained_strategy_id | HLM_STAB_051 |
| STAB-SEED-06.06 | tertiary amine N-C bond -> N-O-C hydroxylamine bond; atom-insertion isosteric replacement | retained_strategy_id | HLM_STAB_052 |
| STAB-SEED-07.01 | ester R-C(=O)-O-R' -> amide R-C(=O)-NH-R'; ester-to-amide replacement | retained_strategy_id | HLM_STAB_053 |
| STAB-SEED-07.02 | ester R-C(=O)-O-R' -> carbamate R-O-C(=O)-NH-R'; ester-to-carbamate replacement | retained_strategy_id | HLM_STAB_054 |
| STAB-SEED-07.03 | ester-linked flanks -> attachment-matched ether; ester-to-ether replacement | retained_strategy_id | HLM_STAB_055 |
| STAB-SEED-07.04 | ester R-C(=O)-O-R' -> ketone R-C(=O)-R'; ester-to-ketone replacement | retained_strategy_id | HLM_STAB_056 |
| STAB-SEED-07.05 | ester-linked flanks -> 3,5-disubstituted 1,2,4-oxadiazole; heteroaromatic bioisosteric replacement | retained_strategy_id | HLM_STAB_057 |
| STAB-SEED-07.06 | ester-linked flanks -> 1,4-disubstituted 1,2,3-triazole; heteroaromatic bioisosteric replacement | retained_strategy_id | HLM_STAB_058 |
| STAB-SEED-08.01 | secondary amide N-H -> N-methyl amide; amide N-methyl steric shielding | retained_strategy_id | HLM_STAB_059 |
| STAB-SEED-08.02 | N-H carbamate -> N-methyl carbamate; carbamate N-methyl steric shielding | retained_strategy_id | HLM_STAB_060 |
| STAB-SEED-08.03 | secondary amide N-H -> N-(2,2,2-trifluoroethyl) amide; electron-withdrawing N-substitution | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.04 | alkyl carbamate O-alkyl -> O-CH2CF3 carbamate; electron-withdrawing O-substitution | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.05 | amide R-C(=O)-NH-R' -> reverse amide R-NH-C(=O)-R'; amide-bond reversal | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.06 | amide-linked flanks -> 3,5-disubstituted 1,2,4-oxadiazole; amide-to-heteroaromatic replacement | retained_strategy_id | HLM_STAB_061 |
| STAB-SEED-08.07 | amide-linked flanks -> 1,4-disubstituted 1,2,3-triazole; amide-to-heteroaromatic replacement | retained_strategy_id | HLM_STAB_062 |
| STAB-SEED-08.08 | carbamate-linked flanks -> 3,5-disubstituted 1,2,4-oxadiazole; carbamate-to-heteroaromatic replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.09 | carbamate-linked flanks -> 1,4-disubstituted 1,2,3-triazole; carbamate-to-heteroaromatic replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.10 | amide linker R-C(=O)-NH-R' -> direct R-R' bond; amide-unit deletion | retained_strategy_id | HLM_STAB_063 |
| STAB-SEED-08.11 | carbamate linker R-O-C(=O)-NH-R' -> direct attachment-matched bond; carbamate-unit deletion | retained_strategy_id | HLM_STAB_064 |
| STAB-SEED-09.01 | thioether R-S-R' -> sulfone R-S(=O)2-R'; sulfur oxidation-state replacement | retained_strategy_id | HLM_STAB_065 |
| STAB-SEED-09.02 | thioether R-S-R' -> sulfoxide R-S(=O)-R'; sulfur oxidation-state replacement | retained_strategy_id | HLM_STAB_066 |
| STAB-SEED-09.03 | thioether R-S-R' -> ether R-O-R'; sulfur-to-oxygen replacement | retained_strategy_id | HLM_STAB_067 |
| STAB-SEED-09.04 | thioether R-S-R' -> methylene-linked R-CH2-R'; sulfur-to-carbon replacement | retained_strategy_id | HLM_STAB_068 |
| STAB-SEED-10.01 | phenol Ar-OH -> arene Ar-H; phenolic hydroxyl deletion | retained_strategy_id | HLM_STAB_069 |
| STAB-SEED-10.02 | catechol Ar-(OH)2 -> arene Ar-H2; catechol hydroxyl deletion | retained_strategy_id | HLM_STAB_070 |
| STAB-SEED-10.03 | aniline Ar-NH2 -> arene Ar-H; amino-group deletion | retained_strategy_id | HLM_STAB_071 |
| STAB-SEED-10.04 | phenol Ar-OH -> anisole Ar-OCH3; O-methyl masking | retained_strategy_id | HLM_STAB_072 |
| STAB-SEED-10.05 | catechol Ar-(OH)2 -> monomethyl ether Ar-OH/OCH3; selective O-methyl masking | retained_strategy_id | HLM_STAB_073 |
| STAB-SEED-10.06 | aniline Ar-NH2 -> acetanilide Ar-NHCOCH3; N-acetyl masking | retained_strategy_id | HLM_STAB_074 |
| STAB-SEED-10.07 | ortho-unsubstituted phenol -> ortho-methyl phenol; steric shielding | retained_strategy_id | HLM_STAB_075 |
| STAB-SEED-10.08 | unshielded catechol -> flank-methyl catechol; steric shielding | retained_strategy_id | HLM_STAB_076 |
| STAB-SEED-10.09 | ortho-unsubstituted aniline -> ortho-methyl aniline; steric shielding | retained_strategy_id | HLM_STAB_077 |
| STAB-SEED-10.10 | hydroxyphenyl ring C-H -> hydroxy-pyridyl ring N; ring-carbon-to-nitrogen replacement | retained_strategy_id | HLM_STAB_078 |
| STAB-SEED-10.11 | dihydroxyphenyl ring C-H -> dihydroxy-pyridyl ring N; ring-carbon-to-nitrogen replacement | retained_strategy_id | HLM_STAB_079 |
| STAB-SEED-10.12 | aminophenyl ring C-H -> aminopyridyl ring N; ring-carbon-to-nitrogen replacement | retained_strategy_id | HLM_STAB_080 |
| STAB-SEED-10.13 | phenol Ar-OH -> 2-pyridone attachment-matched bioisostere; phenol bioisosteric replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.14 | catechol ring -> attachment-matched 1,3-benzodioxole; catechol masking by methylene acetal | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.15 | aniline Ar-NH2 -> attachment-matched 1-aminonorbornane; aniline bioisosteric replacement | retained_strategy_id | HLM_STAB_081 |
| STAB-SEED-11.01 | terminal flexible alkyl side chain -> one-carbon-shorter alkyl side chain; chain shortening | retained_strategy_id | HLM_STAB_082 |
| STAB-SEED-11.02 | methylene-containing linker -> one-methylene-shorter linker; linker shortening | retained_strategy_id | HLM_STAB_083 |
| STAB-SEED-11.03 | terminal flexible alkyl side chain -> one-carbon-shorter alkyl side chain; carbon deletion | exact_duplicate_of | HLM_STAB_082 |
| STAB-SEED-11.04 | methylene-containing linker -> one-methylene-shorter linker; carbon deletion | exact_duplicate_of | HLM_STAB_083 |
| STAB-SEED-11.05 | rotatable side-chain C-C single bond -> attachment-matched C=C bond; bond-order restriction | retained_strategy_id | HLM_STAB_084 |
| STAB-SEED-11.06 | rotatable linker C-C single bond -> attachment-matched C=C bond; bond-order restriction | retained_strategy_id | HLM_STAB_085 |
| STAB-SEED-11.07 | three-carbon side-chain segment -> attachment-matched cyclopropane; side-chain cyclization | retained_strategy_id | HLM_STAB_086 |
| STAB-SEED-11.08 | three-carbon linker segment -> attachment-matched cyclopropane; linker cyclization | retained_strategy_id | HLM_STAB_087 |
| STAB-SEED-11.09 | flexible side-chain segment -> attachment-matched fused indane-like segment; ring fusion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-11.10 | flexible linker segment -> attachment-matched fused bicyclic linker; ring fusion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-11.11 | rotatable side-chain C-C single bond -> defined E-alkene at same site; conformational restriction | exact_duplicate_of | HLM_STAB_084 |
| STAB-SEED-11.12 | rotatable linker C-C single bond -> defined E-alkene at same site; conformational restriction | exact_duplicate_of | HLM_STAB_085 |
| STAB-SEED-12.01 | attachment-matched cyclohexyl ring -> cyclopentyl ring; saturated-ring contraction | retained_strategy_id | HLM_STAB_088 |
| STAB-SEED-12.02 | attachment-matched piperidine ring -> pyrrolidine ring; saturated-heterocycle contraction | retained_strategy_id | HLM_STAB_089 |
| STAB-SEED-12.03 | attachment-matched cyclopentyl ring -> cyclohexyl ring; saturated-ring expansion | retained_strategy_id | HLM_STAB_090 |
| STAB-SEED-12.04 | attachment-matched pyrrolidine ring -> piperidine ring; saturated-heterocycle expansion | retained_strategy_id | HLM_STAB_091 |
| STAB-SEED-12.05 | cyclohexane ring CH2 -> tetrahydropyran ring O; ring-atom replacement | retained_strategy_id | HLM_STAB_092 |
| STAB-SEED-12.06 | piperidine ring CH2 -> morpholine ring O; ring-atom replacement | exact_duplicate_of | HLM_STAB_049 |
| STAB-SEED-12.07 | attachment-matched cyclohexyl ring -> bicyclo[3.1.0]hexyl ring; matched-ring replacement | retained_strategy_id | HLM_STAB_093 |
| STAB-SEED-12.08 | attachment-matched piperidine ring -> 3-azabicyclo[3.1.0]hexane; matched-ring replacement | retained_strategy_id | HLM_STAB_094 |
| STAB-SEED-13.01 | saturated carbocycle ring CH2 -> O-heterocycle ring O; carbon-to-heteroatom replacement | exact_duplicate_of | HLM_STAB_092 |
| STAB-SEED-13.02 | phenyl ring -> attachment-matched pyridyl ring; aryl-to-heteroaryl replacement | exact_duplicate_of | HLM_STAB_015 |
| STAB-SEED-13.03 | terminal n-alkyl chain -> one-carbon-shorter n-alkyl chain; alkyl trimming | exact_duplicate_of | HLM_STAB_082 |
| STAB-SEED-13.04 | terminal alkyl C-H -> alcohol C-OH; polar-group installation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-DISC-001 | tert-butyl group -> 1-(trifluoromethyl)cyclopropyl group; metabolically hardened group replacement | retained_strategy_id | HLM_STAB_095 |
| STAB-DISC-002 | morpholine -> 2,6-dimethylmorpholine; alpha-carbon steric shielding | retained_strategy_id | HLM_STAB_096 |
| STAB-DISC-003 | para-disubstituted phenyl -> 1,3-disubstituted bicyclo[1.1.1]pentane; aromatic-to-saturated bioisostere replacement | retained_strategy_id | HLM_STAB_097 |
| STAB-DISC-004 | bicyclo[1.1.1]pentane bridgehead C-H -> bridgehead C-F; bridgehead fluorination | retained_strategy_id | HLM_STAB_098 |
| STAB-DISC-005 | metabolism-sensitive stereocenter one enantiomer -> opposite enantiomer; stereochemical inversion | retained_strategy_id | HLM_STAB_099 |
| STAB-DISC-006 | thioether-adjacent alpha-CH2 -> alpha-CH(CH3); mono-methyl steric shielding | retained_strategy_id | HLM_STAB_100 |
| STAB-DISC-007 | saturated aza-ring CH2 -> Si(CH3)2; carbon-to-silicon ring-atom replacement | retained_strategy_id | HLM_STAB_101 |
| STAB-DISC-008 | aniline Ar-NH2 -> attachment-matched 1-aminonorbornane; aniline bioisosteric replacement | exact_duplicate_of | HLM_STAB_081 |
| STAB-DISC-009 | attachment-matched piperidine -> azetidine; saturated-heterocycle contraction | retained_strategy_id | HLM_STAB_102 |

## 2. Compact evidence

| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | ---------------------- | ------------ | ---------------------- | ---------- |
| S01 | Dossetter AG. *Bioorg Med Chem.* 2010;18:4405–4414. DOI 10.1016/j.bmc.2010.04.077. citeturn25search0turn25search19 | Primary HLM matched-pair/statistical study of small phenyl substituents; supports aryl soft-spot substitution and electronic blocking principles. [S01] | abstract/figure examined | HLM_STAB_001,HLM_STAB_002,HLM_STAB_009,HLM_STAB_010,HLM_STAB_011 | Abstract/result-level evidence; individual parent/child values and conditions were not verified, so no direct_HLM assignment. |
| S02 | Dossetter AG, Douglas A, O'Donnell CJ. *MedChemComm.* 2012;3:1164–1169. DOI 10.1039/C2MD20155K. citeturn21search0turn21search3 | Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial. [S02] | abstract/figure examined | HLM_STAB_002,HLM_STAB_006,HLM_STAB_012,HLM_STAB_013,HLM_STAB_014,HLM_STAB_015,HLM_STAB_016,HLM_STAB_049,HLM_STAB_078,HLM_STAB_079,HLM_STAB_080,HLM_STAB_089,HLM_STAB_090,HLM_STAB_091,HLM_STAB_092,HLM_STAB_093,HLM_STAB_094 | Supports the bounded heterocycle/ring-replacement family; not every named regioisomer or saturated-ring edit was an exact positive matched pair. |
| S03 | Dossetter AG. *MedChemComm.* 2012;3:1518–1525. DOI 10.1039/C2MD20226C. citeturn21search2turn21search4 | Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign. [S03] | abstract/figure examined | HLM_STAB_001,HLM_STAB_003,HLM_STAB_007,HLM_STAB_017,HLM_STAB_018,HLM_STAB_019,HLM_STAB_020,HLM_STAB_021,HLM_STAB_022,HLM_STAB_023,HLM_STAB_024,HLM_STAB_025,HLM_STAB_026,HLM_STAB_027,HLM_STAB_028,HLM_STAB_029,HLM_STAB_030,HLM_STAB_031,HLM_STAB_032,HLM_STAB_033,HLM_STAB_034,HLM_STAB_035,HLM_STAB_082,HLM_STAB_083,HLM_STAB_084,HLM_STAB_085,HLM_STAB_086,HLM_STAB_087 | Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims. |
| S04 | Lumley JA et al. *J Chem Inf Model.* 2020. DOI 10.1021/acs.jcim.0c00583. citeturn30search2turn30search6 | Primary ADME matched-molecular-pair knowledge-base study; supports transformation-led HLM optimization and the context dependence of descriptor changes. [S04] | abstract/figure examined | HLM_STAB_001,HLM_STAB_002,HLM_STAB_003,HLM_STAB_006,HLM_STAB_007 | Database-level transformation evidence; no exact HLM result was independently verified for individual cards. |
| S05 | Barnes-Seeman D et al. *ACS Med Chem Lett.* 2013. DOI 10.1021/ml400045j. citeturn3search12turn11search4 | Primary medicinal-chemistry study; tert-butyl oxidation was mitigated by 1-(trifluoromethyl)cyclopropyl replacement, with improved in-vitro/in-vivo metabolic stability across examples. [S05] | abstract/figure examined | HLM_STAB_003,HLM_STAB_095 | Exact full HLM tables and assay conditions were not examined; evidence is not upgraded to direct_HLM. |
| S06 | Gan X et al. *J Labelled Comp Radiopharm.* 2019;62:202–208. DOI 10.1002/jlcr.3716. citeturn28search1turn29search1 | Primary mouse, rat, and human microsome study of deuterated amlexanox; demonstrates that isotope blocking can fail because deuteration did not materially suppress CYP turnover. [S06] | abstract/figure examined | HLM_STAB_008,HLM_STAB_026,HLM_STAB_027 | Negative/context evidence rather than a universal benefit; metabolic switching and a non-rate-limiting C-H cleavage can nullify the isotope effect. |
| S07 | Hill B, Crich D. *ACS Med Chem Lett.* 2022. DOI 10.1021/acsmedchemlett.1c00713. citeturn28search2 | Primary amine-isostere study; an N,N,O-trisubstituted hydroxylamine analogue showed increased oxidative stability in HLM relative to an amine comparator. [S07] | abstract/figure examined | HLM_STAB_003,HLM_STAB_043,HLM_STAB_044,HLM_STAB_045,HLM_STAB_046,HLM_STAB_047,HLM_STAB_052 | Exact support is strongest for the hydroxylamine edit; amide/carbamate/sulfonamide/deletion cards use the demonstrated amine-oxidation liability mechanistically. |
| S08 | Nguyen ST et al. *Bioorg Med Chem.* 2015;23:2024–2034; PMID 25818767; DOI not independently verified. citeturn18search28turn20search3 | Primary SAR study; morpholine was identified as a microsomal oxidation liability and 2,6-dimethylmorpholine markedly improved liver-microsome stability. [S08] | abstract/figure examined | HLM_STAB_003,HLM_STAB_042,HLM_STAB_046,HLM_STAB_047,HLM_STAB_049,HLM_STAB_050,HLM_STAB_051,HLM_STAB_096 | Exact positive evidence is for the dimethylmorpholine series; other alpha-branching/deactivation cards are family-level mechanistic extrapolations. |
| S09 | Hewlett E et al. *Med Chem Res.* 2020;29:962–978. DOI 10.1007/s00044-020-02537-0. citeturn18search8turn29search3 | Primary HLM study; reducing a large saturated carbocycle from cyclododecyl toward smaller rings strongly increased +NADPH HLM half-life in the reported series, with no-NADPH controls supporting oxidative turnover. [S09] | abstract/figure examined | HLM_STAB_006,HLM_STAB_007,HLM_STAB_082,HLM_STAB_088,HLM_STAB_090,HLM_STAB_092 | Series-specific; ring contraction was favorable there, but the reverse ring-expansion card is retained only as a high-risk, site-dependent topology operation. |
| S10 | Subbaiah et al. *J Med Chem.* 2026. DOI 10.1021/acs.jmedchem.5c03656. citeturn29search2turn29search10 | Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series. [S10] | abstract/figure examined | HLM_STAB_006,HLM_STAB_007,HLM_STAB_084,HLM_STAB_085,HLM_STAB_086,HLM_STAB_087,HLM_STAB_093,HLM_STAB_094,HLM_STAB_097,HLM_STAB_098 | Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level. |
| S11 | Staveness D et al. *Chem.* 2019;5:215–226. DOI 10.1016/j.chempr.2018.10.017. citeturn18search18turn30search1 | Primary aniline-bioisostere study; 1-aminonorbornanes showed low oxidative processing in HLM/RLM and were proposed as aniline replacements. [S11] | abstract/figure examined | HLM_STAB_003,HLM_STAB_071,HLM_STAB_074,HLM_STAB_077,HLM_STAB_080,HLM_STAB_081 | Exact evidence is strongest for aminonorbornane replacement; deletion, masking, shielding, and aza-ring edits use the aniline-liability mechanism indirectly. |
| S12 | Landry ML, Trager R, Broccatelli F, Crawford JJ. *ACS Med Chem Lett.* 2022;13:727–733. DOI 10.1021/acsmedchemlett.2c00071. citeturn28search0turn29search0 | Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign. [S12] | abstract/figure examined | HLM_STAB_004,HLM_STAB_053,HLM_STAB_054,HLM_STAB_055,HLM_STAB_056,HLM_STAB_057,HLM_STAB_058,HLM_STAB_059,HLM_STAB_060,HLM_STAB_061,HLM_STAB_062,HLM_STAB_063,HLM_STAB_064 | Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair. |
| S13 | “Metabolism of sulfinpyrazone sulfide and sulfinpyrazone by human liver microsomes and cDNA-expressed cytochrome P450s.” Bibliographic details/DOI need verification. citeturn14search21 | Primary HLM/recombinant-CYP metabolism study establishing microsomal thioether S-oxidation. [S13] | abstract/figure examined | HLM_STAB_003,HLM_STAB_065,HLM_STAB_066,HLM_STAB_067,HLM_STAB_068,HLM_STAB_100 | Supports the sulfur-oxidation liability mechanistically; individual replacement operations were not tested as matched pairs. |
| S14 | D'Erasmo MP et al. *J Med Chem.* 2024;67:18204–18220. DOI 10.1021/acs.jmedchem.4c01510. citeturn30search0turn30search4 | Primary thioether-lipid medicinal-chemistry study; steric redesign around oxidizable sulfur-containing motifs supports alpha-site shielding. [S14] | abstract/figure examined | HLM_STAB_003,HLM_STAB_100 | Prodrug/lipid-like series; retained only as indirect mechanistic support transferable to ordinary small molecules with caution. |
| S15 | “Mono- and Difluorinated Saturated Heterocyclic Amines …” 2023. DOI 10.1002/chem.202301383. citeturn26search7 | Primary medicinal-chemistry study reporting pKa changes and improved intrinsic metabolic stability for many fluorinated saturated amines. [S15] | abstract/figure examined | HLM_STAB_024,HLM_STAB_025,HLM_STAB_048 | Strongest support is for fluorinated saturated amines; allylic and generic aliphatic fluorination remain context-dependent. |
| S16 | “Solution-Phase Parallel Synthesis of Hsp90 Inhibitors.” 2009. DOI 10.1021/cc900056d. citeturn27search5 | Primary medicinal-chemistry study with HLM/hepatocyte profiling; saturated N-heterocycle size/basicity changes, including azetidine-containing analogues, altered metabolic stability. [S16] | abstract/figure examined | HLM_STAB_040,HLM_STAB_041,HLM_STAB_089,HLM_STAB_091,HLM_STAB_102 | Target-series evidence; ring expansion is not intrinsically favorable and is retained as high-risk exploratory editing. |
| S17 | “Synthesis, Reactivity, Functionalization, and ADMET …” *J Am Chem Soc.* 2018. DOI 10.1021/jacs.8b03187. citeturn28search24 | Primary silicon medicinal-chemistry study including HLM stability of azasiline/silicon-containing analogues. [S17] | abstract/figure examined | HLM_STAB_101 | Narrow chemical class; carbon-to-silicon substitution can create new oxidation chemistry and is a special case. |
| S18 | Primary pyrrolone antimalarial study. *J Med Chem.* 2013. DOI 10.1021/jm400009c. citeturn18search15 | Microsomal metabolite evidence includes O-demethylation and increased turnover when UDPGA was added, supporting O-alkyl ether and microsome-enabled conjugation liabilities. [S18] | abstract/figure examined | HLM_STAB_005,HLM_STAB_036,HLM_STAB_037,HLM_STAB_038,HLM_STAB_039 | Supports source-motif mechanisms, not the exact replacement targets; conjugation depends on supplied cofactors and assay format. |
| S19 | Zimmermann SC et al. “Structure–Metabolism Relationships in the Glucuronidation of …” 2014; DOI not independently verified. citeturn14search3 | Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics. [S19] | abstract/figure examined | HLM_STAB_005,HLM_STAB_069,HLM_STAB_070,HLM_STAB_071,HLM_STAB_072,HLM_STAB_073,HLM_STAB_075,HLM_STAB_076,HLM_STAB_077,HLM_STAB_078,HLM_STAB_079 | Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays. |
| S20 | Baker JA et al. *ACS Med Chem Lett.* 2018. DOI 10.1021/acsmedchemlett.8b00259. citeturn1search3turn4search19 | Primary microsomal-stability analysis demonstrating stereochemistry-dependent metabolic stability in matched stereochemical compounds. [S20] | abstract/figure examined | HLM_STAB_099 | Stereochemical effects are highly series- and enzyme-binding-dependent; inversion has no guaranteed favorable direction. |
| S21 | Ulenberg S et al. *PLoS One.* 2015. DOI 10.1371/journal.pone.0122772. citeturn16search28 | Primary HLM stability/modeling study of arylpiperazines linking structural/physicochemical features to microsomal stability. [S21] | abstract/figure examined | HLM_STAB_006,HLM_STAB_007 | Descriptor/conformation support only; does not prove any single edit will lower unbound intrinsic clearance. |
| S22 | Lang M et al. “Synthesis and in vitro Metabolic Stability of Sterically Shielded Antimycobacterial …” *ChemMedChem.* 2024; DOI not independently verified. citeturn13search19 | Primary microsomal-stability study supporting steric shielding of metabolically labile amide environments. [S22] | abstract/figure examined | HLM_STAB_003,HLM_STAB_059,HLM_STAB_060 | Proxy/series-specific evidence; direct comparable human-HLM parent/child values were not verified. |
| S23 | Xing L et al. “Fluorine in drug design: a case study with fluoroanisoles.” 2015; PMID 25755132; DOI not independently verified. citeturn4search4 | Primary negative/context evidence: replacing anisole methyl with CF3 did not automatically confer appreciable metabolic-stability benefit. [S23] | abstract/figure examined | none | Guardrail only; prevents treating OCF3 as intrinsically stabilizing. |
| S24 | McLure JA, Miners JO, Birkett DJ. *Br J Clin Pharmacol.* 2000;49:453–461. DOI 10.1046/j.1365-2125.2000.00193.x. citeturn28search3turn28search10 | Primary study of nonspecific drug binding to HLM; lipophilic/basic compounds can have low microsomal unbound fractions. [S24] | abstract/figure examined | none | Assay-interpretation guardrail only: apparent stability/CLint can be distorted by microsomal binding and should not be equated with lower intrinsic enzymatic turnover. |
| S25 | McLure et al. *Drug Metab Dispos.* 2011. DOI 10.1124/dmd.111.039354. citeturn28search19 | Primary study measuring nonspecific microsomal binding across drugs and relating binding to lipophilicity/charge. [S25] | abstract/figure examined | none | Guardrail only; lowering measured disappearance can reflect altered free fraction rather than a chemically hardened soft spot. |
| S26 | Di L et al. *J Biomol Screen.* 2003. DOI 10.1177/1087057103255988. citeturn0search8 | Primary microsomal-stability assay-method study addressing assay optimization and variables affecting measured stability. [S26] | abstract/figure examined | none | Guardrail only; protein concentration, incubation conditions, cofactors, recovery, solubility, and related assay variables can alter apparent stability. |
| S27 | Godoi et al. *Pharmaceutics.* 2024;16:257. DOI 10.3390/pharmaceutics16020257. citeturn15search29 | Primary rat/mouse/HLM metabolite-identification study showing prominent carbonyl reduction of a beta-ketone compound. [S27] | abstract/figure examined | none | Guardrail for ketone introduction: removing ester hydrolysis can expose reductive carbonyl metabolism rather than reduce total microsomal turnover. |

direct_HLM: 0; no strategy met the primary-result verification criteria.

## 3. Final machine-readable JSON strategy library

```json
{
  "target_property": "HLM_metabolic_stability",
  "library_name": "HLM_metabolic_stability_strategy_library",
  "library_version": "draft_v0.3",
  "description": "LLM-ready molecular transformation strategy library for improving human liver microsomal metabolic stability of small molecules in hit-to-lead and lead optimization.",
  "strategies": [
    {
      "strategy_id": "HLM_STAB_001",
      "strategy_name": "Soft-spot-directed structural redesign",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "soft_spot_redesign",
      "required_motif": [
        "experimentally or structurally plausible microsomal metabolic soft spot"
      ],
      "edit_instruction": "Delete, replace, sterically shield, or electronically deactivate the localized soft spot while preserving the pharmacophore.",
      "property_liability_or_mechanism": [
        "dominant localized microsomal turnover"
      ],
      "allowed_modification_scope": [
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "HLM SAR or metabolite information localizes a dominant turnover site"
      ],
      "preserve_constraints": [
        "target pharmacophore and required attachment vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_switching"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "oxidation-prone Ar-H",
          "to": "Ar-F"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_002",
      "strategy_name": "Electronic deactivation of oxidation-prone motifs",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "electronic_deactivation",
      "required_motif": [
        "electron-rich arene or heteroarene implicated in microsomal oxidation"
      ],
      "edit_instruction": "Reduce electron density at the mapped oxidation-prone region with a local atom or substituent edit.",
      "property_liability_or_mechanism": [
        "CYP-mediated aromatic oxidation"
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "non-core_substituent"
      ],
      "applicable_when": [
        "the metabolic liability resides on an electron-rich aromatic region"
      ],
      "preserve_constraints": [
        "ring attachment identities and binding vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "phenyl C-H",
          "to": "pyridyl N"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_003",
      "strategy_name": "Steric shielding of enzyme-accessible soft spots",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "steric_shielding",
      "required_motif": [
        "accessible oxidation or hydrolysis site with locally modifiable neighboring atoms"
      ],
      "edit_instruction": "Add local steric bulk adjacent to the mapped soft spot without moving its required attachment vectors.",
      "property_liability_or_mechanism": [
        "productive enzyme access to a localized metabolic site"
      ],
      "allowed_modification_scope": [
        "non-core_substituent",
        "side_chain_only"
      ],
      "applicable_when": [
        "the liability can be shielded without blocking target recognition"
      ],
      "preserve_constraints": [
        "pharmacophoric atoms and stereochemistry"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "lipophilicity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "N-CH2-R",
          "to": "N-CH(CH3)-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_004",
      "strategy_name": "Hydrolysis-resistant motif redesign",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "hydrolysis_liability_replacement",
      "required_motif": [
        "ester, amide, carbamate, or related microsome-labile acyl linkage"
      ],
      "edit_instruction": "Replace the hydrolysis-prone linkage with an attachment-matched motif having lower susceptibility to microsomal hydrolases.",
      "property_liability_or_mechanism": [
        "NADPH-independent microsomal hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "turnover persists without NADPH or metabolite evidence identifies bond hydrolysis"
      ],
      "preserve_constraints": [
        "flank attachment identities and relative exit vectors"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=O)-O-R'",
          "to": "R-C(=O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_005",
      "strategy_name": "Conjugation-site removal or masking",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "conjugation_site_redesign",
      "required_motif": [
        "phenol, catechol, aniline, or other microsome-relevant conjugation handle"
      ],
      "edit_instruction": "Remove, mask, shield, or electronically alter the mapped conjugation handle while retaining required recognition features.",
      "property_liability_or_mechanism": [
        "cofactor-dependent microsomal conjugation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent",
        "scaffold_core"
      ],
      "applicable_when": [
        "the assay supplies the relevant conjugation cofactor or metabolite data establishes the pathway"
      ],
      "preserve_constraints": [
        "essential hydrogen-bonding pharmacophore"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "oxidative_metabolic_switching"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-OH",
          "to": "Ar-OCH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_006",
      "strategy_name": "Reduce productive microsomal enzyme engagement",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "productive_binding_reduction",
      "required_motif": [
        "lipophilic or strongly basic region contributing to productive microsomal enzyme binding"
      ],
      "edit_instruction": "Reduce local lipophilicity or basicity with a bounded structural edit while retaining target-affinity determinants.",
      "property_liability_or_mechanism": [
        "high CYP-binding propensity and productive oxidative binding"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region",
        "non-core_substituent"
      ],
      "applicable_when": [
        "the edit lowers productive metabolic binding rather than merely increasing nonspecific microsomal binding"
      ],
      "preserve_constraints": [
        "permeability-compatible ionization and target contacts"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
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
      "strategy_id": "HLM_STAB_007",
      "strategy_name": "Topological restriction around a metabolic liability",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "topological_restriction",
      "required_motif": [
        "flexible side chain, linker, or saturated ring presenting a mapped metabolic site"
      ],
      "edit_instruction": "Restrict local topology by shortening, bond-order editing, cyclization, or attachment-matched ring replacement.",
      "property_liability_or_mechanism": [
        "productive metabolic conformation and accessible C-H oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only",
        "linker"
      ],
      "applicable_when": [
        "the restricted analogue can preserve the pharmacophore geometry"
      ],
      "preserve_constraints": [
        "attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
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
          "from": "R-CH2-CH2-CH2-R'",
          "to": "attachment-matched cyclopropyl linker"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_008",
      "strategy_name": "Kinetic-isotope blocking of a rate-limiting C-H oxidation",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "isotope_substitution",
      "required_motif": [
        "mapped C-H bond whose cleavage plausibly limits microsomal oxidation"
      ],
      "edit_instruction": "Replace the implicated hydrogen with deuterium without otherwise changing the molecular structure.",
      "property_liability_or_mechanism": [
        "primary kinetic isotope effect on C-H bond cleavage"
      ],
      "allowed_modification_scope": [
        "mapped_soft_spot_only"
      ],
      "applicable_when": [
        "C-H cleavage is rate-influencing and alternative metabolic pathways are limited"
      ],
      "preserve_constraints": [
        "connectivity, stereochemistry, and pharmacophore"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "metabolic_switching",
        "no_effect_if_C_H_cleavage_not_rate_limiting"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH3",
          "to": "R-CD3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_009",
      "strategy_name": "Aryl soft-spot fluorination",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "H_to_F_substitution",
      "required_motif": [
        "oxidation-prone aryl C-H at a mapped microsomal soft spot"
      ],
      "edit_instruction": "Replace the mapped aryl hydrogen with fluorine.",
      "property_liability_or_mechanism": [
        "aromatic hydroxylation at the substituted carbon"
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "non-core_substituent"
      ],
      "applicable_when": [
        "the specific aryl carbon is implicated in oxidative turnover"
      ],
      "preserve_constraints": [
        "ring attachment vectors and pharmacophoric substituents"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_switching"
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
      "strategy_id": "HLM_STAB_010",
      "strategy_name": "Aryl soft-spot chlorination",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "H_to_Cl_substitution",
      "required_motif": [
        "oxidation-prone aryl C-H at a mapped microsomal soft spot"
      ],
      "edit_instruction": "Replace the mapped aryl hydrogen with chlorine.",
      "property_liability_or_mechanism": [
        "aromatic hydroxylation at the substituted carbon"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "added steric size and lipophilicity are tolerable"
      ],
      "preserve_constraints": [
        "ring regiochemistry and attachment vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "hERG_risk"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-H",
          "to": "Ar-Cl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_011",
      "strategy_name": "Aryl soft-spot cyanation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "H_to_CN_substitution",
      "required_motif": [
        "oxidation-prone aryl C-H at a replaceable ring position"
      ],
      "edit_instruction": "Replace the mapped aryl hydrogen with cyano.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and excessive ring electron density"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "a linear polar acceptor is compatible with the binding site"
      ],
      "preserve_constraints": [
        "attachment vectors and required ring substitution pattern"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-H",
          "to": "Ar-CN"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_012",
      "strategy_name": "Ortho aryl carbon-to-nitrogen replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_CH_to_N_replacement",
      "required_motif": [
        "phenyl ring with a replaceable ortho C-H"
      ],
      "edit_instruction": "Replace the selected ortho phenyl CH with pyridyl nitrogen while retaining all attachment positions.",
      "property_liability_or_mechanism": [
        "electron-rich aromatic oxidation and lipophilic CYP binding"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the ortho position is nonessential and added ring basicity is acceptable"
      ],
      "preserve_constraints": [
        "attachment identities and phenyl exit vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "1,2-disubstituted phenyl",
          "to": "attachment-matched 2-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_013",
      "strategy_name": "Meta aryl carbon-to-nitrogen replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_CH_to_N_replacement",
      "required_motif": [
        "phenyl ring with a replaceable meta C-H"
      ],
      "edit_instruction": "Replace the selected meta phenyl CH with pyridyl nitrogen while retaining all attachment positions.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and excessive aromatic lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the meta carbon is not required for target recognition"
      ],
      "preserve_constraints": [
        "attachment identities and ring vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "meta C-H phenyl",
          "to": "meta-N pyridyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_014",
      "strategy_name": "Para aryl carbon-to-nitrogen replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_CH_to_N_replacement",
      "required_motif": [
        "phenyl ring with a replaceable para C-H"
      ],
      "edit_instruction": "Replace the selected para phenyl CH with pyridyl nitrogen while retaining all other substituent positions.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and excessive aromatic lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the para carbon is nonpharmacophoric"
      ],
      "preserve_constraints": [
        "attachment identities and relative exit vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "para C-H phenyl",
          "to": "para-N pyridyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_015",
      "strategy_name": "Phenyl-to-pyridyl replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "aryl_to_heteroaryl_replacement",
      "required_motif": [
        "attachment-defined phenyl ring"
      ],
      "edit_instruction": "Replace phenyl with an attachment-matched pyridyl regioisomer.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and high local lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "one ring CH can be exchanged for N without disrupting required contacts"
      ],
      "preserve_constraints": [
        "attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "1,4-disubstituted phenyl",
          "to": "attachment-matched pyridyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_016",
      "strategy_name": "Phenyl-to-pyrimidyl replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "aryl_to_heteroaryl_replacement",
      "required_motif": [
        "attachment-defined phenyl ring"
      ],
      "edit_instruction": "Replace phenyl with an attachment-matched pyrimidyl ring.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and excessive local lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "two ring nitrogens do not compromise target binding or permeability"
      ],
      "preserve_constraints": [
        "attachment identities and relative ring vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "1,3-disubstituted phenyl",
          "to": "attachment-matched pyrimidyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_017",
      "strategy_name": "Benzylic methylene-to-difluoromethylene replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "CH2_to_CF2_replacement",
      "required_motif": [
        "oxidation-prone benzylic Ar-CH2-R"
      ],
      "edit_instruction": "Replace the mapped benzylic CH2 with CF2.",
      "property_liability_or_mechanism": [
        "benzylic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only",
        "linker"
      ],
      "applicable_when": [
        "the benzylic carbon can tolerate increased electron withdrawal and steric size"
      ],
      "preserve_constraints": [
        "two attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "lipophilicity_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CH2-R",
          "to": "Ar-CF2-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_018",
      "strategy_name": "Benzylic methylene-to-gem-dimethyl replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "geminal_substitution",
      "required_motif": [
        "oxidation-prone benzylic Ar-CH2-R"
      ],
      "edit_instruction": "Replace the benzylic CH2 with C(CH3)2 while retaining both original attachments.",
      "property_liability_or_mechanism": [
        "benzylic oxidation at the original methylene"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "substantial local steric growth is compatible with potency"
      ],
      "preserve_constraints": [
        "original benzylic attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "new_methyl_oxidation"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-CH2-R",
          "to": "Ar-C(CH3)2-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_019",
      "strategy_name": "Benzylic methylene-to-carbonyl replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "CH2_to_carbonyl_replacement",
      "required_motif": [
        "oxidation-prone benzylic Ar-CH2-R"
      ],
      "edit_instruction": "Replace the benzylic methylene with a carbonyl carbon.",
      "property_liability_or_mechanism": [
        "benzylic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a planar polar carbonyl linker is compatible with target binding"
      ],
      "preserve_constraints": [
        "two flank attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "carbonyl_reduction",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CH2-R",
          "to": "Ar-C(=O)-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_020",
      "strategy_name": "Benzylic methylene-to-oxygen replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "CH2_to_O_replacement",
      "required_motif": [
        "oxidation-prone benzylic methylene joining aryl and substituent"
      ],
      "edit_instruction": "Replace the benzylic CH2 with oxygen.",
      "property_liability_or_mechanism": [
        "benzylic oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "an ether oxygen preserves geometry and does not create dominant O-dealkylation"
      ],
      "preserve_constraints": [
        "flank attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "O_dealkylation_risk",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CH2-R",
          "to": "Ar-O-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_021",
      "strategy_name": "Benzylic methylene-to-NH replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "CH2_to_NH_replacement",
      "required_motif": [
        "oxidation-prone benzylic methylene joining two fragments"
      ],
      "edit_instruction": "Replace the benzylic CH2 with NH.",
      "property_liability_or_mechanism": [
        "benzylic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "new ionization and hydrogen bonding are compatible with permeability and potency"
      ],
      "preserve_constraints": [
        "two flank attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "N_oxidation",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CH2-R",
          "to": "Ar-NH-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_022",
      "strategy_name": "Benzylic center-to-cyclopropane replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "cyclopropyl_replacement",
      "required_motif": [
        "benzylic methylene linking two required fragments"
      ],
      "edit_instruction": "Replace the benzylic center with an attachment-matched 1,1-disubstituted cyclopropane.",
      "property_liability_or_mechanism": [
        "benzylic oxidation and local conformational accessibility"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the cyclopropane can preserve both attachment directions"
      ],
      "preserve_constraints": [
        "attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "ring_oxidation"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-CH2-R",
          "to": "Ar-C1(CC1)-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_023",
      "strategy_name": "Benzylic methylene deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbon_deletion",
      "required_motif": [
        "nonessential benzylic Ar-CH2-R linker"
      ],
      "edit_instruction": "Delete the benzylic methylene and directly connect the two flanking fragments.",
      "property_liability_or_mechanism": [
        "benzylic oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "shortening does not collapse required pharmacophore spacing"
      ],
      "preserve_constraints": [
        "flank identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "vector_geometry_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-CH2-R",
          "to": "Ar-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_024",
      "strategy_name": "Allylic soft-spot fluorination",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "C_H_to_C_F_substitution",
      "required_motif": [
        "mapped allylic C-H oxidation site"
      ],
      "edit_instruction": "Replace one mapped allylic hydrogen with fluorine while retaining alkene geometry.",
      "property_liability_or_mechanism": [
        "allylic oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the selected allylic carbon is the localized turnover site"
      ],
      "preserve_constraints": [
        "alkene position and stereochemistry"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_switching"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-CH=CH2",
          "to": "R-CHF-CH=CH2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_025",
      "strategy_name": "Aliphatic soft-spot fluorination",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "C_H_to_C_F_substitution",
      "required_motif": [
        "mapped aliphatic C-H oxidation site"
      ],
      "edit_instruction": "Replace a hydrogen at the mapped aliphatic oxidation site with fluorine.",
      "property_liability_or_mechanism": [
        "aliphatic hydroxylation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "local fluorination does not disrupt potency or create an unfavorable stereochemical mixture"
      ],
      "preserve_constraints": [
        "carbon skeleton and pharmacophore"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_switching"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-R'",
          "to": "R-CHF-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_026",
      "strategy_name": "Allylic soft-spot deuteration",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "H_to_D_substitution",
      "required_motif": [
        "mapped allylic C-H bond plausibly involved in rate-limiting oxidation"
      ],
      "edit_instruction": "Replace the implicated allylic hydrogen with deuterium.",
      "property_liability_or_mechanism": [
        "allylic C-H bond cleavage"
      ],
      "allowed_modification_scope": [
        "mapped_soft_spot_only"
      ],
      "applicable_when": [
        "C-H cleavage is rate-influencing"
      ],
      "preserve_constraints": [
        "connectivity and alkene geometry"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "metabolic_switching",
        "no_isotope_effect"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-CH=CH2",
          "to": "R-CD2-CH=CH2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_027",
      "strategy_name": "Aliphatic soft-spot deuteration",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "H_to_D_substitution",
      "required_motif": [
        "mapped aliphatic C-H bond plausibly involved in rate-limiting oxidation"
      ],
      "edit_instruction": "Replace hydrogen at the implicated aliphatic site with deuterium.",
      "property_liability_or_mechanism": [
        "aliphatic C-H bond cleavage"
      ],
      "allowed_modification_scope": [
        "mapped_soft_spot_only"
      ],
      "applicable_when": [
        "C-H cleavage materially contributes to the rate of parent loss"
      ],
      "preserve_constraints": [
        "connectivity and stereochemistry"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "metabolic_switching",
        "no_isotope_effect"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH3",
          "to": "R-CD3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_028",
      "strategy_name": "Allylic chain branching",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "chain_branching",
      "required_motif": [
        "linear allylic side chain containing an accessible oxidation site"
      ],
      "edit_instruction": "Convert the linear allylic chain to an attachment-matched branched allylic chain.",
      "property_liability_or_mechanism": [
        "allylic oxidation and enzyme access"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "branching can shield the mapped site without increasing lipophilicity excessively"
      ],
      "preserve_constraints": [
        "alkene placement and scaffold attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "new_oxidation_sites",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-CH2-CH=CH2",
          "to": "R-CH(CH3)-CH2-CH=CH2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_029",
      "strategy_name": "Aliphatic chain branching",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "chain_branching",
      "required_motif": [
        "linear aliphatic chain containing a mapped oxidation site"
      ],
      "edit_instruction": "Introduce one branch into the linear aliphatic chain adjacent to the mapped soft spot.",
      "property_liability_or_mechanism": [
        "aliphatic oxidation and enzyme access"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "steric shielding is compatible with target binding"
      ],
      "preserve_constraints": [
        "scaffold attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "new_oxidation_sites"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-CH2-CH3",
          "to": "R-CH(CH3)-CH2-CH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_030",
      "strategy_name": "Allylic soft-spot methylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "mono_methyl_substitution",
      "required_motif": [
        "allylic CH2 mapped as an oxidation site"
      ],
      "edit_instruction": "Replace the mapped allylic CH2 with CH(CH3).",
      "property_liability_or_mechanism": [
        "allylic hydroxylation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "mono-substitution can sterically reduce oxidation without creating a worse tertiary-like site"
      ],
      "preserve_constraints": [
        "alkene geometry and chain attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "new_methyl_oxidation",
        "stereochemistry_creation"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-CH=CH2",
          "to": "R-CH(CH3)-CH=CH2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_031",
      "strategy_name": "Aliphatic soft-spot methylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "mono_methyl_substitution",
      "required_motif": [
        "aliphatic CH2 mapped as an oxidation site"
      ],
      "edit_instruction": "Replace the mapped aliphatic CH2 with CH(CH3).",
      "property_liability_or_mechanism": [
        "aliphatic hydroxylation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "steric substitution does not create a more oxidation-prone alternative site"
      ],
      "preserve_constraints": [
        "chain connectivity"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "new_methyl_oxidation",
        "lipophilicity_increase"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-R'",
          "to": "R-CH(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_032",
      "strategy_name": "Allylic segment cyclopropyl replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "cyclization",
      "required_motif": [
        "three-carbon allylic segment whose flexibility presents an oxidation site"
      ],
      "edit_instruction": "Replace the selected allylic three-carbon segment with an attachment-matched cyclopropyl unit.",
      "property_liability_or_mechanism": [
        "allylic oxidation and conformational accessibility"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "cyclopropyl geometry reproduces the required exit vector"
      ],
      "preserve_constraints": [
        "scaffold attachment identity"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "ring_oxidation",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-CH=CH2",
          "to": "R-cyclopropyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_033",
      "strategy_name": "Aliphatic n-propyl-to-cyclopropyl replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "cyclization",
      "required_motif": [
        "n-propyl side chain containing accessible aliphatic C-H sites"
      ],
      "edit_instruction": "Replace the n-propyl substituent with cyclopropyl at the same scaffold attachment.",
      "property_liability_or_mechanism": [
        "flexible-chain aliphatic oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "a compact cyclopropyl group preserves required hydrophobic occupancy"
      ],
      "preserve_constraints": [
        "single scaffold attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "ring_oxidation"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2CH2CH3",
          "to": "R-cyclopropyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_034",
      "strategy_name": "Allylic carbon deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbon_deletion",
      "required_motif": [
        "nonessential allylic methylene in a side chain"
      ],
      "edit_instruction": "Delete one mapped allylic carbon while retaining the required unsaturated connection.",
      "property_liability_or_mechanism": [
        "allylic oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "shortening preserves the pharmacophore spacing"
      ],
      "preserve_constraints": [
        "alkene attachment and required geometry"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "geometry_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-CH2-CH=CH2",
          "to": "R-CH2-CH=CH2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_035",
      "strategy_name": "Aliphatic carbon deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbon_deletion",
      "required_motif": [
        "nonessential aliphatic methylene containing or exposing a soft spot"
      ],
      "edit_instruction": "Delete one aliphatic carbon from the mapped local segment.",
      "property_liability_or_mechanism": [
        "aliphatic oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the shortened analogue retains required reach and hydrophobic contacts"
      ],
      "preserve_constraints": [
        "scaffold attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "vector_geometry_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2CH2CH3",
          "to": "R-CH2CH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_036",
      "strategy_name": "O-Alkyl ether-to-carbon-linked replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "oxygen_to_carbon_linkage_replacement",
      "required_motif": [
        "O-alkyl ether undergoing alpha-carbon O-dealkylation"
      ],
      "edit_instruction": "Replace the ether oxygen with CH2 while retaining the same two flanking groups.",
      "property_liability_or_mechanism": [
        "oxidative O-dealkylation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the ether oxygen is not required as a hydrogen-bond acceptor"
      ],
      "preserve_constraints": [
        "flank identities and approximate separation"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "benzylic_or_aliphatic_oxidation"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ph-O-CH2CH3",
          "to": "Ph-CH2-CH2CH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_037",
      "strategy_name": "Alkyl ether-to-trifluoromethyl ether replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alkyl_to_trifluoromethyl_substitution",
      "required_motif": [
        "aryl methyl ether susceptible to O-demethylation"
      ],
      "edit_instruction": "Replace the O-methyl group with O-CF3.",
      "property_liability_or_mechanism": [
        "oxidative O-demethylation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the larger and more lipophilic trifluoromethoxy group is tolerated"
      ],
      "preserve_constraints": [
        "aryl-oxygen attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "no_stability_gain"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-OCH3",
          "to": "Ar-OCF3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_038",
      "strategy_name": "O-Alkyl ether-to-carbamate replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ether_to_carbamate_replacement",
      "required_motif": [
        "O-alkyl ether susceptible to oxidative dealkylation"
      ],
      "edit_instruction": "Replace the O-alkyl linkage with an attachment-matched O-carbamate linkage.",
      "property_liability_or_mechanism": [
        "oxidative O-dealkylation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "added carbonyl polarity and possible hydrolysis liability are acceptable"
      ],
      "preserve_constraints": [
        "aryl oxygen attachment and distal substituent identity"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "hydrolysis_risk",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-O-CH2CH3",
          "to": "Ar-O-C(=O)-NH-CH2CH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_039",
      "strategy_name": "O-Alkyl ether-to-heteroaryl ether replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alkyl_to_heteroaryl_substitution",
      "required_motif": [
        "O-alkyl ether susceptible to alpha-carbon oxidation"
      ],
      "edit_instruction": "Replace the alkyl group on oxygen with an attachment-defined pyridyl group.",
      "property_liability_or_mechanism": [
        "oxidative O-dealkylation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "an aromatic distal group preserves potency and does not create dominant aryl oxidation"
      ],
      "preserve_constraints": [
        "scaffold-oxygen bond"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "aromatic_metabolism"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-O-CH2CH3",
          "to": "Ar-O-2-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_040",
      "strategy_name": "Acyclic N-alkyl amine-to-azetidine replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "amine_cyclization",
      "required_motif": [
        "acyclic tertiary N-alkyl amine with disposable alkyl substituents"
      ],
      "edit_instruction": "Replace the acyclic N-alkyl environment with an N-substituted azetidine at the same scaffold attachment.",
      "property_liability_or_mechanism": [
        "N-dealkylation and alpha-carbon oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the smaller cyclic amine maintains the required cationic center and vector"
      ],
      "preserve_constraints": [
        "nitrogen attachment to the pharmacophore"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "pKa_shift",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-N(CH3)-CH2CH3",
          "to": "R-N1CCC1"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_041",
      "strategy_name": "Acyclic N-alkyl amine-to-pyrrolidine replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amine_cyclization",
      "required_motif": [
        "acyclic tertiary N-alkyl amine susceptible to dealkylation"
      ],
      "edit_instruction": "Replace the acyclic N-alkyl environment with an N-substituted pyrrolidine.",
      "property_liability_or_mechanism": [
        "N-dealkylation and alpha-carbon oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the cyclic analogue preserves charge and required spatial occupancy"
      ],
      "preserve_constraints": [
        "nitrogen pharmacophore attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "ring_hydroxylation",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-N(CH3)-CH2CH3",
          "to": "R-N1CCCC1"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_042",
      "strategy_name": "N-Ethyl amine-to-N-isopropyl amine replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alpha_carbon_branching",
      "required_motif": [
        "N-ethyl amine susceptible to oxidative N-dealkylation"
      ],
      "edit_instruction": "Replace the N-ethyl substituent with N-isopropyl.",
      "property_liability_or_mechanism": [
        "amine-adjacent alpha-carbon oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "added steric bulk near nitrogen is tolerated"
      ],
      "preserve_constraints": [
        "amine nitrogen and scaffold attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "alternative_N_dealkylation"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-NH-CH2CH3",
          "to": "R-NH-CH(CH3)2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_043",
      "strategy_name": "N-Alkyl amine-to-amide replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amine_to_amide_replacement",
      "required_motif": [
        "oxidation-prone N-alkyl amine whose basicity is nonessential"
      ],
      "edit_instruction": "Replace the amine linkage with an attachment-matched amide.",
      "property_liability_or_mechanism": [
        "N-dealkylation and basic-amine CYP engagement"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "loss of amine basicity is compatible with target binding and permeability"
      ],
      "preserve_constraints": [
        "flank identities and amide orientation"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "amide_hydrolysis"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-NH-R'",
          "to": "R-C(=O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_044",
      "strategy_name": "N-Alkyl amine-to-carbamate replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amine_to_carbamate_replacement",
      "required_motif": [
        "oxidation-prone N-alkyl amine with dispensable basicity"
      ],
      "edit_instruction": "Replace the N-alkyl amine linkage with an attachment-matched carbamate.",
      "property_liability_or_mechanism": [
        "N-dealkylation and amine oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "reduced basicity and added carbonyl polarity are tolerated"
      ],
      "preserve_constraints": [
        "flank identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "hydrolysis_risk",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-NH-R'",
          "to": "R-O-C(=O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_045",
      "strategy_name": "N-Alkyl amine-to-sulfonamide replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amine_to_sulfonamide_replacement",
      "required_motif": [
        "oxidation-prone N-alkyl amine with nonessential basicity"
      ],
      "edit_instruction": "Replace the amine linkage with an attachment-matched sulfonamide.",
      "property_liability_or_mechanism": [
        "N-dealkylation and basic-amine CYP engagement"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "strongly reduced nitrogen basicity and increased polarity are acceptable"
      ],
      "preserve_constraints": [
        "flank attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-NH-R'",
          "to": "R-S(=O)2-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_046",
      "strategy_name": "N-Dealkylation by N-substituent deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "N_substituent_deletion",
      "required_motif": [
        "N-alkyl substituent identified as an oxidative dealkylation handle"
      ],
      "edit_instruction": "Delete the metabolically labile N-alkyl substituent.",
      "property_liability_or_mechanism": [
        "oxidative N-dealkylation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the deleted substituent is not required for potency or permeability"
      ],
      "preserve_constraints": [
        "remaining amine attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R2N-CH2CH3",
          "to": "R2NH"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_047",
      "strategy_name": "Oxidation-prone amine side-chain deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "side_chain_deletion",
      "required_motif": [
        "dispensable aminoalkyl substituent implicated in microsomal oxidation"
      ],
      "edit_instruction": "Delete the complete oxidation-prone aminoalkyl substituent from its scaffold attachment.",
      "property_liability_or_mechanism": [
        "amine oxidation and alpha-carbon hydroxylation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the aminoalkyl group is not required for target engagement"
      ],
      "preserve_constraints": [
        "scaffold connectivity outside the deleted substituent"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "Ar-CH2CH2-N(CH3)2",
          "to": "Ar-H"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_048",
      "strategy_name": "Beta-fluorination adjacent to a basic amine",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "beta_fluorination",
      "required_motif": [
        "basic saturated amine with a replaceable beta C-H"
      ],
      "edit_instruction": "Replace a beta hydrogen relative to the amine nitrogen with fluorine.",
      "property_liability_or_mechanism": [
        "high amine basicity and alpha-carbon oxidative turnover"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "a downward pKa shift is desirable and the fluorinated stereochemistry can be controlled"
      ],
      "preserve_constraints": [
        "amine attachment and ring connectivity"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperidine",
          "to": "3-fluoropiperidine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_049",
      "strategy_name": "Piperidine-to-morpholine atom replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_carbon_to_oxygen_replacement",
      "required_motif": [
        "piperidine ring whose hydrophobicity or carbon oxidation contributes to turnover"
      ],
      "edit_instruction": "Replace the piperidine carbon opposite nitrogen with oxygen to give morpholine.",
      "property_liability_or_mechanism": [
        "saturated-ring oxidation and basic-amine enzyme engagement"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "lower basicity and greater polarity are compatible with potency"
      ],
      "preserve_constraints": [
        "nitrogen attachment and six-membered ring vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "morpholine_oxidation",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "N-substituted piperidine",
          "to": "N-substituted morpholine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_050",
      "strategy_name": "Alpha-amino carbon mono-methylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "mono_methyl_substitution",
      "required_motif": [
        "amine-adjacent alpha-CH2 implicated in oxidative metabolism"
      ],
      "edit_instruction": "Replace the alpha-CH2 adjacent to nitrogen with alpha-CH(CH3).",
      "property_liability_or_mechanism": [
        "alpha-carbon hydroxylation and oxidative deamination"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "one added methyl can shield the site without creating an unfavorable stereocenter"
      ],
      "preserve_constraints": [
        "amine connectivity"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "new_methyl_oxidation",
        "stereochemistry_creation"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-N-CH2-R'",
          "to": "R-N-CH(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_051",
      "strategy_name": "Alpha-amino carbon gem-dimethylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "geminal_substitution",
      "required_motif": [
        "amine-adjacent alpha-CH2 implicated in oxidative metabolism"
      ],
      "edit_instruction": "Replace the alpha-CH2 adjacent to nitrogen with C(CH3)2.",
      "property_liability_or_mechanism": [
        "alpha-carbon oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "substantial steric growth adjacent to nitrogen is tolerated"
      ],
      "preserve_constraints": [
        "amine and distal-fragment attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "new_methyl_oxidation"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-N-CH2-R'",
          "to": "R-N-C(CH3)2-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_052",
      "strategy_name": "Tertiary amine-to-N,N,O-hydroxylamine replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "amine_isostere_replacement",
      "required_motif": [
        "tertiary amine whose oxidative instability can tolerate an N-O bond"
      ],
      "edit_instruction": "Replace one tertiary-amine N-C linkage with N-O-C to form an N,N,O-trisubstituted hydroxylamine.",
      "property_liability_or_mechanism": [
        "tertiary-amine oxidative metabolism"
      ],
      "allowed_modification_scope": [
        "side_chain_only",
        "linker"
      ],
      "applicable_when": [
        "changed basicity and N-O chemistry remain compatible with target activity"
      ],
      "preserve_constraints": [
        "three substituent vectors around the heteroatom center"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "N_O_bond_liability"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R2N-CH2R'",
          "to": "R2N-O-CH2R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_053",
      "strategy_name": "Ester-to-amide replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ester_to_amide_replacement",
      "required_motif": [
        "ester linkage implicated in microsomal hydrolysis"
      ],
      "edit_instruction": "Replace ester oxygen with NH to give the corresponding attachment-matched amide.",
      "property_liability_or_mechanism": [
        "esterase-mediated hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "amide hydrogen bonding and reduced permeability are acceptable"
      ],
      "preserve_constraints": [
        "acyl-side and alkyl-side attachment identities"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-C(=O)-O-R'",
          "to": "R-C(=O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_054",
      "strategy_name": "Ester-to-carbamate replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ester_to_carbamate_replacement",
      "required_motif": [
        "hydrolysis-prone ester connecting two nonessentially oriented flanks"
      ],
      "edit_instruction": "Replace the ester with an attachment-matched carbamate.",
      "property_liability_or_mechanism": [
        "microsomal ester hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the changed donor pattern and geometry are tolerated"
      ],
      "preserve_constraints": [
        "flank identities and approximate vector orientation"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "carbamate_hydrolysis",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ph-C(=O)-O-Me",
          "to": "Ph-NH-C(=O)-O-Me"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_055",
      "strategy_name": "Ester-to-ether replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ester_to_ether_replacement",
      "required_motif": [
        "ester linkage whose carbonyl is not required for target binding"
      ],
      "edit_instruction": "Remove the ester carbonyl and connect the two flanks through oxygen.",
      "property_liability_or_mechanism": [
        "ester hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "loss of carbonyl acceptor geometry is acceptable"
      ],
      "preserve_constraints": [
        "flank identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "O_dealkylation_risk",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=O)-O-R'",
          "to": "R-O-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_056",
      "strategy_name": "Ester-to-ketone replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ester_to_ketone_replacement",
      "required_motif": [
        "ester linkage with a dispensable single-bond oxygen"
      ],
      "edit_instruction": "Replace the ester single-bond oxygen with carbon to form the corresponding ketone linkage.",
      "property_liability_or_mechanism": [
        "ester hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the resulting carbonyl is not expected to undergo rapid reduction"
      ],
      "preserve_constraints": [
        "carbonyl orientation and flank identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "carbonyl_reduction",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-C(=O)-O-R'",
          "to": "R-C(=O)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_057",
      "strategy_name": "Ester-to-1,2,4-oxadiazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ester_to_heteroaromatic_isostere",
      "required_motif": [
        "ester linking two substituent vectors that can be represented at 3,5 positions"
      ],
      "edit_instruction": "Replace the ester with a 3,5-disubstituted 1,2,4-oxadiazole preserving flank assignments.",
      "property_liability_or_mechanism": [
        "ester hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a rigid heteroaromatic linker preserves required vectors"
      ],
      "preserve_constraints": [
        "flank identities and 3,5 attachment mapping"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=O)-O-R'",
          "to": "3-R-5-R'-1,2,4-oxadiazole"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_058",
      "strategy_name": "Ester-to-1,2,3-triazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ester_to_heteroaromatic_isostere",
      "required_motif": [
        "ester linking two substituent vectors compatible with a 1,4-disubstituted triazole"
      ],
      "edit_instruction": "Replace the ester with a 1,4-disubstituted 1,2,3-triazole using fixed flank mapping.",
      "property_liability_or_mechanism": [
        "ester hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "increased rigidity and heteroatom count are compatible with binding"
      ],
      "preserve_constraints": [
        "flank identities and 1,4 attachment mapping"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=O)-O-R'",
          "to": "1-R-4-R'-1,2,3-triazole"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_059",
      "strategy_name": "Secondary amide N-methyl shielding",
      "strategy_tier": "exploratory",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "amide_N_methylation",
      "required_motif": [
        "secondary amide N-H in a microsomally labile amide environment"
      ],
      "edit_instruction": "Replace the amide N-H with N-CH3.",
      "property_liability_or_mechanism": [
        "enzyme access to a hydrolysis-prone amide"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "loss of the amide donor and altered cis-trans preference are tolerated"
      ],
      "preserve_constraints": [
        "amide orientation and flank attachments"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "conformational_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-C(=O)-NH-R'",
          "to": "R-C(=O)-N(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_060",
      "strategy_name": "Carbamate N-methyl shielding",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbamate_N_methylation",
      "required_motif": [
        "N-H carbamate susceptible to microsomal cleavage"
      ],
      "edit_instruction": "Replace the carbamate N-H with N-CH3.",
      "property_liability_or_mechanism": [
        "carbamate hydrolysis and enzyme accessibility"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the carbamate NH is not an essential donor"
      ],
      "preserve_constraints": [
        "carbamate orientation and flank identities"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "alternative_N_dealkylation"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-O-C(=O)-NH-R'",
          "to": "R-O-C(=O)-N(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_061",
      "strategy_name": "Amide-to-1,2,4-oxadiazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amide_to_heteroaromatic_isostere",
      "required_motif": [
        "amide whose two flanks can map to a 3,5-disubstituted heteroaromatic ring"
      ],
      "edit_instruction": "Replace the amide with a 3,5-disubstituted 1,2,4-oxadiazole.",
      "property_liability_or_mechanism": [
        "amide hydrolysis or amide-associated metabolic liability"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "loss of amide donor character and added rigidity are acceptable"
      ],
      "preserve_constraints": [
        "flank identities and 3,5 attachment mapping"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=O)-NH-R'",
          "to": "3-R-5-R'-1,2,4-oxadiazole"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_062",
      "strategy_name": "Amide-to-1,2,3-triazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amide_to_heteroaromatic_isostere",
      "required_motif": [
        "amide whose two flanks can map to a 1,4-disubstituted triazole"
      ],
      "edit_instruction": "Replace the amide with a 1,4-disubstituted 1,2,3-triazole.",
      "property_liability_or_mechanism": [
        "amide-associated microsomal instability"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "triazole polarity and rigidity preserve target binding"
      ],
      "preserve_constraints": [
        "flank identities and 1,4 attachment mapping"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=O)-NH-R'",
          "to": "1-R-4-R'-1,2,3-triazole"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_063",
      "strategy_name": "Amide-unit deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional_group_deletion",
      "required_motif": [
        "nonessential amide linker implicated in microsomal instability"
      ],
      "edit_instruction": "Delete the entire amide unit and directly connect the two flanking attachment atoms.",
      "property_liability_or_mechanism": [
        "amide hydrolysis or amide-centered turnover"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "direct flank connection remains valence-valid and preserves usable geometry"
      ],
      "preserve_constraints": [
        "flank identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "vector_geometry_change"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "R-C(=O)-NH-R'",
          "to": "R-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_064",
      "strategy_name": "Carbamate-unit deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional_group_deletion",
      "required_motif": [
        "nonessential carbamate linker implicated in microsomal instability"
      ],
      "edit_instruction": "Delete the complete carbamate unit and directly connect the original flanking attachment atoms.",
      "property_liability_or_mechanism": [
        "carbamate hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the shorter direct linkage preserves pharmacophore spacing sufficiently"
      ],
      "preserve_constraints": [
        "flank identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "vector_geometry_change"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "R-O-C(=O)-NH-R'",
          "to": "R-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_065",
      "strategy_name": "Thioether-to-sulfone replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "sulfur_oxidation_state_replacement",
      "required_motif": [
        "thioether implicated in microsomal S-oxidation"
      ],
      "edit_instruction": "Replace the thioether sulfur oxidation state with sulfone while retaining both carbon attachments.",
      "property_liability_or_mechanism": [
        "CYP-mediated thioether S-oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a strongly polar tetrahedral sulfone is compatible with binding and permeability"
      ],
      "preserve_constraints": [
        "two sulfur-bound carbon identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-S-R'",
          "to": "R-S(=O)2-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_066",
      "strategy_name": "Thioether-to-sulfoxide replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "sulfur_oxidation_state_replacement",
      "required_motif": [
        "thioether undergoing initial S-oxidation"
      ],
      "edit_instruction": "Replace the thioether with the corresponding sulfoxide.",
      "property_liability_or_mechanism": [
        "first-step thioether S-oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the sulfoxide itself is sufficiently stable and its stereochemistry is manageable"
      ],
      "preserve_constraints": [
        "two sulfur-bound carbon identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "further_S_oxidation",
        "stereochemistry_creation"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-S-R'",
          "to": "R-S(=O)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_067",
      "strategy_name": "Thioether-to-ether replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "sulfur_to_oxygen_replacement",
      "required_motif": [
        "thioether implicated in S-oxidation"
      ],
      "edit_instruction": "Replace sulfur with oxygen while retaining both original attachments.",
      "property_liability_or_mechanism": [
        "thioether S-oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the shorter C-O bonds and higher polarity preserve binding geometry"
      ],
      "preserve_constraints": [
        "two flank identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "O_dealkylation_risk",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-S-R'",
          "to": "R-O-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_068",
      "strategy_name": "Thioether-to-methylene replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "sulfur_to_carbon_replacement",
      "required_motif": [
        "thioether whose sulfur is not pharmacophoric"
      ],
      "edit_instruction": "Replace sulfur with CH2 while retaining the two flanking fragments.",
      "property_liability_or_mechanism": [
        "thioether S-oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "loss of sulfur polarizability and increased hydrophobicity are acceptable"
      ],
      "preserve_constraints": [
        "flank identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "aliphatic_oxidation_risk",
        "lipophilicity_increase"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-S-R'",
          "to": "R-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_069",
      "strategy_name": "Phenolic hydroxyl deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional_group_deletion",
      "required_motif": [
        "phenolic OH implicated in microsome-relevant conjugation"
      ],
      "edit_instruction": "Replace the phenolic OH with hydrogen.",
      "property_liability_or_mechanism": [
        "phenolic glucuronidation or related conjugation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the phenolic donor is not essential for target affinity"
      ],
      "preserve_constraints": [
        "aryl scaffold and substitution pattern"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "lipophilicity_increase"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-OH",
          "to": "Ar-H"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_070",
      "strategy_name": "Catechol hydroxyl deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional_group_deletion",
      "required_motif": [
        "catechol whose hydroxyl groups drive conjugation liability"
      ],
      "edit_instruction": "Delete both catechol hydroxyl groups while retaining the aromatic attachment pattern.",
      "property_liability_or_mechanism": [
        "catechol conjugation and oxidation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "neither hydroxyl is essential for pharmacophore recognition"
      ],
      "preserve_constraints": [
        "aryl attachment vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "1,2-dihydroxyphenyl",
          "to": "phenyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_071",
      "strategy_name": "Aniline amino-group deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional_group_deletion",
      "required_motif": [
        "aniline NH2 implicated in oxidative or conjugative metabolism"
      ],
      "edit_instruction": "Replace the aniline NH2 with hydrogen.",
      "property_liability_or_mechanism": [
        "aniline oxidation and conjugation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the amino donor is dispensable for potency"
      ],
      "preserve_constraints": [
        "aryl substitution pattern"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-NH2",
          "to": "Ar-H"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_072",
      "strategy_name": "Phenol O-methyl masking",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "O_methyl_masking",
      "required_motif": [
        "phenolic OH implicated in direct conjugation"
      ],
      "edit_instruction": "Replace phenolic OH with OCH3.",
      "property_liability_or_mechanism": [
        "phenolic conjugation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "loss of the phenolic donor is acceptable and O-demethylation is not dominant"
      ],
      "preserve_constraints": [
        "aryl oxygen attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "O_demethylation",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-OH",
          "to": "Ar-OCH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_073",
      "strategy_name": "Catechol selective O-methyl masking",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "selective_O_methyl_masking",
      "required_motif": [
        "catechol with one hydroxyl selected for masking"
      ],
      "edit_instruction": "Replace one specified catechol OH with OCH3 while leaving the other OH unchanged.",
      "property_liability_or_mechanism": [
        "catechol conjugation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "one free phenol is required but dual conjugation liability can be reduced"
      ],
      "preserve_constraints": [
        "identity of the retained free OH"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "O_demethylation",
        "remaining_conjugation"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "1,2-dihydroxyphenyl",
          "to": "1-hydroxy-2-methoxyphenyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_074",
      "strategy_name": "Aniline N-acetyl masking",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "N_acetyl_masking",
      "required_motif": [
        "aniline NH2 implicated in oxidative or conjugative metabolism"
      ],
      "edit_instruction": "Convert the aniline NH2 to NHCOCH3.",
      "property_liability_or_mechanism": [
        "aniline oxidation and conjugation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "reduced amine basicity and altered donor strength are tolerated"
      ],
      "preserve_constraints": [
        "aryl-nitrogen bond"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "amide_hydrolysis",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-NH2",
          "to": "Ar-NH-C(=O)CH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_075",
      "strategy_name": "Ortho-methyl shielding of a phenol",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ortho_methyl_substitution",
      "required_motif": [
        "phenol with a free ortho C-H adjacent to the conjugation-prone OH"
      ],
      "edit_instruction": "Replace one specified ortho hydrogen adjacent to the phenol with methyl.",
      "property_liability_or_mechanism": [
        "enzyme access to phenolic conjugation site"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the chosen ortho position is nonpharmacophoric"
      ],
      "preserve_constraints": [
        "phenolic OH and all existing attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "methyl_oxidation",
        "lipophilicity_increase"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-H-phenol",
          "to": "2-methylphenol"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_076",
      "strategy_name": "Flank-methyl shielding of a catechol",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "methyl_steric_shielding",
      "required_motif": [
        "catechol with a specified free flank C-H adjacent to the diol"
      ],
      "edit_instruction": "Replace the selected flank hydrogen with methyl.",
      "property_liability_or_mechanism": [
        "enzyme access to catechol conjugation or oxidation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the flank position is not required for binding"
      ],
      "preserve_constraints": [
        "both catechol hydroxyl groups and existing attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "methyl_oxidation",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "unsubstituted catechol flank C-H",
          "to": "flank-methyl catechol"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_077",
      "strategy_name": "Ortho-methyl shielding of an aniline",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ortho_methyl_substitution",
      "required_motif": [
        "aniline with a specified free ortho C-H"
      ],
      "edit_instruction": "Replace the selected ortho hydrogen adjacent to NH2 with methyl.",
      "property_liability_or_mechanism": [
        "enzyme access to aniline oxidation or conjugation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the ortho position tolerates added steric bulk"
      ],
      "preserve_constraints": [
        "aniline NH2 and existing ring attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "methyl_oxidation",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-H-aniline",
          "to": "2-methylaniline"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_078",
      "strategy_name": "Hydroxyphenyl carbon-to-nitrogen replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_CH_to_N_replacement",
      "required_motif": [
        "hydroxyphenyl ring with one specified replaceable C-H"
      ],
      "edit_instruction": "Replace the selected ring CH with nitrogen to form the attachment-matched hydroxypyridyl analogue.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and phenolic conjugation propensity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "ring nitrogen does not disrupt the phenolic pharmacophore"
      ],
      "preserve_constraints": [
        "OH position and ring attachment vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "pKa_shift",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "hydroxyphenyl C-H",
          "to": "hydroxypyridyl N"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_079",
      "strategy_name": "Dihydroxyphenyl carbon-to-nitrogen replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_CH_to_N_replacement",
      "required_motif": [
        "dihydroxyphenyl ring with one specified replaceable C-H"
      ],
      "edit_instruction": "Replace the selected ring CH with nitrogen while retaining both hydroxyl positions.",
      "property_liability_or_mechanism": [
        "electron-rich catechol oxidation and conjugation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the aza analogue preserves required catechol contacts"
      ],
      "preserve_constraints": [
        "both OH positions and attachment vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "remaining_conjugation",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "dihydroxyphenyl C-H",
          "to": "dihydroxypyridyl N"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_080",
      "strategy_name": "Aminophenyl carbon-to-nitrogen replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_CH_to_N_replacement",
      "required_motif": [
        "aminophenyl ring with one specified replaceable C-H"
      ],
      "edit_instruction": "Replace the selected phenyl CH with nitrogen to give an attachment-matched aminopyridyl ring.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and aniline-associated metabolism"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the aza-ring electronic change preserves target recognition"
      ],
      "preserve_constraints": [
        "NH2 position and attachment vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "pKa_shift",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "aminophenyl C-H",
          "to": "aminopyridyl N"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_081",
      "strategy_name": "Aniline-to-1-aminonorbornane replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "aniline_bioisostere_replacement",
      "required_motif": [
        "aniline pharmacophore that can tolerate a saturated three-dimensional amine bioisostere"
      ],
      "edit_instruction": "Replace the attachment-defined aniline with an attachment-matched 1-aminonorbornane motif.",
      "property_liability_or_mechanism": [
        "aniline oxidative processing and reactive-metabolite risk"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "aromatic pi interactions are not indispensable"
      ],
      "preserve_constraints": [
        "amine presentation and principal attachment vector"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "substituted aniline",
          "to": "attachment-matched 1-aminonorbornane"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_082",
      "strategy_name": "Terminal alkyl side-chain shortening",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "chain_shortening",
      "required_motif": [
        "flexible terminal alkyl chain containing dispensable oxidizable carbon"
      ],
      "edit_instruction": "Delete one terminal carbon from the alkyl side chain.",
      "property_liability_or_mechanism": [
        "terminal or subterminal aliphatic oxidation and lipophilic CYP engagement"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the terminal carbon is not required for hydrophobic target occupancy"
      ],
      "preserve_constraints": [
        "scaffold attachment"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-n-butyl",
          "to": "R-n-propyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_083",
      "strategy_name": "Linker methylene deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_shortening",
      "required_motif": [
        "methylene-containing linker with one dispensable CH2"
      ],
      "edit_instruction": "Delete one specified linker methylene and reconnect the two neighboring atoms.",
      "property_liability_or_mechanism": [
        "linker C-H oxidation and excessive flexibility"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "shortening preserves pharmacophore reach"
      ],
      "preserve_constraints": [
        "terminal linker attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "vector_geometry_change"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-CH2-R'",
          "to": "R-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_084",
      "strategy_name": "Side-chain single-bond-to-alkene restriction",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bond_order_edit",
      "required_motif": [
        "flexible side-chain C-C single bond between two carbons that can form an alkene"
      ],
      "edit_instruction": "Replace the selected side-chain C-C single bond with C=C while retaining the same attached fragments.",
      "property_liability_or_mechanism": [
        "productive metabolic conformation and saturated C-H oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "a defined alkene geometry is compatible with target binding"
      ],
      "preserve_constraints": [
        "bond endpoints and substituent identities"
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "alkene_oxidation",
        "geometry_sensitive_potency"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-CH2-CH3",
          "to": "R-CH=CH-CH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_085",
      "strategy_name": "Linker single-bond-to-alkene restriction",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bond_order_edit",
      "required_motif": [
        "rotatable linker C-C single bond between two alkene-compatible carbons"
      ],
      "edit_instruction": "Replace the selected linker C-C single bond with C=C.",
      "property_liability_or_mechanism": [
        "linker flexibility and saturated C-H oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "one alkene geometry preserves both attachment vectors"
      ],
      "preserve_constraints": [
        "linker endpoint identities"
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "alkene_oxidation",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-CH2-R'",
          "to": "R-CH=CH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_086",
      "strategy_name": "Side-chain three-carbon-to-cyclopropane replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "side_chain_cyclization",
      "required_motif": [
        "flexible three-carbon side-chain segment"
      ],
      "edit_instruction": "Replace the specified three-carbon segment with a cyclopropane at the same scaffold attachment.",
      "property_liability_or_mechanism": [
        "aliphatic oxidation and conformational accessibility"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "cyclopropyl occupancy matches the required hydrophobic volume"
      ],
      "preserve_constraints": [
        "scaffold attachment identity"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "ring_oxidation",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2CH2CH3",
          "to": "R-cyclopropyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_087",
      "strategy_name": "Three-carbon linker-to-cyclopropane replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_cyclization",
      "required_motif": [
        "three-carbon linker joining two required fragments"
      ],
      "edit_instruction": "Replace the three-carbon linker with an attachment-matched disubstituted cyclopropane.",
      "property_liability_or_mechanism": [
        "linker oxidation and conformational flexibility"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the chosen cyclopropane substitution pattern reproduces both exit vectors"
      ],
      "preserve_constraints": [
        "terminal attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-CH2-CH2-R'",
          "to": "R-trans-1,2-cyclopropyl-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_088",
      "strategy_name": "Saturated carbocycle ring contraction",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "ring_contraction",
      "required_motif": [
        "lipophilic saturated carbocycle whose ring C-H oxidation contributes to HLM turnover"
      ],
      "edit_instruction": "Contract an attachment-matched cyclohexyl ring to cyclopentyl.",
      "property_liability_or_mechanism": [
        "high lipophilicity and saturated-ring oxidation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the smaller ring preserves required hydrophobic occupancy"
      ],
      "preserve_constraints": [
        "ring attachment identity and relative vector"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "vector_geometry_change"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-cyclohexyl",
          "to": "R-cyclopentyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_089",
      "strategy_name": "Saturated N-heterocycle ring contraction",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_contraction",
      "required_motif": [
        "attachment-defined piperidine ring implicated in oxidative turnover"
      ],
      "edit_instruction": "Contract piperidine to attachment-matched pyrrolidine.",
      "property_liability_or_mechanism": [
        "saturated N-heterocycle oxidation and conformational binding"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the five-membered ring preserves nitrogen presentation"
      ],
      "preserve_constraints": [
        "nitrogen attachment identity and substituent vector"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "metabolic_switching",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "N-substituted piperidine",
          "to": "attachment-matched pyrrolidine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_090",
      "strategy_name": "Saturated carbocycle ring expansion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_expansion",
      "required_motif": [
        "attachment-defined cyclopentyl ring with a mapped ring soft spot"
      ],
      "edit_instruction": "Expand cyclopentyl to attachment-matched cyclohexyl.",
      "property_liability_or_mechanism": [
        "site-specific saturated-ring oxidation and topology-dependent CYP binding"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "expansion moves or shields the mapped site and added lipophilicity is acceptable"
      ],
      "preserve_constraints": [
        "attachment identity and intended exit vector"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "metabolic_instability"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-cyclopentyl",
          "to": "R-cyclohexyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_091",
      "strategy_name": "Saturated N-heterocycle ring expansion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_expansion",
      "required_motif": [
        "attachment-defined pyrrolidine with topology-dependent microsomal turnover"
      ],
      "edit_instruction": "Expand pyrrolidine to attachment-matched piperidine.",
      "property_liability_or_mechanism": [
        "N-heterocycle oxidation and topology-dependent productive binding"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the larger ring specifically removes an unfavorable metabolic presentation"
      ],
      "preserve_constraints": [
        "nitrogen attachment and substituent vector"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "new_ring_oxidation",
        "lipophilicity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "N-substituted pyrrolidine",
          "to": "attachment-matched piperidine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_092",
      "strategy_name": "Cyclohexane carbon-to-oxygen ring-atom replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring_atom_replacement",
      "required_motif": [
        "attachment-defined cyclohexane containing a replaceable CH2"
      ],
      "edit_instruction": "Replace one specified cyclohexane CH2 with oxygen to form the corresponding tetrahydropyran.",
      "property_liability_or_mechanism": [
        "saturated-ring oxidation and excessive local lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "non-core_substituent"
      ],
      "applicable_when": [
        "the chosen ring atom is nonpharmacophoric and added polarity is tolerated"
      ],
      "preserve_constraints": [
        "ring size, attachment identities, and relative vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "ether_adjacent_oxidation"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "attachment-defined cyclohexane",
          "to": "attachment-matched tetrahydropyran"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_093",
      "strategy_name": "Cyclohexyl-to-bicyclo[3.1.0]hexyl topology replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "matched_ring_replacement",
      "required_motif": [
        "attachment-defined cyclohexyl group with oxidation-prone conformational presentation"
      ],
      "edit_instruction": "Replace cyclohexyl with attachment-matched bicyclo[3.1.0]hexyl.",
      "property_liability_or_mechanism": [
        "saturated-ring oxidation and conformational accessibility"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the bicyclic topology reproduces the required substituent vector"
      ],
      "preserve_constraints": [
        "attachment identity and relative exit vector"
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-cyclohexyl",
          "to": "R-bicyclo[3.1.0]hexyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_094",
      "strategy_name": "Piperidine-to-3-azabicyclo[3.1.0]hexane topology replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "matched_ring_replacement",
      "required_motif": [
        "attachment-defined piperidine with ring oxidation or conformational liability"
      ],
      "edit_instruction": "Replace piperidine with attachment-matched 3-azabicyclo[3.1.0]hexane.",
      "property_liability_or_mechanism": [
        "N-heterocycle oxidation and productive conformational binding"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the bicyclic amine preserves the required nitrogen vector and ionization"
      ],
      "preserve_constraints": [
        "nitrogen attachment identity and relative substituent vector"
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "pKa_shift",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "substituted piperidine",
          "to": "attachment-matched 3-azabicyclo[3.1.0]hexane"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_095",
      "strategy_name": "tert-Butyl-to-1-(trifluoromethyl)cyclopropyl replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "metabolically_hardened_group_replacement",
      "required_motif": [
        "tert-butyl group implicated in oxidative metabolism"
      ],
      "edit_instruction": "Replace tert-butyl with 1-(trifluoromethyl)cyclopropyl at the same attachment atom.",
      "property_liability_or_mechanism": [
        "tert-butyl C-H oxidation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "a similarly bulky hydrophobic substituent is required"
      ],
      "preserve_constraints": [
        "single scaffold attachment and approximate steric volume"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "lipophilicity_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(CH3)3",
          "to": "R-C1(CF3)CC1"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_096",
      "strategy_name": "Morpholine-to-2,6-dimethylmorpholine shielding",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "alpha_carbon_methyl_shielding",
      "required_motif": [
        "morpholine whose carbons alpha to oxygen or nitrogen are oxidation-prone"
      ],
      "edit_instruction": "Add methyl groups at both 2 and 6 positions of morpholine.",
      "property_liability_or_mechanism": [
        "morpholine ring oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "2,6-disubstitution does not clash with the target-binding site"
      ],
      "preserve_constraints": [
        "morpholine nitrogen attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "stereochemistry_creation",
        "lipophilicity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "N-substituted morpholine",
          "to": "N-substituted 2,6-dimethylmorpholine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_097",
      "strategy_name": "Para-phenyl-to-bicyclo[1.1.1]pentane replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "aromatic_to_saturated_bioisostere",
      "required_motif": [
        "1,4-disubstituted phenyl ring compatible with linearized saturated vector mimicry"
      ],
      "edit_instruction": "Replace para-disubstituted phenyl with 1,3-disubstituted bicyclo[1.1.1]pentane using the same two flanking attachments.",
      "property_liability_or_mechanism": [
        "aromatic oxidation, bioactivation, and aromatic lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "aromatic pi interactions are not essential and the BCP vector geometry is acceptable"
      ],
      "preserve_constraints": [
        "two attachment identities and approximate para-vector relationship"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "R-1,4-phenyl-R'",
          "to": "R-1,3-bicyclo[1.1.1]pentane-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_098",
      "strategy_name": "Bicyclo[1.1.1]pentane bridgehead fluorination",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "bridgehead_fluorination",
      "required_motif": [
        "bicyclo[1.1.1]pentane with a free metabolically accessible bridgehead C-H"
      ],
      "edit_instruction": "Replace the specified free BCP bridgehead hydrogen with fluorine.",
      "property_liability_or_mechanism": [
        "bridgehead oxidation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the bridgehead is not an attachment point and fluorination preserves target affinity"
      ],
      "preserve_constraints": [
        "BCP attachment identities and topology"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "BCP bridgehead-H",
          "to": "BCP bridgehead-F"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_099",
      "strategy_name": "Stereochemical inversion at a metabolism-sensitive center",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "stereochemical_inversion",
      "required_motif": [
        "defined stereocenter whose configuration affects microsomal turnover"
      ],
      "edit_instruction": "Invert the configuration of the specified stereocenter without changing molecular connectivity.",
      "property_liability_or_mechanism": [
        "stereoselective productive CYP binding"
      ],
      "allowed_modification_scope": [
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "both enantiomers retain useful target activity and the metabolic difference is configuration-dependent"
      ],
      "preserve_constraints": [
        "all connectivity and every other stereocenter"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-configured metabolism-sensitive center",
          "to": "S-configured center with identical connectivity"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_100",
      "strategy_name": "Alpha-branched shielding of a thioether",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alpha_methyl_substitution",
      "required_motif": [
        "thioether with an oxidation-prone alpha-CH2"
      ],
      "edit_instruction": "Replace the specified thioether-adjacent CH2 with CH(CH3).",
      "property_liability_or_mechanism": [
        "sulfur-adjacent carbon oxidation and thioether metabolic accessibility"
      ],
      "allowed_modification_scope": [
        "side_chain_only",
        "linker"
      ],
      "applicable_when": [
        "alpha branching is compatible with the local binding pocket"
      ],
      "preserve_constraints": [
        "thioether connectivity"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "S_oxidation",
        "new_methyl_oxidation"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-S-CH2-R'",
          "to": "R-S-CH(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_101",
      "strategy_name": "Saturated aza-ring carbon-to-silicon replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "carbon_to_silicon_ring_atom_replacement",
      "required_motif": [
        "saturated aza-ring containing a replaceable nonpharmacophoric CH2"
      ],
      "edit_instruction": "Replace the selected ring CH2 with Si(CH3)2 while maintaining ring closure.",
      "property_liability_or_mechanism": [
        "carbon-centered ring oxidation and altered lipophilic topology"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "silicon substitution preserves target geometry and new Si-associated metabolism is acceptable"
      ],
      "preserve_constraints": [
        "ring size, nitrogen position, and ring attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "metabolic_switching",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "aza-ring -CH2-",
          "to": "aza-ring -Si(CH3)2-"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_102",
      "strategy_name": "Piperidine-to-azetidine ring contraction",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_contraction",
      "required_motif": [
        "piperidine ring whose nitrogen presentation can be reproduced by azetidine"
      ],
      "edit_instruction": "Replace piperidine with attachment-matched azetidine at the same nitrogen-linked pharmacophore position.",
      "property_liability_or_mechanism": [
        "saturated N-heterocycle oxidation and basicity-dependent metabolism"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the substantially smaller ring preserves the required amine vector"
      ],
      "preserve_constraints": [
        "nitrogen attachment identity"
      ],
      "expected_directional_changes": [
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "N-substituted piperidine",
          "to": "N-substituted azetidine"
        }
      ]
    }
  ]
}
```