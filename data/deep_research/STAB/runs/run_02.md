## 1. Compact research and operation audit

search_scope: mode=precision-mode; three-pass literature discovery, seeded gap audit, and open-ended expansion across HLM oxidation, hydrolysis, conjugation-relevant motifs, soft spots, physicochemical edits, and topology/conformation; primary experimental literature prioritized  
sources: sources_included=20; sources_used_directly=19; full_primary_results_examined=1; review_depth={full-text examined:1, abstract/figure examined:19, metadata screened:0, secondary citation only:0}  
operations: seed_parents_accounted=13/13; regression_anchors_accounted=0/0; prompt_seed_children_audited=103; discovered_operations_audited=13; explicit_seed_alternatives_registered=yes; resolved_no_atomic_child_directives=[STAB-OPEN-001, STAB-OPEN-002, STAB-OPEN-003, STAB-OPEN-004, STAB-OPEN-005, STAB-OPEN-006]; all_prompt_seed_targeted_searches_completed=yes  
retained: higher_level_ids=[HLM_STAB_001, HLM_STAB_002, HLM_STAB_003, HLM_STAB_004, HLM_STAB_005, HLM_STAB_006, HLM_STAB_007]; retained_higher_level=7; concrete_retained=73; concrete_retained_by_evidence_basis={direct_HLM:0, metabolism_proxy:0, physicochemical_rationale:4, medicinal_chemistry_heuristic:30, mechanistic_hypothesis:39}  
disposition: concrete_candidates_examined=116; exact_operational_duplicates_merged=3; excluded_chemically_invalid=0; excluded_mechanistically_indefensible=0; excluded_evidence_unverified=40; excluded_out_of_scope=0  
higher_level_without_concrete: 0  
final_expansion_new_operations: 5  
candidate_equation: 116 = 73 + 3 + 0 + 0 + 40 + 0  
source_reconciliation: sources_included=20; sources_used_directly=19; evidence-table row count=20; supported_strategy_id union count=80; frozen_strategy_id count=80; JSON_strategy_ids=frozen_strategy_ids=yes; unsupported_frozen_strategy_ids=[]; unknown_supported_strategy_ids=[]; duplicate_final_operation_signatures=[]  
source_exclusion_audit: blocked_sources=9; overlaps_detected=0; blocked_sources_used=0  
untracked_screening: broad discovery-result triage and metadata exclusions were not prospectively tracked; search_limitations: several primary full texts were inaccessible; exact HLM values/conditions were often unavailable; the final expansion pass yielded five newly registered operations and the web-search quota was exhausted before a required subsequent zero-new targeted pass, so saturation is not claimed

| operation_id | atomic_operation | disposition | final_ref |
| ------------ | ---------------- | ----------- | --------- |
| STAB-SEED-01.01 | aryl C-H -> aryl C-F at mapped oxidation-prone carbon; H-to-F substitution | retained_strategy_id | HLM_STAB_008 |
| STAB-SEED-01.02 | terminal phenyl para-C-H -> para-C-Cl; H-to-Cl substitution | retained_strategy_id | HLM_STAB_009 |
| STAB-SEED-01.03 | aryl C-H -> aryl C-CN at mapped oxidation-prone carbon; H-to-CN substitution | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-01.04 | phenyl ortho-CH -> 2-pyridyl N with fixed attachments; ring-atom replacement | retained_strategy_id | HLM_STAB_010 |
| STAB-SEED-01.05 | phenyl meta-CH -> 3-pyridyl N with fixed attachments; ring-atom replacement | retained_strategy_id | HLM_STAB_011 |
| STAB-SEED-01.06 | phenyl para-CH -> 4-pyridyl N with fixed attachments; ring-atom replacement | retained_strategy_id | HLM_STAB_012 |
| STAB-SEED-01.07 | electron-rich phenyl -> pyrimidinyl ring with matched attachment vectors; heteroaryl replacement | retained_strategy_id | HLM_STAB_013 |
| STAB-SEED-02.01 | benzylic -CH2- -> -CF2- with the same two attachments; geminal fluorination | retained_strategy_id | HLM_STAB_014 |
| STAB-SEED-02.02 | benzylic -CH2- -> -C(CH3)2- with same two attachments; geminal substitution | retained_strategy_id | HLM_STAB_015 |
| STAB-SEED-02.03 | benzylic -CH2- -> -C(=O)- with same two attachments; oxidation-state editing | retained_strategy_id | HLM_STAB_016 |
| STAB-SEED-02.04 | benzylic -CH2- -> -O- with same two attachments; atom replacement | retained_strategy_id | HLM_STAB_017 |
| STAB-SEED-02.05 | benzylic -CH2- -> -NH- with same two attachments; atom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-02.06 | 1,1-disubstituted benzylic methylene linker -> 1,1-disubstituted cyclopropyl linker; ring replacement | retained_strategy_id | HLM_STAB_018 |
| STAB-SEED-02.07 | Ar-CH2-R -> Ar-R direct bond; benzylic-center deletion | retained_strategy_id | HLM_STAB_019 |
| STAB-SEED-03.01 | allylic C-H -> allylic C-F at mapped soft spot; H-to-F substitution | retained_strategy_id | HLM_STAB_020 |
| STAB-SEED-03.02 | allylic C-H -> allylic C-D at mapped soft spot; isotope substitution | retained_strategy_id | HLM_STAB_021 |
| STAB-SEED-03.03 | allylic n-propyl tail -> allylic isopropyl tail with unchanged carbon count; skeletal branching | retained_strategy_id | HLM_STAB_022 |
| STAB-SEED-03.04 | allylic -CH2- -> -CH(CH3)- at mapped soft spot; mono-methyl substitution | retained_strategy_id | HLM_STAB_023 |
| STAB-SEED-03.05 | pent-4-en-1-yl side chain -> cyclopent-2-en-1-yl side chain at the same attachment; ring closure | retained_strategy_id | HLM_STAB_024 |
| STAB-SEED-03.06 | allylic -CH2- spacer -> direct bond to adjacent fragment; carbon deletion | retained_strategy_id | HLM_STAB_025 |
| STAB-SEED-03.07 | aliphatic C-H -> aliphatic C-F at mapped soft spot; H-to-F substitution | retained_strategy_id | HLM_STAB_026 |
| STAB-SEED-03.08 | aliphatic C-H -> aliphatic C-D at mapped soft spot; isotope substitution | retained_strategy_id | HLM_STAB_027 |
| STAB-SEED-03.09 | n-propyl side chain -> isopropyl side chain at the same attachment; skeletal branching | retained_strategy_id | HLM_STAB_028 |
| STAB-SEED-03.10 | aliphatic -CH2- -> -CH(CH3)- at mapped soft spot; mono-methyl substitution | retained_strategy_id | HLM_STAB_029 |
| STAB-SEED-03.11 | n-butyl side chain -> cyclobutyl side chain at the same attachment; ring closure | retained_strategy_id | HLM_STAB_030 |
| STAB-SEED-03.12 | aliphatic -CH2- spacer -> direct bond to adjacent fragment; carbon deletion | retained_strategy_id | HLM_STAB_031 |
| STAB-SEED-04.01 | Ar-O-CH2-R -> Ar-CH2-R; ether-oxygen deletion | retained_strategy_id | HLM_STAB_032 |
| STAB-SEED-04.02 | Ar-O-CH3 -> Ar-O-CHF2; methyl-to-difluoromethyl ether replacement | retained_strategy_id | HLM_STAB_033 |
| STAB-SEED-04.03 | Ar-O-CH3 -> Ar-O-CF3; methyl-to-trifluoromethyl ether replacement | retained_strategy_id | HLM_STAB_034 |
| STAB-SEED-04.04 | Ar-O-alkyl -> Ar-O-cyclopropyl; cycloalkyl ether replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-04.05 | Ar-O-alkyl -> Ar-O-C(=O)-NR2; ether-to-carbamate replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-04.06 | Ar-O-alkyl -> Ar-O-pyridyl; heteroaryl ether replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-05.01 | acyclic N-alkyl amine -> matched N-substituted pyrrolidine; cyclization | retained_strategy_id | HLM_STAB_035 |
| STAB-SEED-05.02 | N-methyl amine -> N-isopropyl amine; steric substitution at nitrogen | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-05.03 | N-methyl amine -> N-cyclopropyl amine; N-cyclopropyl substitution | retained_strategy_id | HLM_STAB_036 |
| STAB-SEED-05.04 | N-alkyl amine -> corresponding amide at the mapped nitrogen; functional-group replacement | retained_strategy_id | HLM_STAB_037 |
| STAB-SEED-05.05 | N-alkyl amine -> corresponding carbamate at the mapped nitrogen; functional-group replacement | retained_strategy_id | HLM_STAB_038 |
| STAB-SEED-05.06 | N-alkyl amine -> corresponding sulfonamide at the mapped nitrogen; functional-group replacement | retained_strategy_id | HLM_STAB_039 |
| STAB-SEED-05.07 | tertiary N-alkyl amine -> secondary amine by deleting one labile N-alkyl group; dealkylation | retained_strategy_id | HLM_STAB_040 |
| STAB-SEED-05.08 | acyclic N-alkyl amine -> matched N-substituted piperidine; cyclization | retained_strategy_id | HLM_STAB_081 |
| STAB-SEED-06.01 | oxidation-prone pendant amine -> C-H at its attachment point; amine deletion | retained_strategy_id | HLM_STAB_041 |
| STAB-SEED-06.02 | piperidine ring CH2 -> morpholine O at a non-pharmacophore carbon; ring-atom replacement | retained_strategy_id | HLM_STAB_042 |
| STAB-SEED-06.03 | amine alpha-CH2 -> alpha-CHF; alpha-fluorination | retained_strategy_id | HLM_STAB_043 |
| STAB-SEED-06.04 | amine alpha-CH2 -> alpha-CH(CH3); alpha-methyl substitution | retained_strategy_id | HLM_STAB_044 |
| STAB-SEED-06.05 | primary alkyl amine R-CH2-NH2 -> amide R-C(=O)-NH2; oxidative-deamination-resistant replacement | retained_strategy_id | HLM_STAB_045 |
| STAB-SEED-07.01 | ester R-C(=O)-OR' -> amide R-C(=O)-NR'R'' with matched acyl attachment; ester-to-amide replacement | retained_strategy_id | HLM_STAB_046 |
| STAB-SEED-07.02 | ester R-C(=O)-OR' -> carbamate R-O-C(=O)-NR'R'' preserving principal exits; ester-to-carbamate replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-07.03 | ester R-C(=O)-OR' -> ether R-CH2-OR' preserving principal exits; carbonyl deletion/replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-07.04 | ester R-C(=O)-OR' -> ketone R-C(=O)-R' preserving principal exits; heteroatom-to-carbon replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-07.05 | ester two-vector motif -> 1,2,4-oxadiazole with matched vectors; bioisosteric replacement | retained_strategy_id | HLM_STAB_049 |
| STAB-SEED-07.06 | ester two-vector motif -> 1,3,4-oxadiazole with matched vectors; bioisosteric replacement | retained_strategy_id | HLM_STAB_050 |
| STAB-SEED-07.07 | ester two-vector motif -> 1,2,4-triazole with matched vectors; bioisosteric replacement | retained_strategy_id | HLM_STAB_051 |
| STAB-SEED-08.01 | secondary amide N-H -> N-CH3; amide steric shielding/N-methylation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.02 | amide alpha-CH2 -> alpha-CHF; electronic tuning near hydrolysis-prone amide | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.03 | R-C(=O)-NH-R' -> R-NH-C(=O)-R'; reverse-amide replacement with swapped C/N orientation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.04 | amide two-vector motif -> 1,2,4-triazole with matched vectors; heterocycle replacement | retained_strategy_id | HLM_STAB_052 |
| STAB-SEED-08.05 | amide linker -> direct C-C/C-N bond preserving principal exits; amide deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.06 | carbamate N-H -> N-CH3; carbamate steric shielding/N-methylation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.07 | alkyl carbamate O-CH2 -> O-CHF; electronic tuning near hydrolysis-prone carbamate | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.08 | R-O-C(=O)-NH-R' -> R-NH-C(=O)-O-R'; reverse-carbamate orientation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.09 | carbamate two-vector motif -> 1,2,4-oxadiazole with matched vectors; heterocycle replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-08.10 | carbamate linker -> direct bond preserving principal exits; carbamate deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-09.01 | thioether R-S-R' -> sulfone R-S(=O)2-R'; oxidation-state replacement | retained_strategy_id | HLM_STAB_053 |
| STAB-SEED-09.02 | thioether R-S-R' -> sulfoxide R-S(=O)-R'; oxidation-state replacement | retained_strategy_id | HLM_STAB_054 |
| STAB-SEED-09.03 | thioether R-S-R' -> ether R-O-R'; sulfur-to-oxygen atom replacement | retained_strategy_id | HLM_STAB_055 |
| STAB-SEED-09.04 | thioether R-S-R' -> carbon linker R-CH2-R'; sulfur-to-carbon replacement | retained_strategy_id | HLM_STAB_056 |
| STAB-SEED-10.01 | phenol Ar-OH -> Ar-H; phenolic group deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.02 | phenol Ar-OH -> Ar-O-CHF2; fluoroalkyl masking | retained_strategy_id | HLM_STAB_057 |
| STAB-SEED-10.03 | phenol ortho-C-H -> ortho-C-CH3 while retaining OH; steric shielding | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.04 | phenol ortho-C-H -> ortho-C-F while retaining OH; electronic tuning | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.05 | catechol Ar-(OH)2 -> monophenol Ar-OH by deleting one OH; functional-group deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.06 | catechol adjacent OH groups -> methylenedioxy ring; cyclic masking | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.07 | catechol carbon adjacent to OH -> C-CH3; steric shielding | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.08 | catechol ring C-H -> C-F while retaining both OH groups; electronic tuning | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.09 | aniline Ar-NH2 -> Ar-H; aniline deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.10 | aniline Ar-NH2 -> Ar-NH-C(=O)CH3; acyl masking | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.11 | aniline ortho-C-H -> ortho-C-CH3 while retaining NH2; steric shielding | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-10.12 | aniline ring C-H -> C-F adjacent/para to NH2; electronic tuning | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-11.01 | terminal flexible alkyl side chain -> one-carbon-shorter alkyl side chain; chain shortening | retained_strategy_id | HLM_STAB_058 |
| STAB-SEED-11.02 | flexible linker A-CH2-CH2-B -> A-CH2-B; linker shortening | retained_strategy_id | HLM_STAB_059 |
| STAB-SEED-11.03 | oxygen-containing side chain A-O-CH2-R -> A-CH2-R; heteroatom deletion | retained_strategy_id | HLM_STAB_060 |
| STAB-SEED-11.04 | heteroatom-containing linker A-CH2-O-CH2-B -> A-CH2-CH2-B; linker atom replacement | retained_strategy_id | HLM_STAB_061 |
| STAB-SEED-11.05 | flexible side-chain C-C single bond -> C=C double bond with same endpoints; bond-order editing | retained_strategy_id | HLM_STAB_062 |
| STAB-SEED-11.06 | flexible linker A-CH2-CH2-B -> A-CH=CH-B; bond-order editing | retained_strategy_id | HLM_STAB_063 |
| STAB-SEED-11.07 | n-pentyl side chain -> cyclopentyl side chain at the same attachment; cyclization | retained_strategy_id | HLM_STAB_064 |
| STAB-SEED-11.08 | A-(CH2)4-B flexible linker -> 1,4-disubstituted cyclobutane retaining A and B exits; cyclization | retained_strategy_id | HLM_STAB_065 |
| STAB-SEED-11.09 | phenyl-cyclohexyl unit joined by one rotatable bond -> tetralin unit with matched external exits; ring fusion | retained_strategy_id | HLM_STAB_066 |
| STAB-SEED-11.10 | flexible side-chain methylene pair -> cyclopropyl unit retaining attachment; conformational restriction | retained_strategy_id | HLM_STAB_067 |
| STAB-SEED-11.11 | flexible linker A-CH2-CH2-B -> A-cyclopropyl-B with matched exits; conformational restriction | retained_strategy_id | HLM_STAB_068 |
| STAB-SEED-11.12 | biphenyl unit -> naphthalene unit with matched external exits; ring fusion | retained_strategy_id | HLM_STAB_069 |
| STAB-SEED-11.13 | ortho-accessible biaryl -> ortho,ortho'-methylene-bridged biaryl preserving external exits; bridge installation | retained_strategy_id | HLM_STAB_082 |
| STAB-SEED-12.01 | saturated carbocycle C6 ring -> C5 ring with preserved attachment identities/vectors; ring contraction | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-12.02 | saturated carbocycle C5 ring -> C6 ring with preserved attachment identities/vectors; ring expansion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-12.03 | saturated carbocycle ring CH2 -> O at mapped soft spot with preserved exits; ring-atom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-12.04 | saturated carbocycle -> matched saturated bridged/spiro carbocycle preserving attachment identities/vectors; matched-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-12.05 | piperidine C6 N-heterocycle -> pyrrolidine C5 N-heterocycle with matched N attachment and mapped carbon exit; ring contraction | retained_strategy_id | HLM_STAB_070 |
| STAB-SEED-12.06 | pyrrolidine C5 N-heterocycle -> piperidine C6 N-heterocycle with preserved N/exit identities; ring expansion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-12.07 | piperidine ring CH2 -> morpholine O with preserved N and exit vectors; ring-atom replacement | exact_duplicate_of | HLM_STAB_042 |
| STAB-SEED-12.08 | saturated N-heterocycle -> matched azetidine/pyrrolidine/piperidine ring analogue preserving N attachment and exits; matched-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-SEED-13.01 | aliphatic linker CH2 -> O with same two attachments; carbon-to-heteroatom replacement | retained_strategy_id | HLM_STAB_071 |
| STAB-SEED-13.02 | phenyl -> pyrimidinyl ring with matched attachment vectors; aryl-to-heteroaryl replacement for lipophilicity | retained_strategy_id | HLM_STAB_072 |
| STAB-SEED-13.03 | nonessential terminal alkyl substituent -> one-carbon-shorter alkyl; alkyl trimming | retained_strategy_id | HLM_STAB_073 |
| STAB-SEED-13.04 | terminal alkyl C-H -> alcohol C-OH at solvent-exposed site; polar-group installation | retained_strategy_id | HLM_STAB_074 |
| STAB-DISC-001 | terminal phenyl para-C-H -> para-C-Cl; H-to-Cl substitution | exact_duplicate_of | HLM_STAB_009 |
| STAB-DISC-002 | pyrazole N-H -> N-ethyl pyrazole; N-alkyl masking | retained_strategy_id | HLM_STAB_075 |
| STAB-DISC-003 | aryl-SO2-CH2CH2OCH3 -> aryl-SO2-CH3; side-chain trimming | retained_strategy_id | HLM_STAB_076 |
| STAB-DISC-004 | aryl-tert-butyl -> aryl-1-(trifluoromethyl)cyclopropyl; bioisosteric replacement | retained_strategy_id | HLM_STAB_077 |
| STAB-DISC-005 | Ar-O-CH2-heteroaryl -> Ar-CH2-O-heteroaryl; linker-order swap | retained_strategy_id | HLM_STAB_078 |
| STAB-DISC-006 | R-S-cyclopropyl thioether -> R-S(=NH)-cyclopropyl sulfilimine; sulfur functional-group replacement | retained_strategy_id | HLM_STAB_079 |
| STAB-DISC-007 | carbon center in saturated heterocycle -> silicon center at same ring position; C/Si atom switch | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-DISC-008 | tert-butyl -> 1-(trifluoromethyl)cyclobutyl; fluorinated ring bioisosteric replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-DISC-009 | N-methyl C-H3 -> N-CD3; isotope substitution at N-dealkylation soft spot | retained_strategy_id | HLM_STAB_080 |
| STAB-DISC-010 | lactone C(=O)-O ring linkage -> lactam C(=O)-NH ring linkage with matched ring size/exits; O-to-N replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-DISC-011 | ketone R-C(=O)-R' -> secondary alcohol R-CH(OH)-R'; carbonyl reduction-state replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-DISC-012 | aldehyde R-CHO -> nitrile R-CN; carbonyl bioisosteric replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| STAB-DISC-013 | tertiary N-alkyl amine -> secondary amine by deleting one N-alkyl group; dealkylation to reduce N-oxidation/iminium liability | exact_duplicate_of | HLM_STAB_040 |

## 2. Compact evidence

| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | ---------------------- | ------------ | ---------------------- | ---------- |
| S01 | [S01] Kramer C et al. *Learning Medicinal Chemistry ADMET Rules from Cross-Company Matched Molecular Pairs Analysis (MMPA).* J Med Chem. 2017. DOI 10.1021/acs.jmedchem.7b00935. citeturn14view0turn16view0turn17view1 | [S01] primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships | full-text examined | HLM_STAB_001, HLM_STAB_002, HLM_STAB_009, HLM_STAB_058, HLM_STAB_059, HLM_STAB_071, HLM_STAB_072, HLM_STAB_073, HLM_STAB_074, HLM_STAB_075, HLM_STAB_076 | aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level |
| S02 | [S02] Dossetter AG, Douglas AT, O’Donnell C. *Matched molecular pair analysis of HLM stability for heterocyclic replacements of disubstituted benzene.* MedChemComm. 2012;3:1164–1169. DOI 10.1039/C2MD20155K. citeturn31search3turn19search10 | [S02] primary MMPA; HLM metabolic stability; benzene→5/6-member heteroarene family, including pyridyl positional replacements | abstract/figure examined | HLM_STAB_010, HLM_STAB_011, HLM_STAB_012, HLM_STAB_013, HLM_STAB_072 | abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support |
| S03 | [S03] Dossetter AG. *Matched molecular pair analysis of HLM stability for methylene substitutions or replacements.* MedChemComm. 2012;3:1518–1525. DOI 10.1039/C2MD20226C. citeturn28search9turn26search5 | [S03] primary MMPA; HLM metabolic stability; CH2→metabolic-blocking-group transformation family | abstract/figure examined | HLM_STAB_014, HLM_STAB_015, HLM_STAB_016, HLM_STAB_017, HLM_STAB_018, HLM_STAB_019, HLM_STAB_059, HLM_STAB_060, HLM_STAB_061, HLM_STAB_071 | abstract/figure only; 24 transformations and 4 beneficial reported, but the four exact beneficial targets were not visible; specific CH2 cards therefore use mechanistic family support |
| S04 | [S04] Dossetter AG. *Statistical analysis of in vitro HLM metabolic stability of small phenyl substituents.* Bioorg Med Chem. 2010;18:4405–4414. DOI 10.1016/j.bmc.2010.04.077. citeturn13search0 | [S04] primary statistical HLM analysis; small aryl-substituent edits including halogen substitution | abstract/figure examined | HLM_STAB_008, HLM_STAB_009 | abstract/figure only; exact position-specific matched-pair values were not available |
| S05 | [S05] Barnes-Seeman D et al. *Metabolically Stable tert-Butyl Replacement.* ACS Med Chem Lett. DOI 10.1021/ml400045j. citeturn35search2turn35search6 | [S05] primary analogue study; in vitro metabolic stability including HLM; aryl tert-butyl→1-(trifluoromethyl)cyclopropyl | abstract/figure examined | HLM_STAB_077 | abstract/figure only; numerical parent/child HLM conditions were not fully verified |
| S06 | [S06] Namjoshi OA et al. *Search for α3β2/3γ2 Subtype Selective Ligands That Are Stable on Human Liver Microsomes.* 2012; PMCID PMC3529916; no DOI found. citeturn24search2 | [S06] primary analogue study; HLM stability; amide and oxadiazole bioisosteres were more stable than the parent series member | abstract/figure examined | HLM_STAB_004, HLM_STAB_046, HLM_STAB_049, HLM_STAB_050 | abstract/figure only; exact oxadiazole regioisomer and full numerical assay details were not recovered; nonexact oxadiazole card is mechanistic-family support |
| S07 | [S07] Ong HW et al. 1,2,4-triazole amide-bioisostere optimization study. 2024; PMCID PMC11284802; PMID 38959455; no DOI found. citeturn30search2 | [S07] primary analogue study; human and mouse microsomal plus hepatocyte stability; amide→1,2,4-triazole improved metabolic stability | abstract/figure examined | HLM_STAB_051, HLM_STAB_052 | abstract/figure only; exact comparison is amide→triazole; ester→triazole use is mechanistic extrapolation rather than an exact edit |
| S08 | [S08] Aprile S et al. *1,2,4-Oxadiazole-Bearing Pyrazoles as Metabolically Stable Analogues.* 2021; PMCID PMC8040252; no DOI found. citeturn24search10 | [S08] primary analogue study; microsomal metabolic stability; ester→1,2,4-oxadiazole replacement | abstract/figure examined | HLM_STAB_049 | abstract/figure only; full matched HLM values and conditions were not verified |
| S09 | [S09] Llona-Minguez S et al. Structure–metabolism relationship study of microsomal stability. 2017; PMCID PMC6072423; no DOI found. citeturn33search2 | [S09] primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching | abstract/figure examined | HLM_STAB_003, HLM_STAB_020, HLM_STAB_022, HLM_STAB_023, HLM_STAB_025, HLM_STAB_026, HLM_STAB_028, HLM_STAB_029, HLM_STAB_031, HLM_STAB_037, HLM_STAB_038, HLM_STAB_039, HLM_STAB_040, HLM_STAB_041, HLM_STAB_042, HLM_STAB_043, HLM_STAB_044, HLM_STAB_045 | abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support |
| S10 | [S10] Hamaguchi W et al. MP-10 analogue optimization study. *Chemical & Pharmaceutical Bulletin.* 2014; bibliographic details need verification; no DOI found. citeturn19search14 | [S10] primary analogue study; mouse and human microsomal metabolic stability; phenoxymethyl→oxymethyl linker-order change improved stability | abstract/figure examined | HLM_STAB_078 | abstract/figure only; full parent/child assay values were not recovered |
| S11 | [S11] Taft BR et al. *Discovery and Preclinical Pharmacology of INE963.* 2022; PMCID PMC9278664; no DOI found. citeturn25search29 | [S11] primary lead-optimization study; HLM stability reported at 0.5 and 6 μM; piperidine→pyrrolidine ring contraction in the optimized series | abstract/figure examined | HLM_STAB_070 | abstract/figure only; causal isolation of ring contraction from other series changes was not fully verified |
| S12 | [S12] Gioé-Gallo C et al. *Conformational Restriction of Designer Drugs Reveals Structure–Metabolism Relationships.* 2025; PMCID PMC12406204; no DOI found. citeturn25search32 | [S12] primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability | abstract/figure examined | HLM_STAB_005, HLM_STAB_024, HLM_STAB_030, HLM_STAB_062, HLM_STAB_063, HLM_STAB_064, HLM_STAB_065, HLM_STAB_066, HLM_STAB_067, HLM_STAB_068, HLM_STAB_069, HLM_STAB_082 | abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations |
| S13 | [S13] *Aromatic–Amine Pendants Produce Highly Potent and Metabolically Improved Analogues.* J Med Chem. 2020;63:1671 et seq.; bibliographic details need verification; no DOI found. citeturn25search8 | [S13] primary analogue study; metabolic-stability ratios; acyclic/aromatic amine pendant→pyrrolidine or piperidine improved stability | abstract/figure examined | HLM_STAB_035, HLM_STAB_042, HLM_STAB_081 | abstract/figure only; exact HLM assay conditions and complete bibliography were not recovered |
| S14 | [S14] *Discovery of Novel, Potent Benzamide Inhibitors of 11β-HSD1.* J Med Chem. DOI 10.1021/jm800310g. citeturn22search16 | [S14] primary analogue study; HLM compound remaining; N-cyclopropyl analogue reported 81% remaining at 30 min | abstract/figure examined | HLM_STAB_036 | abstract/figure only; the exact parent comparator required for direct-HLM verification was not visible |
| S15 | [S15] *Late-Stage Conversion of a Metabolically Labile Aryl Methyl Ether to Fluoroalkyl Analogues.* 2020; PMCID PMC7358012; no DOI found. citeturn23search5 | [S15] primary analogue chemistry/metabolism study; aryl OMe and phenol→fluoroalkoxy analogue family intended to address metabolic lability | abstract/figure examined | HLM_STAB_032, HLM_STAB_033, HLM_STAB_034, HLM_STAB_057 | abstract/figure only; exact HLM numerical comparisons were not fully recovered; bounded-family support only |
| S16 | [S16] *Methyl Effect on the Metabolism, Chemical Stability, and Related Properties of a Nitrogen Heterocycle Series.* PMCID PMC9631887; no DOI found. citeturn26search24 | [S16] primary analogue study; microsomal metabolism; N-methylation at the heterocyclic nitrogen was protective in the reported series | abstract/figure examined | HLM_STAB_075 | abstract/figure only; narrow heterocycle series, so transferability is uncertain |
| S17 | [S17] *Physicochemical and in Vitro Parameters Relevant for Drug Discovery of S-Cyclopropyl Sulfilimines.* J Med Chem. 2025. DOI 10.1021/acs.jmedchem.4c02714. citeturn35search4 | [S17] primary analogue property study; HLM stability; S-cyclopropyl sulfilimines showed generally high HLM stability | abstract/figure examined | HLM_STAB_006, HLM_STAB_053, HLM_STAB_054, HLM_STAB_055, HLM_STAB_056, HLM_STAB_079 | abstract/figure only; sulfilimine is the directly bounded family; sulfone, sulfoxide, ether, and carbon-linker cards are mechanistic sulfur-oxidation extrapolations |
| S18 | [S18] Jiang J et al. *Effect of N-methyl deuteration on metabolism and pharmacokinetics.* 2016; no DOI found. citeturn36search28 | [S18] primary experimental study; HLM metabolism rates; N-CH3→N-CD3 reduced metabolism rates by 49.7% and 72.9% in reported comparisons | abstract/figure examined | HLM_STAB_007, HLM_STAB_021, HLM_STAB_027, HLM_STAB_080 | abstract/figure only; complete HLM assay conditions were not verified, so no direct_HLM designation |
| S19 | [S19] Awalt JK et al. *European Journal of Medicinal Chemistry.* 2024;280:116921; no DOI found. citeturn32search5 | [S19] primary analogue study; HLM intrinsic clearance; branching and side-chain changes gave mixed effects, including improved isopropyl-containing analogues and a failed α-methyl edit | abstract/figure examined | HLM_STAB_022, HLM_STAB_028 | abstract/figure only; target-series specific and explicitly demonstrates nonmonotonic branching/methyl effects |
| S20 | [S20] Herrick RM et al. *The Effect of N-Alkyl Azole Difluorination on Molecular Properties and Metabolic Stability.* 2026; PMCID PMC12922629; no DOI found. citeturn34search3 | [S20] primary analogue study; microsomal stability plus NADPH-control behavior; α,α-difluorination decreased measured stability and four analogues showed turnover without NADPH | abstract/figure examined | none | negative/context evidence only; supports assay-confounding and metabolic-switching guardrails, not a retained positive transformation strategy |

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
      "strategy_name": "Soft-spot-directed local metabolic blocking",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "site-directed local editing",
      "required_motif": ["structurally localized oxidation-prone microsomal soft spot"],
      "edit_instruction": "Modify only the mapped labile substructure by the smallest potency-compatible deletion, substitution, shielding, or electronic edit.",
      "property_liability_or_mechanism": ["dominant local oxidative turnover"],
      "allowed_modification_scope": ["non-core_substituent", "side_chain_only"],
      "applicable_when": ["metabolite mapping or a close-series SAR localizes turnover to one structural site"],
      "preserve_constraints": ["retain pharmacophore contacts and attachment vectors"],
      "expected_directional_changes": ["block_soft_spot", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_switching"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "aryl C-H", "to": "aryl C-F"}]
    },
    {
      "strategy_id": "HLM_STAB_002",
      "strategy_name": "Lower productive CYP binding by local lipophilicity editing",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "local polarity editing",
      "required_motif": ["lipophilic nonessential region compatible with polarity or heteroatom editing"],
      "edit_instruction": "Replace nonessential carbon-rich surface with a less lipophilic isostere while maintaining target-binding geometry.",
      "property_liability_or_mechanism": ["high lipophilicity can favor microsomal CYP partitioning and productive binding"],
      "allowed_modification_scope": ["solvent_exposed_region", "non-core_substituent"],
      "applicable_when": ["clearance tracks lipophilicity within a matched series"],
      "preserve_constraints": ["preserve target-contact geometry and required permeability"],
      "expected_directional_changes": ["reduce_CYP_binding_lipophilicity", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["permeability_loss", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "phenyl", "to": "pyrimidinyl"}]
    },
    {
      "strategy_id": "HLM_STAB_003",
      "strategy_name": "Suppress heteroatom-adjacent oxidative metabolism",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "heteroatom-adjacent site editing",
      "required_motif": ["amine or ether with oxidizable alpha carbon"],
      "edit_instruction": "Remove, replace, sterically shield, or electronically deactivate the carbon alpha to the heteroatom that enables dealkylation or deamination.",
      "property_liability_or_mechanism": ["heteroatom-adjacent oxidation followed by dealkylation or deamination"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the alpha carbon is structurally compatible with CYP hydrogen abstraction and is nonessential to binding"],
      "preserve_constraints": ["preserve required basicity and pharmacophore spacing where needed"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_switching"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R2N-CH2-R", "to": "R2N-CHF-R"}]
    },
    {
      "strategy_id": "HLM_STAB_004",
      "strategy_name": "Replace hydrolysis-prone acyl linkages with stable isosteres",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "acyl bioisosteric replacement",
      "required_motif": ["ester or similarly labile acyl linkage"],
      "edit_instruction": "Replace the labile acyl linkage with a named, vector-matched amide or heteroaromatic isostere selected for the required electronics.",
      "property_liability_or_mechanism": ["microsomal hydrolase-mediated cleavage"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["hydrolysis materially contributes to parent loss under the microsomal assay conditions"],
      "preserve_constraints": ["preserve both attachment identities and relative vectors"],
      "expected_directional_changes": ["increase_HLM_half_life", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["permeability_loss", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-C(O)-O-R'", "to": "R-C(O)-NH-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_005",
      "strategy_name": "Conformationally restrict a flexible metabolic recognition element",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "conformational restriction",
      "required_motif": ["flexible side chain or linker with nonessential rotatable bonds"],
      "edit_instruction": "Reduce conformational freedom by a topology-preserving ring, fusion, unsaturation, or bridge edit at the liability-bearing region.",
      "property_liability_or_mechanism": ["productive metabolic binding enabled by flexible conformers"],
      "allowed_modification_scope": ["side_chain_only", "linker"],
      "applicable_when": ["the target pharmacophore tolerates reduced conformational freedom"],
      "preserve_constraints": ["preserve attachment identities and relative exit vectors"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "A-CH2-CH2-B", "to": "A-cyclopropyl-B"}]
    },
    {
      "strategy_id": "HLM_STAB_006",
      "strategy_name": "Replace an oxidation-prone thioether",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "sulfur functional-group replacement",
      "required_motif": ["thioether R-S-R'"],
      "edit_instruction": "Replace the thioether with a less oxidation-prone, vector-compatible sulfur or non-sulfur linkage.",
      "property_liability_or_mechanism": ["S-oxidation to sulfoxide or sulfone"],
      "allowed_modification_scope": ["linker", "non-core_substituent"],
      "applicable_when": ["sulfur oxidation is plausible or observed and sulfur is not essential for target recognition"],
      "preserve_constraints": ["preserve attachment identities and local geometry"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "polarity_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-S-R'", "to": "R-O-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_007",
      "strategy_name": "Use site-specific deuteration at a rate-limiting C-H cleavage",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "isotope substitution",
      "required_motif": ["C-H bond at a mapped oxidation or dealkylation soft spot"],
      "edit_instruction": "Replace the rate-limiting soft-spot hydrogen set with deuterium without changing connectivity.",
      "property_liability_or_mechanism": ["primary kinetic isotope effect on hydrogen-abstraction-limited oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["C-H cleavage is substantially rate-limiting for the dominant microsomal pathway"],
      "preserve_constraints": ["preserve connectivity, stereochemistry, and pharmacophore geometry"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["metabolic_switching", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "R2N-CH3", "to": "R2N-CD3"}]
    },
    {
      "strategy_id": "HLM_STAB_008",
      "strategy_name": "Aryl C-H to aryl C-F substitution",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "H-to-F substitution",
      "required_motif": ["aryl C-H at an oxidation-prone carbon"],
      "edit_instruction": "Replace the mapped aryl hydrogen with fluorine.",
      "property_liability_or_mechanism": ["aromatic oxidation at an exposed aryl C-H"],
      "allowed_modification_scope": ["non-core_substituent", "scaffold_core"],
      "applicable_when": ["the selected aryl carbon is the mapped or most plausible oxidative soft spot"],
      "preserve_constraints": ["preserve ring attachment pattern and required target contacts"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_switching"],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [{"from": "Ar-H", "to": "Ar-F"}]
    },
    {
      "strategy_id": "HLM_STAB_009",
      "strategy_name": "Terminal phenyl para-H to para-Cl substitution",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "H-to-Cl substitution",
      "required_motif": ["terminal phenyl para-C-H"],
      "edit_instruction": "Replace the terminal phenyl para hydrogen with chlorine.",
      "property_liability_or_mechanism": ["aromatic oxidation at an accessible terminal phenyl position"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the para position is nonessential for target binding and is oxidation-prone"],
      "preserve_constraints": ["preserve phenyl attachment and substitution topology"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["lipophilicity_increase", "potency_loss"],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [{"from": "p-H-C6H4-R", "to": "p-Cl-C6H4-R"}]
    },
    {
      "strategy_id": "HLM_STAB_010",
      "strategy_name": "Phenyl ortho-CH to 2-pyridyl N replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring-atom replacement",
      "required_motif": ["phenyl ortho-CH corresponding to the intended ring-N position"],
      "edit_instruction": "Replace the selected ortho phenyl CH with pyridyl nitrogen while retaining external attachments.",
      "property_liability_or_mechanism": ["aromatic oxidation and excessive aromatic lipophilicity"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the ortho carbon can tolerate loss of C-H and altered ring electronics"],
      "preserve_constraints": ["preserve attachment identities and relative exit vectors"],
      "expected_directional_changes": ["block_soft_spot", "reduce_CYP_binding_lipophilicity"],
      "tradeoff_watchlist": ["potency_loss", "pKa_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "phenyl", "to": "2-pyridyl"}]
    },
    {
      "strategy_id": "HLM_STAB_011",
      "strategy_name": "Phenyl meta-CH to 3-pyridyl N replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring-atom replacement",
      "required_motif": ["phenyl meta-CH corresponding to the intended ring-N position"],
      "edit_instruction": "Replace the selected meta phenyl CH with pyridyl nitrogen while retaining external attachments.",
      "property_liability_or_mechanism": ["aromatic oxidation and excessive aromatic lipophilicity"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the meta carbon can tolerate altered ring electronics"],
      "preserve_constraints": ["preserve attachment identities and relative exit vectors"],
      "expected_directional_changes": ["block_soft_spot", "reduce_CYP_binding_lipophilicity"],
      "tradeoff_watchlist": ["potency_loss", "pKa_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "phenyl", "to": "3-pyridyl"}]
    },
    {
      "strategy_id": "HLM_STAB_012",
      "strategy_name": "Phenyl para-CH to 4-pyridyl N replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring-atom replacement",
      "required_motif": ["phenyl para-CH corresponding to the intended ring-N position"],
      "edit_instruction": "Replace the selected para phenyl CH with pyridyl nitrogen while retaining external attachments.",
      "property_liability_or_mechanism": ["aromatic oxidation and excessive aromatic lipophilicity"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the para carbon can tolerate altered ring electronics"],
      "preserve_constraints": ["preserve attachment identities and relative exit vectors"],
      "expected_directional_changes": ["block_soft_spot", "reduce_CYP_binding_lipophilicity"],
      "tradeoff_watchlist": ["potency_loss", "pKa_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "phenyl", "to": "4-pyridyl"}]
    },
    {
      "strategy_id": "HLM_STAB_013",
      "strategy_name": "Electron-rich phenyl to pyrimidinyl replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "heteroaryl replacement",
      "required_motif": ["electron-rich phenyl with replaceable ring carbons"],
      "edit_instruction": "Replace the phenyl ring with a pyrimidinyl ring while matching the required attachment vectors.",
      "property_liability_or_mechanism": ["aromatic oxidation and lipophilic CYP recognition"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["target binding tolerates a more electron-poor diazine ring"],
      "preserve_constraints": ["preserve attachment identities and relative exit vectors"],
      "expected_directional_changes": ["block_soft_spot", "reduce_CYP_binding_lipophilicity"],
      "tradeoff_watchlist": ["potency_loss", "permeability_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "disubstituted phenyl", "to": "vector-matched pyrimidinyl"}]
    },
    {
      "strategy_id": "HLM_STAB_014",
      "strategy_name": "Benzylic CH2 to CF2 replacement",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "geminal fluorination",
      "required_motif": ["benzylic -CH2- with two retained attachments"],
      "edit_instruction": "Replace the benzylic CH2 with CF2 without moving either attachment.",
      "property_liability_or_mechanism": ["benzylic C-H oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the benzylic hydrogens are plausible oxidation soft spots and increased fluorination is tolerated"],
      "preserve_constraints": ["preserve both attachment identities and local vector geometry"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "lipophilicity_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "Ar-CH2-R", "to": "Ar-CF2-R"}]
    },
    {
      "strategy_id": "HLM_STAB_015",
      "strategy_name": "Benzylic CH2 to CMe2 replacement",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "geminal substitution",
      "required_motif": ["benzylic -CH2- with two retained attachments"],
      "edit_instruction": "Replace the benzylic CH2 with C(CH3)2 while retaining both original attachments.",
      "property_liability_or_mechanism": ["benzylic C-H oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["steric expansion is tolerated around the benzylic center"],
      "preserve_constraints": ["preserve both attachment identities and principal exit vectors"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "lipophilicity_increase"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "Ar-CH2-R", "to": "Ar-C(CH3)2-R"}]
    },
    {
      "strategy_id": "HLM_STAB_016",
      "strategy_name": "Benzylic CH2 to carbonyl replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "oxidation-state editing",
      "required_motif": ["benzylic -CH2- linker"],
      "edit_instruction": "Replace the benzylic CH2 with C(=O) while retaining its two attachments.",
      "property_liability_or_mechanism": ["benzylic C-H oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the binding site tolerates a planar polar carbonyl at the linker position"],
      "preserve_constraints": ["preserve attachment identities"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "carbonyl_reduction_risk"],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [{"from": "Ar-CH2-R", "to": "Ar-C(=O)-R"}]
    },
    {
      "strategy_id": "HLM_STAB_017",
      "strategy_name": "Benzylic CH2 to oxygen replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "atom replacement",
      "required_motif": ["benzylic -CH2- linker"],
      "edit_instruction": "Replace the benzylic methylene carbon with oxygen while retaining both attachments.",
      "property_liability_or_mechanism": ["benzylic C-H oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["ether formation preserves required spacing and does not create a dominant O-dealkylation liability"],
      "preserve_constraints": ["preserve attachment identities"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["O_dealkylation_risk", "potency_loss"],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [{"from": "Ar-CH2-R", "to": "Ar-O-R"}]
    },
    {
      "strategy_id": "HLM_STAB_018",
      "strategy_name": "Benzylic methylene linker to cyclopropyl linker",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring replacement",
      "required_motif": ["1,1-disubstituted benzylic methylene linker"],
      "edit_instruction": "Replace the liability-bearing methylene center with a 1,1-disubstituted cyclopropyl linker.",
      "property_liability_or_mechanism": ["benzylic C-H oxidation and conformational accessibility"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["additional ring carbons and altered vectors are tolerated"],
      "preserve_constraints": ["preserve the identities of the two principal attachments"],
      "expected_directional_changes": ["block_soft_spot", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "Ar-CH2-R", "to": "Ar-C1(R)CC1"}]
    },
    {
      "strategy_id": "HLM_STAB_019",
      "strategy_name": "Delete a benzylic methylene center",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "benzylic-center deletion",
      "required_motif": ["dispensable Ar-CH2-R linkage"],
      "edit_instruction": "Delete the benzylic CH2 and connect its two neighboring fragments directly.",
      "property_liability_or_mechanism": ["benzylic C-H oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["one-carbon shortening preserves the pharmacophore and does not create steric clash"],
      "preserve_constraints": ["preserve the identities of both neighboring fragments"],
      "expected_directional_changes": ["block_soft_spot", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "conformational_shift"],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [{"from": "Ar-CH2-R", "to": "Ar-R"}]
    },
    {
      "strategy_id": "HLM_STAB_020",
      "strategy_name": "Allylic C-H to C-F substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "H-to-F substitution",
      "required_motif": ["allylic C-H at a mapped soft spot"],
      "edit_instruction": "Replace the liability-bearing allylic hydrogen with fluorine.",
      "property_liability_or_mechanism": ["allylic oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the allylic carbon is a plausible dominant oxidation site"],
      "preserve_constraints": ["preserve alkene geometry and attachment topology"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_switching"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "R-CH=CH-CH2-R'", "to": "R-CH=CH-CHF-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_021",
      "strategy_name": "Allylic C-H to C-D substitution",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "isotope substitution",
      "required_motif": ["allylic C-H at a mapped oxidation soft spot"],
      "edit_instruction": "Replace the rate-limiting allylic hydrogen with deuterium.",
      "property_liability_or_mechanism": ["hydrogen-abstraction-limited allylic oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["C-H cleavage is substantially rate-limiting for the dominant pathway"],
      "preserve_constraints": ["preserve connectivity and stereochemistry"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["metabolic_switching", "synthetic_complexity_increase"],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [{"from": "R-CH=CH-CH2-R'", "to": "R-CH=CH-CHD-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_022",
      "strategy_name": "Allylic n-propyl to allylic isopropyl branching",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "skeletal branching",
      "required_motif": ["linear allylic n-propyl tail"],
      "edit_instruction": "Rearrange the three-carbon tail from n-propyl to isopropyl at the same attachment.",
      "property_liability_or_mechanism": ["allylic or nearby aliphatic oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["branching sterically shields the mapped site without increasing productive CYP binding"],
      "preserve_constraints": ["preserve total carbon count and attachment identity"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_switching"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "X-CH2-CH2-CH3", "to": "X-CH(CH3)2"}]
    },
    {
      "strategy_id": "HLM_STAB_023",
      "strategy_name": "Allylic CH2 to CHMe substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "mono-methyl substitution",
      "required_motif": ["allylic -CH2- at a mapped soft spot"],
      "edit_instruction": "Install one methyl group on the liability-bearing allylic methylene.",
      "property_liability_or_mechanism": ["allylic oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["local steric shielding is tolerated and the new methyl does not become a preferred soft spot"],
      "preserve_constraints": ["preserve original attachment topology"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["lipophilicity_increase", "metabolic_switching"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "R-CH=CH-CH2-R'", "to": "R-CH=CH-CH(CH3)-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_024",
      "strategy_name": "Cyclize a pentenyl allylic side chain",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring closure",
      "required_motif": ["pent-4-en-1-yl side chain compatible with ring closure"],
      "edit_instruction": "Convert the acyclic allylic chain to a cyclopentenyl side chain at the same molecular attachment.",
      "property_liability_or_mechanism": ["allylic oxidation and flexibility-enabled metabolic binding"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["ring closure retains the pharmacophore orientation"],
      "preserve_constraints": ["preserve the attachment identity and intended alkene relationship"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "block_soft_spot"],
      "tradeoff_watchlist": ["potency_loss", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "pent-4-en-1-yl", "to": "cyclopent-2-en-1-yl"}]
    },
    {
      "strategy_id": "HLM_STAB_025",
      "strategy_name": "Delete an allylic methylene spacer",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbon deletion",
      "required_motif": ["dispensable allylic -CH2- spacer"],
      "edit_instruction": "Delete the liability-bearing allylic methylene and join its neighboring fragments.",
      "property_liability_or_mechanism": ["allylic C-H oxidation"],
      "allowed_modification_scope": ["side_chain_only", "linker"],
      "applicable_when": ["one-carbon shortening preserves target-binding geometry"],
      "preserve_constraints": ["preserve neighboring fragment identities"],
      "expected_directional_changes": ["block_soft_spot", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "geometry_shift"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "A-CH2-B", "to": "A-B"}]
    },
    {
      "strategy_id": "HLM_STAB_026",
      "strategy_name": "Aliphatic C-H to C-F substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "H-to-F substitution",
      "required_motif": ["aliphatic C-H at a mapped oxidation soft spot"],
      "edit_instruction": "Replace one liability-bearing aliphatic hydrogen with fluorine.",
      "property_liability_or_mechanism": ["aliphatic C-H oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the selected carbon is the dominant or strongly plausible oxidative soft spot"],
      "preserve_constraints": ["preserve stereochemistry when required"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_switching"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "R-CH2-R'", "to": "R-CHF-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_027",
      "strategy_name": "Aliphatic C-H to C-D substitution",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "isotope substitution",
      "required_motif": ["aliphatic C-H at a mapped oxidation soft spot"],
      "edit_instruction": "Replace the relevant aliphatic hydrogen with deuterium.",
      "property_liability_or_mechanism": ["hydrogen-abstraction-limited aliphatic oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["C-H cleavage is substantially rate-limiting"],
      "preserve_constraints": ["preserve connectivity and stereochemistry"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["metabolic_switching", "synthetic_complexity_increase"],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [{"from": "R-CH2-R'", "to": "R-CHD-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_028",
      "strategy_name": "n-Propyl to isopropyl branching",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "skeletal branching",
      "required_motif": ["n-propyl side chain"],
      "edit_instruction": "Convert n-propyl to isopropyl without changing carbon count.",
      "property_liability_or_mechanism": ["aliphatic C-H oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["branching shields the relevant site and does not simply create a new preferred oxidation site"],
      "preserve_constraints": ["preserve attachment identity and carbon count"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_switching"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "X-CH2CH2CH3", "to": "X-CH(CH3)2"}]
    },
    {
      "strategy_id": "HLM_STAB_029",
      "strategy_name": "Aliphatic CH2 to CHMe substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "mono-methyl substitution",
      "required_motif": ["aliphatic -CH2- at a mapped soft spot"],
      "edit_instruction": "Install one methyl substituent on the liability-bearing aliphatic methylene.",
      "property_liability_or_mechanism": ["aliphatic C-H oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["local steric shielding is tolerated"],
      "preserve_constraints": ["preserve original attachments"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["lipophilicity_increase", "metabolic_switching"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "R-CH2-R'", "to": "R-CH(CH3)-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_030",
      "strategy_name": "n-Butyl to cyclobutyl cyclization",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring closure",
      "required_motif": ["n-butyl side chain"],
      "edit_instruction": "Replace the n-butyl side chain with cyclobutyl at the same attachment.",
      "property_liability_or_mechanism": ["aliphatic oxidation and flexibility-enabled metabolic recognition"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the target tolerates the compact ring geometry"],
      "preserve_constraints": ["preserve molecular attachment identity"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "block_soft_spot"],
      "tradeoff_watchlist": ["potency_loss", "ring_strain"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "n-butyl", "to": "cyclobutyl"}]
    },
    {
      "strategy_id": "HLM_STAB_031",
      "strategy_name": "Delete an aliphatic methylene spacer",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbon deletion",
      "required_motif": ["dispensable aliphatic -CH2- spacer"],
      "edit_instruction": "Delete the liability-bearing aliphatic methylene and directly connect its neighboring fragments.",
      "property_liability_or_mechanism": ["aliphatic C-H oxidation"],
      "allowed_modification_scope": ["side_chain_only", "linker"],
      "applicable_when": ["one-carbon shortening preserves target geometry"],
      "preserve_constraints": ["preserve neighboring fragment identities"],
      "expected_directional_changes": ["block_soft_spot", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "geometry_shift"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "A-CH2-B", "to": "A-B"}]
    },
    {
      "strategy_id": "HLM_STAB_032",
      "strategy_name": "Aryl alkyl ether to carbon-linked analogue",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ether-oxygen deletion",
      "required_motif": ["Ar-O-CH2-R ether"],
      "edit_instruction": "Delete the ether oxygen to give the corresponding Ar-CH2-R carbon-linked analogue.",
      "property_liability_or_mechanism": ["O-dealkylation and ether-adjacent oxidation"],
      "allowed_modification_scope": ["side_chain_only", "linker"],
      "applicable_when": ["the ether oxygen is not required as a target-binding acceptor"],
      "preserve_constraints": ["preserve aryl and side-chain attachment identities"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "solubility_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "Ar-O-CH2-R", "to": "Ar-CH2-R"}]
    },
    {
      "strategy_id": "HLM_STAB_033",
      "strategy_name": "Aryl methyl ether to difluoromethyl ether",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "methyl-to-difluoromethyl ether replacement",
      "required_motif": ["Ar-O-CH3"],
      "edit_instruction": "Replace the O-methyl group with O-CHF2.",
      "property_liability_or_mechanism": ["O-dealkylation requiring alpha C-H oxidation"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the aryl ether is a plausible dealkylation soft spot"],
      "preserve_constraints": ["preserve the aryl-oxygen bond and attachment position"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "lipophilicity_shift"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "Ar-O-CH3", "to": "Ar-O-CHF2"}]
    },
    {
      "strategy_id": "HLM_STAB_034",
      "strategy_name": "Aryl methyl ether to trifluoromethyl ether",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "methyl-to-trifluoromethyl ether replacement",
      "required_motif": ["Ar-O-CH3"],
      "edit_instruction": "Replace the O-methyl group with O-CF3.",
      "property_liability_or_mechanism": ["O-dealkylation requiring alpha C-H oxidation"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the ether is a dealkylation liability and the larger electron-withdrawing group is tolerated"],
      "preserve_constraints": ["preserve aryl-oxygen attachment"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "lipophilicity_shift"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "Ar-O-CH3", "to": "Ar-O-CF3"}]
    },
    {
      "strategy_id": "HLM_STAB_035",
      "strategy_name": "Acyclic N-alkyl amine to pyrrolidine cyclization",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "cyclization",
      "required_motif": ["acyclic N-alkyl amine whose substituent topology can be closed into pyrrolidine"],
      "edit_instruction": "Cyclize the acyclic amine into an N-substituted pyrrolidine while retaining the required N attachment.",
      "property_liability_or_mechanism": ["N-dealkylation and amine-adjacent oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the target tolerates restricted amine geometry"],
      "preserve_constraints": ["preserve required amine attachment and pharmacophore vectors"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "block_soft_spot"],
      "tradeoff_watchlist": ["potency_loss", "pKa_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "acyclic N-alkyl amine", "to": "N-substituted pyrrolidine"}]
    },
    {
      "strategy_id": "HLM_STAB_036",
      "strategy_name": "N-Methyl amine to N-cyclopropyl amine",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "N-cyclopropyl substitution",
      "required_motif": ["N-methyl amine"],
      "edit_instruction": "Replace the N-methyl substituent with N-cyclopropyl.",
      "property_liability_or_mechanism": ["N-dealkylation at a small N-alkyl substituent"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the amine can accommodate a bulkier N substituent"],
      "preserve_constraints": ["preserve the amine nitrogen and other N substituents"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "pKa_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R2N-CH3", "to": "R2N-cyclopropyl"}]
    },
    {
      "strategy_id": "HLM_STAB_037",
      "strategy_name": "Oxidation-prone N-alkyl amine to amide",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional-group replacement",
      "required_motif": ["amine linker containing R-CH2-NH-R'"],
      "edit_instruction": "Replace R-CH2-NH-R' with R-C(=O)-NH-R' when the basic amine is dispensable.",
      "property_liability_or_mechanism": ["N-dealkylation, oxidative deamination, or amine-adjacent oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["loss of basicity is pharmacologically acceptable"],
      "preserve_constraints": ["preserve the two principal fragment attachments"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "permeability_loss"],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [{"from": "R-CH2-NH-R'", "to": "R-C(=O)-NH-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_038",
      "strategy_name": "Oxidation-prone N-alkyl amine to carbamate",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional-group replacement",
      "required_motif": ["dispensable basic N-alkyl amine"],
      "edit_instruction": "Replace the amine region with a vector-matched carbamate.",
      "property_liability_or_mechanism": ["N-dealkylation and amine-adjacent oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["reduced basicity and an additional carbonyl/oxygen are tolerated"],
      "preserve_constraints": ["preserve principal fragment attachments"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["permeability_loss", "hydrolysis_risk"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-CH2-NH-R'", "to": "R-O-C(=O)-NH-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_039",
      "strategy_name": "Oxidation-prone N-alkyl amine to sulfonamide",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional-group replacement",
      "required_motif": ["dispensable basic N-alkyl amine"],
      "edit_instruction": "Replace the amine region with a vector-matched sulfonamide.",
      "property_liability_or_mechanism": ["N-dealkylation and amine-adjacent oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["loss of amine basicity and increased polarity are acceptable"],
      "preserve_constraints": ["preserve principal fragment attachments"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["permeability_loss", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-CH2-NH-R'", "to": "R-S(=O)2-NH-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_040",
      "strategy_name": "Tertiary N-alkyl amine to secondary amine dealkylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "N-alkyl deletion",
      "required_motif": ["tertiary amine bearing a nonessential labile N-alkyl group"],
      "edit_instruction": "Delete one nonessential N-alkyl substituent to give the corresponding secondary amine.",
      "property_liability_or_mechanism": ["N-dealkylation, N-oxidation, and iminium-forming metabolism"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the deleted N substituent is not required for potency or permeability"],
      "preserve_constraints": ["preserve the remaining N substituents"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "pKa_shift"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "R2N-CH3", "to": "R2NH"}]
    },
    {
      "strategy_id": "HLM_STAB_041",
      "strategy_name": "Delete an oxidation-prone pendant amine",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amine deletion",
      "required_motif": ["pendant amine substituent not essential to the pharmacophore"],
      "edit_instruction": "Delete the pendant amine and restore hydrogen at its molecular attachment point.",
      "property_liability_or_mechanism": ["amine oxidation, N-dealkylation, or oxidative deamination"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the pendant basic group is pharmacologically dispensable"],
      "preserve_constraints": ["preserve the parent scaffold and attachment position"],
      "expected_directional_changes": ["block_soft_spot", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "solubility_loss"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "Ar-NR2", "to": "Ar-H"}]
    },
    {
      "strategy_id": "HLM_STAB_042",
      "strategy_name": "Piperidine ring carbon to morpholine oxygen replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring-atom replacement",
      "required_motif": ["piperidine with a replaceable non-pharmacophore CH2"],
      "edit_instruction": "Replace the selected piperidine CH2 with oxygen to give the corresponding morpholine topology.",
      "property_liability_or_mechanism": ["amine-adjacent oxidation and productive CYP binding influenced by basicity/lipophilicity"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the selected carbon is not required for target contacts and reduced basicity is tolerated"],
      "preserve_constraints": ["preserve ring N attachment and mapped external exit vector"],
      "expected_directional_changes": ["reduce_CYP_binding_lipophilicity", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "permeability_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "N-substituted piperidine", "to": "N-substituted morpholine"}]
    },
    {
      "strategy_id": "HLM_STAB_043",
      "strategy_name": "Amine alpha-CH2 to alpha-CHF substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alpha-fluorination",
      "required_motif": ["amine alpha-CH2"],
      "edit_instruction": "Replace one alpha hydrogen adjacent to the amine with fluorine.",
      "property_liability_or_mechanism": ["amine-adjacent oxidation and oxidative dealkylation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the alpha carbon is the mapped or plausible oxidation site"],
      "preserve_constraints": ["preserve amine connectivity and required stereochemistry"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["pKa_shift", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "R2N-CH2-R", "to": "R2N-CHF-R"}]
    },
    {
      "strategy_id": "HLM_STAB_044",
      "strategy_name": "Amine alpha-CH2 to alpha-CHMe substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alpha-methyl substitution",
      "required_motif": ["amine alpha-CH2"],
      "edit_instruction": "Install one methyl group on the carbon alpha to the amine.",
      "property_liability_or_mechanism": ["amine-adjacent oxidation and oxidative dealkylation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["steric shielding is tolerated and the methyl does not create a preferred soft spot"],
      "preserve_constraints": ["preserve amine connectivity"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["metabolic_switching", "lipophilicity_increase"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "R2N-CH2-R", "to": "R2N-CH(CH3)-R"}]
    },
    {
      "strategy_id": "HLM_STAB_045",
      "strategy_name": "Primary alkyl amine to primary amide replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "oxidative-deamination-resistant replacement",
      "required_motif": ["primary alkyl amine R-CH2-NH2"],
      "edit_instruction": "Replace R-CH2-NH2 with R-C(=O)-NH2.",
      "property_liability_or_mechanism": ["oxidative deamination of a primary alkyl amine"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the cationic/basic amine is not essential to target engagement"],
      "preserve_constraints": ["preserve the R-fragment attachment"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "permeability_loss"],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [{"from": "R-CH2-NH2", "to": "R-C(=O)-NH2"}]
    },
    {
      "strategy_id": "HLM_STAB_046",
      "strategy_name": "Ester to amide replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ester-to-amide replacement",
      "required_motif": ["ester R-C(=O)-O-R'"],
      "edit_instruction": "Replace the ester oxygen-side linkage with the corresponding amide while preserving the acyl attachment.",
      "property_liability_or_mechanism": ["microsomal ester hydrolysis"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["ester cleavage contributes to HLM parent loss and an amide donor or substituent is tolerated"],
      "preserve_constraints": ["preserve the acyl-side attachment and principal second exit"],
      "expected_directional_changes": ["increase_HLM_half_life", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["permeability_loss", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-C(=O)-O-R'", "to": "R-C(=O)-NH-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_049",
      "strategy_name": "Ester to 1,2,4-oxadiazole replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "bioisosteric replacement",
      "required_motif": ["two-vector ester motif"],
      "edit_instruction": "Replace the ester with a vector-matched disubstituted 1,2,4-oxadiazole.",
      "property_liability_or_mechanism": ["ester hydrolysis"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the target tolerates a rigid aromatic neutral heterocycle in place of the ester"],
      "preserve_constraints": ["preserve both attachment identities and approximate relative vectors"],
      "expected_directional_changes": ["increase_HLM_half_life", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "solubility_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-C(=O)-O-R'", "to": "R-1,2,4-oxadiazolyl-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_050",
      "strategy_name": "Ester to 1,3,4-oxadiazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bioisosteric replacement",
      "required_motif": ["two-vector ester motif"],
      "edit_instruction": "Replace the ester with a vector-matched disubstituted 1,3,4-oxadiazole.",
      "property_liability_or_mechanism": ["ester hydrolysis"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the target tolerates the altered oxadiazole regiochemistry"],
      "preserve_constraints": ["preserve both attachment identities and approximate relative vectors"],
      "expected_directional_changes": ["increase_HLM_half_life", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "solubility_loss"],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [{"from": "R-C(=O)-O-R'", "to": "R-1,3,4-oxadiazolyl-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_051",
      "strategy_name": "Ester to 1,2,4-triazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bioisosteric replacement",
      "required_motif": ["two-vector ester motif"],
      "edit_instruction": "Replace the ester with a vector-matched disubstituted 1,2,4-triazole.",
      "property_liability_or_mechanism": ["ester hydrolysis"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the target tolerates triazole electronics and hydrogen-bonding properties"],
      "preserve_constraints": ["preserve both attachment identities and relative vectors"],
      "expected_directional_changes": ["increase_HLM_half_life", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "polarity_shift"],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [{"from": "R-C(=O)-O-R'", "to": "R-1,2,4-triazolyl-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_052",
      "strategy_name": "Amide to 1,2,4-triazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "heterocycle replacement",
      "required_motif": ["two-vector amide motif"],
      "edit_instruction": "Replace the amide with a vector-matched 1,2,4-triazole.",
      "property_liability_or_mechanism": ["amide-associated metabolic or hydrolytic liability"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the amide donor/acceptor pattern is replaceable by triazole interactions"],
      "preserve_constraints": ["preserve both principal attachment identities and vectors"],
      "expected_directional_changes": ["increase_HLM_half_life", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "pKa_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-C(=O)-NH-R'", "to": "R-1,2,4-triazolyl-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_053",
      "strategy_name": "Thioether to sulfone replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "oxidation-state replacement",
      "required_motif": ["thioether R-S-R'"],
      "edit_instruction": "Replace the thioether with the corresponding sulfone.",
      "property_liability_or_mechanism": ["thioether S-oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["sulfur oxidation is a liability and the much more polar tetrahedral sulfone is tolerated"],
      "preserve_constraints": ["preserve both sulfur-linked fragment identities"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["permeability_loss", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-S-R'", "to": "R-S(=O)2-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_054",
      "strategy_name": "Thioether to sulfoxide replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "oxidation-state replacement",
      "required_motif": ["thioether R-S-R'"],
      "edit_instruction": "Replace the thioether with the corresponding sulfoxide.",
      "property_liability_or_mechanism": ["initial thioether S-oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the sulfoxide is tolerated and further oxidation to sulfone is not dominant"],
      "preserve_constraints": ["preserve both sulfur-linked fragment identities"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["further_S_oxidation", "stereochemical_complexity"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-S-R'", "to": "R-S(=O)-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_055",
      "strategy_name": "Thioether to ether replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "sulfur-to-oxygen atom replacement",
      "required_motif": ["thioether R-S-R'"],
      "edit_instruction": "Replace sulfur with oxygen while preserving both attachments.",
      "property_liability_or_mechanism": ["thioether S-oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["an ether maintains the required geometry and does not become an O-dealkylation soft spot"],
      "preserve_constraints": ["preserve attachment identities"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["O_dealkylation_risk", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-S-R'", "to": "R-O-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_056",
      "strategy_name": "Thioether to methylene linker replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "sulfur-to-carbon replacement",
      "required_motif": ["thioether R-S-R'"],
      "edit_instruction": "Replace sulfur with CH2 while retaining both molecular attachments.",
      "property_liability_or_mechanism": ["thioether S-oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["sulfur is not a required target-binding feature and a more hydrophobic carbon linker is tolerated"],
      "preserve_constraints": ["preserve both attachment identities"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["aliphatic_oxidation_risk", "solubility_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-S-R'", "to": "R-CH2-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_057",
      "strategy_name": "Phenol to difluoromethyl ether masking",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "fluoroalkyl masking",
      "required_motif": ["phenol Ar-OH"],
      "edit_instruction": "Replace the phenolic hydrogen with a difluoromethyl group to form Ar-O-CHF2.",
      "property_liability_or_mechanism": ["phenolic conjugation when relevant cofactors are present and oxidation-prone phenol chemistry"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the phenolic donor is not essential for potency and masking is compatible with the assay-relevant pathway"],
      "preserve_constraints": ["preserve the aryl-oxygen attachment"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "solubility_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "Ar-OH", "to": "Ar-O-CHF2"}]
    },
    {
      "strategy_id": "HLM_STAB_058",
      "strategy_name": "Shorten a flexible alkyl side chain by one carbon",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "chain shortening",
      "required_motif": ["nonessential terminal flexible alkyl side chain"],
      "edit_instruction": "Remove one terminal carbon while keeping the same scaffold attachment.",
      "property_liability_or_mechanism": ["nonessential oxidizable carbon surface and flexibility"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the terminal carbon is dispensable for potency and contributes to metabolic exposure"],
      "preserve_constraints": ["preserve the side-chain attachment identity"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "reduce_CYP_binding_lipophilicity"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "X-CH2-CH2-CH3", "to": "X-CH2-CH3"}]
    },
    {
      "strategy_id": "HLM_STAB_059",
      "strategy_name": "Shorten a two-carbon linker to one carbon",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker shortening",
      "required_motif": ["flexible A-CH2-CH2-B linker"],
      "edit_instruction": "Delete one linker methylene to form A-CH2-B.",
      "property_liability_or_mechanism": ["oxidizable methylene surface and flexibility-enabled productive binding"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["one-carbon shortening preserves the target-bound distance"],
      "preserve_constraints": ["preserve A and B attachment identities and required relative vectors"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "block_soft_spot"],
      "tradeoff_watchlist": ["potency_loss", "geometry_shift"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "A-CH2-CH2-B", "to": "A-CH2-B"}]
    },
    {
      "strategy_id": "HLM_STAB_060",
      "strategy_name": "Delete side-chain ether oxygen",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "heteroatom deletion",
      "required_motif": ["A-O-CH2-R side chain"],
      "edit_instruction": "Delete oxygen to give A-CH2-R.",
      "property_liability_or_mechanism": ["O-dealkylation or oxygen-adjacent oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the ether oxygen is not required for binding and the less polar analogue remains soluble"],
      "preserve_constraints": ["preserve A and R identities"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["solubility_loss", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "A-O-CH2-R", "to": "A-CH2-R"}]
    },
    {
      "strategy_id": "HLM_STAB_061",
      "strategy_name": "Replace linker oxygen with methylene",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker atom replacement",
      "required_motif": ["A-CH2-O-CH2-B linker"],
      "edit_instruction": "Replace the linker oxygen with CH2 to give A-CH2-CH2-CH2-B or the vector-equivalent local carbon linker.",
      "property_liability_or_mechanism": ["O-dealkylation and oxygen-adjacent oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the ether oxygen is not an essential pharmacophore acceptor"],
      "preserve_constraints": ["preserve A and B attachment identities and approximate relative vectors"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["solubility_loss", "aliphatic_oxidation_risk"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "A-CH2-O-CH2-B", "to": "A-CH2-CH2-CH2-B"}]
    },
    {
      "strategy_id": "HLM_STAB_062",
      "strategy_name": "Side-chain single bond to double bond editing",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bond-order editing",
      "required_motif": ["flexible side-chain C-C single bond with removable hydrogens"],
      "edit_instruction": "Convert the selected C-C single bond to C=C while keeping the same endpoints.",
      "property_liability_or_mechanism": ["flexibility-enabled metabolic recognition"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["alkene geometry can be selected without disrupting target binding"],
      "preserve_constraints": ["preserve endpoint identities and choose the required E/Z geometry"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["alkene_oxidation_risk", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "A-CH2-CH2-B", "to": "A-CH=CH-B"}]
    },
    {
      "strategy_id": "HLM_STAB_063",
      "strategy_name": "Linker ethylene to alkene editing",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bond-order editing",
      "required_motif": ["A-CH2-CH2-B flexible linker"],
      "edit_instruction": "Convert A-CH2-CH2-B to A-CH=CH-B.",
      "property_liability_or_mechanism": ["linker flexibility and aliphatic oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the required endpoint geometry can be maintained by an alkene"],
      "preserve_constraints": ["preserve A and B identities and define alkene stereochemistry"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["alkene_oxidation_risk", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "A-CH2-CH2-B", "to": "A-CH=CH-B"}]
    },
    {
      "strategy_id": "HLM_STAB_064",
      "strategy_name": "n-Pentyl to cyclopentyl side-chain cyclization",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "cyclization",
      "required_motif": ["n-pentyl side chain"],
      "edit_instruction": "Replace n-pentyl with cyclopentyl at the same attachment.",
      "property_liability_or_mechanism": ["flexibility-enabled metabolic binding and distributed aliphatic oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["a compact five-membered ring preserves the required hydrophobic volume"],
      "preserve_constraints": ["preserve attachment identity"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "block_soft_spot"],
      "tradeoff_watchlist": ["potency_loss", "lipophilicity_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "n-pentyl", "to": "cyclopentyl"}]
    },
    {
      "strategy_id": "HLM_STAB_065",
      "strategy_name": "Flexible four-carbon linker to 1,4-disubstituted cyclobutane",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "cyclization",
      "required_motif": ["A-(CH2)4-B flexible linker"],
      "edit_instruction": "Cyclize the linker into a 1,4-disubstituted cyclobutane retaining A and B exits.",
      "property_liability_or_mechanism": ["flexibility-enabled productive metabolic binding"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the target-bound A/B vector relationship is compatible with the cyclic linker"],
      "preserve_constraints": ["preserve A and B attachment identities and intended relative vectors"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "A-(CH2)4-B", "to": "A-(1,4-cyclobutyl)-B"}]
    },
    {
      "strategy_id": "HLM_STAB_066",
      "strategy_name": "Phenyl-cyclohexyl unit to tetralin ring fusion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring fusion",
      "required_motif": ["phenyl-cyclohexyl unit joined by a rotatable bond"],
      "edit_instruction": "Fuse the phenyl and cyclohexyl elements into a tetralin topology with matched external exits.",
      "property_liability_or_mechanism": ["flexibility-enabled productive metabolic binding"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["fusion preserves the pharmacophore's external vectors"],
      "preserve_constraints": ["preserve external attachment identities and relative vectors"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "synthetic_complexity_increase"],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [{"from": "phenyl-cyclohexyl", "to": "tetralin"}]
    },
    {
      "strategy_id": "HLM_STAB_067",
      "strategy_name": "Side-chain methylene pair to cyclopropyl restriction",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "conformational restriction",
      "required_motif": ["flexible side-chain methylene pair compatible with cyclopropyl replacement"],
      "edit_instruction": "Replace the selected flexible carbon segment with a cyclopropyl unit at the same scaffold attachment.",
      "property_liability_or_mechanism": ["flexibility and accessible aliphatic C-H oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["cyclopropyl geometry preserves the side-chain pharmacophore"],
      "preserve_constraints": ["preserve scaffold attachment identity"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "block_soft_spot"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_switching"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "flexible alkyl segment", "to": "cyclopropyl segment"}]
    },
    {
      "strategy_id": "HLM_STAB_068",
      "strategy_name": "Ethylene linker to cyclopropyl linker",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "conformational restriction",
      "required_motif": ["flexible A-CH2-CH2-B linker"],
      "edit_instruction": "Replace the ethylene linker with an A/B-disubstituted cyclopropyl linker.",
      "property_liability_or_mechanism": ["flexibility-enabled metabolic binding and linker oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["the appropriate cyclopropane substitution pattern reproduces the required A/B vectors"],
      "preserve_constraints": ["preserve A and B identities and relative vectors"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "A-CH2-CH2-B", "to": "A-cyclopropyl-B"}]
    },
    {
      "strategy_id": "HLM_STAB_069",
      "strategy_name": "Biphenyl to naphthalene ring fusion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring fusion",
      "required_motif": ["biphenyl unit with compatible external substitutions"],
      "edit_instruction": "Replace biphenyl with a naphthalene analogue that retains the relevant external attachment vectors.",
      "property_liability_or_mechanism": ["rotatable biaryl conformations enabling productive metabolic binding"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["fusion can maintain target-contact geometry"],
      "preserve_constraints": ["preserve external attachment identities and relative vectors"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "solubility_loss"],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [{"from": "biphenyl", "to": "vector-matched naphthalene"}]
    },
    {
      "strategy_id": "HLM_STAB_070",
      "strategy_name": "Piperidine to pyrrolidine ring contraction",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring contraction",
      "required_motif": ["piperidine with a defined N attachment and mapped carbon exit"],
      "edit_instruction": "Contract the six-membered N-heterocycle to pyrrolidine while preserving the N attachment and intended carbon exit.",
      "property_liability_or_mechanism": ["ring C-H oxidation and conformationally enabled metabolic binding"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the target tolerates the shorter N-to-exit distance"],
      "preserve_constraints": ["preserve N attachment identity and the mapped external carbon exit"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "pKa_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "substituted piperidine", "to": "vector-matched pyrrolidine"}]
    },
    {
      "strategy_id": "HLM_STAB_071",
      "strategy_name": "Aliphatic linker CH2 to oxygen replacement",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "carbon-to-heteroatom replacement",
      "required_motif": ["nonessential aliphatic linker CH2 with two attachments"],
      "edit_instruction": "Replace the selected linker CH2 with oxygen without moving either neighboring attachment.",
      "property_liability_or_mechanism": ["excess carbon-rich lipophilicity and aliphatic oxidation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["additional polarity is tolerated and an ether does not become the dominant O-dealkylation site"],
      "preserve_constraints": ["preserve both attachment identities"],
      "expected_directional_changes": ["reduce_CYP_binding_lipophilicity", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["O_dealkylation_risk", "potency_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "R-CH2-R'", "to": "R-O-R'"}]
    },
    {
      "strategy_id": "HLM_STAB_072",
      "strategy_name": "Phenyl to pyrimidinyl replacement for lipophilicity reduction",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "aryl-to-heteroaryl replacement",
      "required_motif": ["phenyl ring whose carbon-rich surface is not essential"],
      "edit_instruction": "Replace phenyl with a vector-matched pyrimidinyl ring.",
      "property_liability_or_mechanism": ["lipophilic aromatic surface associated with productive CYP binding"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["local clearance tracks lipophilicity and the target tolerates diazine electronics"],
      "preserve_constraints": ["preserve external attachment identities and relative vectors"],
      "expected_directional_changes": ["reduce_CYP_binding_lipophilicity", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "permeability_loss"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "disubstituted phenyl", "to": "vector-matched pyrimidinyl"}]
    },
    {
      "strategy_id": "HLM_STAB_073",
      "strategy_name": "Trim a terminal alkyl substituent by one carbon",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "alkyl trimming",
      "required_motif": ["nonessential terminal alkyl substituent"],
      "edit_instruction": "Shorten the terminal alkyl group by one carbon.",
      "property_liability_or_mechanism": ["excess lipophilicity and oxidizable aliphatic surface"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the terminal carbon does not contribute materially to potency"],
      "preserve_constraints": ["preserve the substituent's scaffold attachment"],
      "expected_directional_changes": ["reduce_CYP_binding_lipophilicity", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss"],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [{"from": "R-CH2CH3", "to": "R-CH3"}]
    },
    {
      "strategy_id": "HLM_STAB_074",
      "strategy_name": "Install a terminal alcohol on a solvent-exposed alkyl group",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "polar-group installation",
      "required_motif": ["solvent-exposed terminal alkyl C-H"],
      "edit_instruction": "Convert a terminal alkyl carbon to the corresponding primary alcohol.",
      "property_liability_or_mechanism": ["excess lipophilicity and productive microsomal partitioning"],
      "allowed_modification_scope": ["solvent_exposed_region"],
      "applicable_when": ["added polarity is tolerated by permeability and target binding"],
      "preserve_constraints": ["preserve the carbon skeleton and scaffold attachment"],
      "expected_directional_changes": ["reduce_CYP_binding_lipophilicity", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["permeability_loss", "phase_II_metabolism_risk"],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [{"from": "R-CH3", "to": "R-CH2OH"}]
    },
    {
      "strategy_id": "HLM_STAB_075",
      "strategy_name": "Pyrazole N-H to N-ethyl masking",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "N-alkyl masking",
      "required_motif": ["pyrazole N-H"],
      "edit_instruction": "Replace pyrazole N-H with N-ethyl at the same ring nitrogen.",
      "property_liability_or_mechanism": ["transform-specific microsomal turnover altered by pyrazole N-substitution"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the pyrazole NH is not required as a hydrogen-bond donor and the N-ethyl vector is tolerated"],
      "preserve_constraints": ["preserve pyrazole regiochemistry and all ring attachments"],
      "expected_directional_changes": ["increase_HLM_half_life", "decrease_intrinsic_clearance"],
      "tradeoff_watchlist": ["potency_loss", "N_dealkylation_risk"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "pyrazole N-H", "to": "pyrazole N-CH2CH3"}]
    },
    {
      "strategy_id": "HLM_STAB_076",
      "strategy_name": "Trim a methoxyethyl sulfone side chain to methyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "side-chain trimming",
      "required_motif": ["aryl-SO2-CH2CH2OCH3"],
      "edit_instruction": "Replace the sulfone methoxyethyl substituent with methyl while retaining the aryl-sulfone attachment.",
      "property_liability_or_mechanism": ["nonessential side-chain metabolic surface"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["the extended sulfone side chain is not required for potency"],
      "preserve_constraints": ["preserve the aryl-SO2 linkage"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "selectivity_loss"],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [{"from": "Ar-SO2-CH2CH2OCH3", "to": "Ar-SO2-CH3"}]
    },
    {
      "strategy_id": "HLM_STAB_077",
      "strategy_name": "Aryl tert-butyl to 1-(trifluoromethyl)cyclopropyl replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "bioisosteric replacement",
      "required_motif": ["aryl-tert-butyl substituent"],
      "edit_instruction": "Replace the aryl tert-butyl group with aryl-1-(trifluoromethyl)cyclopropyl.",
      "property_liability_or_mechanism": ["oxidation-prone sp3 C-H surface on tert-butyl"],
      "allowed_modification_scope": ["non-core_substituent"],
      "applicable_when": ["a comparably bulky hydrophobic substituent is required but tert-butyl oxidation is problematic"],
      "preserve_constraints": ["preserve the aryl attachment point and approximate steric volume"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["lipophilicity_shift", "synthetic_complexity_increase"],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [{"from": "Ar-C(CH3)3", "to": "Ar-C1(CF3)CC1"}]
    },
    {
      "strategy_id": "HLM_STAB_078",
      "strategy_name": "Phenoxymethyl to oxymethyl-phenyl linker-order swap",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "linker-order swap",
      "required_motif": ["Ar-O-CH2-heteroaryl"],
      "edit_instruction": "Swap the local O/CH2 order to give Ar-CH2-O-heteroaryl.",
      "property_liability_or_mechanism": ["ether-adjacent oxidation and dealkylation sensitive to linker orientation"],
      "allowed_modification_scope": ["linker"],
      "applicable_when": ["both linker orientations preserve target-binding vectors"],
      "preserve_constraints": ["preserve Ar and heteroaryl attachment identities"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "metabolic_switching"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "Ar-O-CH2-HetAr", "to": "Ar-CH2-O-HetAr"}]
    },
    {
      "strategy_id": "HLM_STAB_079",
      "strategy_name": "S-Cyclopropyl thioether to sulfilimine replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "sulfur functional-group replacement",
      "required_motif": ["R-S-cyclopropyl thioether"],
      "edit_instruction": "Convert the sulfur center to the corresponding S-cyclopropyl sulfilimine.",
      "property_liability_or_mechanism": ["thioether sulfur oxidation"],
      "allowed_modification_scope": ["linker", "non-core_substituent"],
      "applicable_when": ["the target tolerates the altered sulfur oxidation state, geometry, and hydrogen-bonding profile"],
      "preserve_constraints": ["preserve the R and cyclopropyl sulfur attachments"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["potency_loss", "stereochemical_complexity"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "R-S-cyclopropyl", "to": "R-S(=NH)-cyclopropyl"}]
    },
    {
      "strategy_id": "HLM_STAB_080",
      "strategy_name": "N-Methyl CH3 to N-CD3 substitution",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "isotope substitution at N-dealkylation soft spot",
      "required_motif": ["N-methyl group undergoing or plausibly undergoing oxidative dealkylation"],
      "edit_instruction": "Replace the three N-methyl hydrogens with deuterium.",
      "property_liability_or_mechanism": ["rate-limiting C-H abstraction during N-dealkylation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["N-methyl C-H cleavage materially controls the dominant microsomal pathway"],
      "preserve_constraints": ["preserve connectivity and amine substitution pattern"],
      "expected_directional_changes": ["block_soft_spot", "increase_HLM_half_life"],
      "tradeoff_watchlist": ["metabolic_switching", "synthetic_complexity_increase"],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [{"from": "R2N-CH3", "to": "R2N-CD3"}]
    },
    {
      "strategy_id": "HLM_STAB_081",
      "strategy_name": "Acyclic N-alkyl amine to piperidine cyclization",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "cyclization",
      "required_motif": ["acyclic N-alkyl amine whose topology can be closed into piperidine"],
      "edit_instruction": "Cyclize the acyclic amine into an N-substituted piperidine while retaining the required N attachment.",
      "property_liability_or_mechanism": ["N-dealkylation and flexible amine-adjacent oxidation"],
      "allowed_modification_scope": ["side_chain_only"],
      "applicable_when": ["the target tolerates a six-membered cyclic amine geometry"],
      "preserve_constraints": ["preserve required N attachment and pharmacophore exit vectors"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "block_soft_spot"],
      "tradeoff_watchlist": ["potency_loss", "pKa_shift"],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [{"from": "acyclic N-alkyl amine", "to": "N-substituted piperidine"}]
    },
    {
      "strategy_id": "HLM_STAB_082",
      "strategy_name": "Install an ortho,ortho'-methylene bridge across a biaryl",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bridge installation",
      "required_motif": ["ortho-accessible biaryl with compatible external substituents"],
      "edit_instruction": "Install a methylene bridge between the two selected ortho positions to restrict biaryl rotation.",
      "property_liability_or_mechanism": ["rotational flexibility enabling productive metabolic binding"],
      "allowed_modification_scope": ["scaffold_core"],
      "applicable_when": ["the bridged conformation approximates the target-bound biaryl geometry"],
      "preserve_constraints": ["preserve external attachment identities and relative vectors"],
      "expected_directional_changes": ["decrease_intrinsic_clearance", "preserve_vector_geometry"],
      "tradeoff_watchlist": ["potency_loss", "synthetic_complexity_increase"],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [{"from": "ortho-accessible biaryl", "to": "ortho,ortho'-methylene-bridged biaryl"}]
    }
  ]
}
```