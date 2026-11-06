## 1. Compact merge and strategy audit

merge_inputs: target_property=HLM_metabolic_stability; runs_received=3/3; run00_json_strategies=102; run01_json_strategies=105; run02_json_strategies=80. fileciteturn0file3 fileciteturn0file2 fileciteturn0file1
input_validation: all_json_parsed=yes; same_target_property=yes; same_source_prompt=yes. fileciteturn0file0
candidate_union: input_strategy_occurrences=287; unique_higher_level_principles=11; unique_concrete_signatures=163; split_input_cards=8
merge_disposition: retained_higher_level=11; retained_concrete=141; exact_duplicates_merged=203; near_matches_kept_separate=36; split_candidates_created=15; excluded_chemically_invalid=0; excluded_mechanistically_indefensible=3; excluded_evidence_unverified=18; excluded_out_of_scope=1; excluded_blocked_source_dependent=0
run_coverage: retained_in_all_three=41; retained_in_two_runs=40; retained_in_one_run=71
evidence_reconciliation: evidence_labels_retained=152; upgraded_after_verification=0; downgraded=0; conflicts_resolved=62
sources: sources_included=50; sources_used_directly=50; full_primary_results_examined=2
source_reconciliation: evidence_table_rows=50; supported_strategy_id_union_count=152; literature_strategy_count=152; internal_knowledge_strategy_ids=[HLM_STAB_153]; final_strategy_count=153; unsupported_literature_strategy_ids=[]; unknown_supported_strategy_ids=[]
source_exclusion_audit: blocked_sources=9; overlaps_detected=0; blocked_sources_used=0
final_validation: duplicate_final_operation_signatures=[]; unresolved_merge_conflicts=[]; internal_knowledge_strategy_count=1; internal_knowledge_strategy_is_last=yes; json_parse=pass
merge_limitations: direct_HLM=0; most source review was abstract/figure-level, several bibliographies remain marked needs verification, and mechanistic/heuristic cards require series-specific testing.

| merge_id | kind | normalized_operation_or_principle | observed_in_runs | input_strategy_ids | disposition | final_ref | rationale |
| -------- | ---- | --------------------------------- | ---------------- | ------------------ | ----------- | --------- | --------- |
| M001 | higher_level | Soft-spot-directed structural redesign; dominant localized microsomal turnover | run00, run01, run02 | run00:HLM_STAB_001; run01:HLM_STAB_001; run02:HLM_STAB_001 | retained_strategy_id | HLM_STAB_001 | Distinct design principle retained at medicinal_chemistry_heuristic; concrete implementations remain separate. |
| M002 | higher_level | Site-specific blocking of oxidative carbon soft spots; CYP-mediated C-H oxidation | run01 | run01:HLM_STAB_002 | retained_strategy_id | HLM_STAB_002 | Distinct design principle retained at medicinal_chemistry_heuristic; concrete implementations remain separate. |
| M003 | higher_level | Electronic deactivation of oxidation-prone aromatic motifs; CYP-mediated aromatic oxidation | run00 | run00:HLM_STAB_002 | retained_strategy_id | HLM_STAB_003 | Distinct design principle retained at medicinal_chemistry_heuristic; concrete implementations remain separate. |
| M004 | higher_level | Steric shielding of enzyme-accessible soft spots; productive enzyme access to a localized metabolic site | run00 | run00:HLM_STAB_003 | retained_strategy_id | HLM_STAB_004 | Distinct design principle retained at medicinal_chemistry_heuristic; concrete implementations remain separate. |
| M005 | higher_level | Redesign heteroatom-adjacent oxidative liabilities; N-dealkylation, O-dealkylation, deamination, N-oxidation, or S-oxidation | run01, run02 | run01:HLM_STAB_003; run02:HLM_STAB_003 | retained_strategy_id | HLM_STAB_005 | Distinct design principle retained at mechanistic_hypothesis; concrete implementations remain separate. |
| M006 | higher_level | Replace or shield hydrolysis-prone acyl motifs; microsomal esterase or amidase hydrolysis | run00, run01, run02 | run00:HLM_STAB_004; run01:HLM_STAB_004; run02:HLM_STAB_004 | retained_strategy_id | HLM_STAB_006 | Distinct design principle retained at metabolism_proxy; concrete implementations remain separate. Conflicting run labels or dispositions were resolved conservatively. |
| M007 | higher_level | Conditional removal or masking of conjugation sites; cofactor-dependent microsomal conjugation | run00, run01 | run00:HLM_STAB_005; run01:HLM_STAB_007 | retained_strategy_id | HLM_STAB_007 | Distinct design principle retained at mechanistic_hypothesis; concrete implementations remain separate. Conflicting run labels or dispositions were resolved conservatively. |
| M008 | higher_level | Reduce productive microsomal enzyme engagement; high CYP-binding propensity and productive oxidative binding | run00, run01, run02 | run00:HLM_STAB_006; run01:HLM_STAB_006; run02:HLM_STAB_002 | retained_strategy_id | HLM_STAB_008 | Distinct design principle retained at physicochemical_rationale; concrete implementations remain separate. |
| M009 | higher_level | Topological restriction around a metabolic liability; productive metabolic conformation and accessible C-H oxidation | run00, run01, run02 | run00:HLM_STAB_007; run01:HLM_STAB_005; run02:HLM_STAB_005 | retained_strategy_id | HLM_STAB_009 | Distinct design principle retained at medicinal_chemistry_heuristic; concrete implementations remain separate. Conflicting run labels or dispositions were resolved conservatively. |
| M010 | higher_level | Kinetic-isotope blocking of rate-limiting C-H oxidation; primary kinetic isotope effect on C-H bond cleavage | run00, run02 | run00:HLM_STAB_008; run02:HLM_STAB_007 | retained_strategy_id | HLM_STAB_010 | Distinct design principle retained at mechanistic_hypothesis; concrete implementations remain separate. Conflicting run labels or dispositions were resolved conservatively. |
| M011 | higher_level | Replace an oxidation-prone thioether with a bounded stable surrogate; S-oxidation to sulfoxide or sulfone | run02 | run02:HLM_STAB_006 | retained_strategy_id | HLM_STAB_011 | Distinct design principle retained at mechanistic_hypothesis; concrete implementations remain separate. |
| M012 | concrete | oxidation-prone aryl C-H → aryl C-F; H-to-F substitution | run00, run01, run02 | run00:HLM_STAB_009; run01:HLM_STAB_008; run02:HLM_STAB_008 | retained_strategy_id | HLM_STAB_012 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. Conflicting run labels or dispositions were resolved conservatively. |
| M013 | concrete | p-H-C6H4-R → p-Cl-C6H4-R; H-to-Cl substitution | run00, run01, run02 | run00:HLM_STAB_010; run01:STAB-SEED-01.02; run02:HLM_STAB_009 | retained_strategy_id | HLM_STAB_013 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M014 | concrete | Ar-H → Ar-CN; H_to_CN_substitution | run00, run01, run02 | run00:HLM_STAB_011; run01:STAB-SEED-01.03; run02:STAB-SEED-01.03 | retained_strategy_id | HLM_STAB_014 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M015 | concrete | phenyl → 2-pyridyl; ring-atom replacement | run00, run01, run02 | run00:HLM_STAB_012; run00:HLM_STAB_015; run00:STAB-SEED-01.07; run00:STAB-SEED-13.02; run01:HLM_STAB_009; run01:HLM_STAB_091; run01:STAB-SEED-01.04; run01:STAB-SEED-13.03; run02:HLM_STAB_010 | retained_strategy_id | HLM_STAB_015 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M016 | concrete | phenyl → 3-pyridyl; ring-atom replacement | run00, run01, run02 | run00:HLM_STAB_013; run00:HLM_STAB_015; run00:STAB-SEED-01.07; run00:STAB-SEED-13.02; run01:HLM_STAB_009; run01:HLM_STAB_091; run01:STAB-SEED-01.04; run01:STAB-SEED-13.03; run02:HLM_STAB_011 | retained_strategy_id | HLM_STAB_016 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M017 | concrete | phenyl → 4-pyridyl; ring-atom replacement | run00, run01, run02 | run00:HLM_STAB_014; run00:HLM_STAB_015; run00:STAB-SEED-01.07; run00:STAB-SEED-13.02; run01:HLM_STAB_009; run01:HLM_STAB_091; run01:STAB-SEED-01.04; run01:STAB-SEED-13.03; run02:HLM_STAB_012 | retained_strategy_id | HLM_STAB_017 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M018 | concrete | disubstituted phenyl → vector-matched pyrimidinyl; heteroaryl replacement | run00, run01, run02 | run00:HLM_STAB_016; run01:HLM_STAB_010; run02:HLM_STAB_013; run02:HLM_STAB_072 | retained_strategy_id | HLM_STAB_018 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M019 | concrete | phenyl → thiophene; phenyl-to-thiophene replacement | run01 | run01:HLM_STAB_103 | retained_strategy_id | HLM_STAB_019 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. |
| M020 | concrete | R-1,4-phenyl-R' → R-1,3-bicyclo[1.1.1]pentane-R'; aromatic_to_saturated_bioisostere | run00, run01 | run00:HLM_STAB_097; run01:HLM_STAB_098; run01:STAB-DISC-005 | retained_strategy_id | HLM_STAB_020 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M021 | concrete | ortho-disubstituted phenyl → 2-oxabicyclo[2.1.1]hexane surrogate; saturated O-bridged ring replacement | run01 | run01:HLM_STAB_097; run01:HLM_STAB_098; run01:STAB-DISC-005 | retained_strategy_id | HLM_STAB_021 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. |
| M022 | concrete | cyclohexyl → all-cis-1,2,4,5-tetrafluorocyclohexyl; ring fluorination pattern replacement | run01 | run01:HLM_STAB_095 | retained_strategy_id | HLM_STAB_022 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. |
| M023 | concrete | BCP bridgehead-H → BCP bridgehead-F; bridgehead_fluorination | run00 | run00:HLM_STAB_098 | retained_strategy_id | HLM_STAB_023 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M024 | concrete | Ar-CH2-R → Ar-CF2-R; geminal fluorination | run00, run01, run02 | run00:HLM_STAB_017; run01:HLM_STAB_011; run02:HLM_STAB_014 | retained_strategy_id | HLM_STAB_024 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M025 | concrete | Ar-CH2-R → Ar-C(CH3)2-R; geminal substitution | run00, run01, run02 | run00:HLM_STAB_018; run01:HLM_STAB_012; run02:HLM_STAB_015 | retained_strategy_id | HLM_STAB_025 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M026 | concrete | Ar-CH2-R → Ar-C(=O)-R; oxidation-state editing | run00, run01, run02 | run00:HLM_STAB_019; run01:STAB-SEED-02.03; run02:HLM_STAB_016 | retained_strategy_id | HLM_STAB_026 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M027 | concrete | Ar-CH2-R → Ar-O-R; atom replacement | run00, run01, run02 | run00:HLM_STAB_020; run01:STAB-SEED-02.04; run02:HLM_STAB_017 | retained_strategy_id | HLM_STAB_027 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M028 | concrete | Ar-CH2-R → Ar-NH-R; CH2_to_NH_replacement | run00, run01, run02 | run00:HLM_STAB_021; run01:STAB-SEED-02.05; run02:STAB-SEED-02.05 | retained_strategy_id | HLM_STAB_028 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M029 | concrete | Ar-CH2-R → Ar-C1(R)CC1; ring replacement | run00, run01, run02 | run00:HLM_STAB_022; run01:HLM_STAB_013; run02:HLM_STAB_018 | retained_strategy_id | HLM_STAB_029 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M030 | concrete | Ar-CH2-R → Ar-R; benzylic-center deletion | run00, run01, run02 | run00:HLM_STAB_023; run01:HLM_STAB_014; run02:HLM_STAB_019 | retained_strategy_id | HLM_STAB_030 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M031 | concrete | R-CH=CH-CH2-R' → R-CH=CH-CHF-R'; H-to-F substitution | run00, run01, run02 | run00:HLM_STAB_024; run01:HLM_STAB_015; run02:HLM_STAB_020 | retained_strategy_id | HLM_STAB_031 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M032 | concrete | R-CH2-R' → R-CHF-R'; H-to-F substitution | run00, run01, run02 | run00:HLM_STAB_025; run01:HLM_STAB_016; run02:HLM_STAB_026 | retained_strategy_id | HLM_STAB_032 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M033 | concrete | R-CH=CH-CH2-R' → R-CH=CH-CHD-R'; isotope substitution | run00, run01, run02 | run00:HLM_STAB_026; run01:HLM_STAB_017; run02:HLM_STAB_021 | retained_strategy_id | HLM_STAB_033 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M034 | concrete | R-CH2-R' → R-CHD-R'; isotope substitution | run00, run01, run02 | run00:HLM_STAB_027; run01:HLM_STAB_018; run02:HLM_STAB_027 | retained_strategy_id | HLM_STAB_034 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M035 | concrete | X-CH2-CH2-CH3 → X-CH(CH3)2; skeletal branching | run00, run01, run02 | run00:HLM_STAB_028; run01:HLM_STAB_019; run02:HLM_STAB_022 | retained_strategy_id | HLM_STAB_035 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M036 | concrete | X-CH2CH2CH3 → X-CH(CH3)2; skeletal branching | run00, run01, run02 | run00:HLM_STAB_029; run01:HLM_STAB_020; run02:HLM_STAB_028 | retained_strategy_id | HLM_STAB_036 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M037 | concrete | R-CH=CH-CH2-R' → R-CH=CH-CH(CH3)-R'; mono-methyl substitution | run00, run01, run02 | run00:HLM_STAB_030; run01:HLM_STAB_021; run02:HLM_STAB_023 | retained_strategy_id | HLM_STAB_037 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M038 | concrete | R-CH2-R' → R-CH(CH3)-R'; mono-methyl substitution | run00, run01, run02 | run00:HLM_STAB_031; run01:HLM_STAB_022; run02:HLM_STAB_029 | retained_strategy_id | HLM_STAB_038 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M039 | concrete | pent-4-en-1-yl → cyclopent-2-en-1-yl; ring closure | run02 | run02:HLM_STAB_024 | retained_strategy_id | HLM_STAB_039 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M040 | concrete | R-CH2-CH=CH2 → R-cyclopropyl; cyclization | run00, run01 | run00:HLM_STAB_032; run01:HLM_STAB_023 | retained_strategy_id | HLM_STAB_040 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M041 | concrete | R-CH2CH2CH3 → R-cyclopropyl; cyclization | run00, run01, run02 | run00:HLM_STAB_033; run00:HLM_STAB_086; run01:HLM_STAB_024; run01:HLM_STAB_078; run01:HLM_STAB_080; run01:STAB-SEED-11.04; run02:HLM_STAB_067 | retained_strategy_id | HLM_STAB_041 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M042 | concrete | n-butyl → cyclobutyl; ring closure | run01, run02 | run01:HLM_STAB_078; run01:STAB-SEED-11.04; run02:HLM_STAB_030 | retained_strategy_id | HLM_STAB_042 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M043 | concrete | n-pentyl → cyclopentyl; cyclization | run01, run02 | run01:HLM_STAB_078; run01:STAB-SEED-11.04; run02:HLM_STAB_064 | retained_strategy_id | HLM_STAB_043 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M044 | concrete | A-CH2-B → A-B; carbon deletion | run00, run01, run02 | run00:HLM_STAB_034; run01:HLM_STAB_025; run02:HLM_STAB_025 | retained_strategy_id | HLM_STAB_044 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M045 | concrete | X-CH2-CH2-CH3 → X-CH2-CH3; chain shortening | run00, run01, run02 | run00:HLM_STAB_035; run00:HLM_STAB_082; run01:HLM_STAB_026; run01:HLM_STAB_075; run01:HLM_STAB_092; run02:HLM_STAB_058; run02:HLM_STAB_073 | retained_strategy_id | HLM_STAB_045 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M046 | concrete | A-CH2-B → A-B; linker shortening | run00, run01, run02 | run00:HLM_STAB_083; run01:HLM_STAB_081; run02:HLM_STAB_031; run02:HLM_STAB_059 | retained_strategy_id | HLM_STAB_046 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M047 | concrete | A-CH2-CH2-B → A-CH=CH-B; bond-order editing | run00, run01, run02 | run00:HLM_STAB_084; run01:HLM_STAB_077; run02:HLM_STAB_062 | retained_strategy_id | HLM_STAB_047 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M048 | concrete | A-CH2-CH2-B → A-CH=CH-B; bond-order editing | run00, run01, run02 | run00:HLM_STAB_085; run01:HLM_STAB_083; run02:HLM_STAB_063 | retained_strategy_id | HLM_STAB_048 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M049 | concrete | side-chain C-C → side-chain C≡C; side-chain alkyne installation | run01 | run01:HLM_STAB_104 | retained_strategy_id | HLM_STAB_049 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M050 | concrete | linker C-C → linker C≡C; linker alkyne installation | run01 | run01:HLM_STAB_105 | retained_strategy_id | HLM_STAB_050 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M051 | concrete | A-(CH2)4-B → A-(1,4-cyclobutyl)-B; cyclization | run02 | run02:HLM_STAB_065 | retained_strategy_id | HLM_STAB_051 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M052 | concrete | R-CH2-CH2-CH2-R' → R-trans-1,2-cyclopropyl-R'; linker_cyclization | run00, run01 | run00:HLM_STAB_087; run01:HLM_STAB_084; run01:STAB-SEED-11.10 | retained_strategy_id | HLM_STAB_052 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M053 | concrete | A-CH2-CH2-B → A-cyclopropyl-B; conformational restriction | run01, run02 | run01:HLM_STAB_084; run01:HLM_STAB_086; run01:STAB-SEED-11.10; run02:HLM_STAB_068 | retained_strategy_id | HLM_STAB_053 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M054 | concrete | phenyl-ethyl tether → indane-like fused analogue; side-chain ring fusion | run00, run01 | run00:STAB-SEED-11.09; run01:HLM_STAB_079 | retained_strategy_id | HLM_STAB_054 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M055 | concrete | phenyl-cyclohexyl → tetralin; ring fusion | run02 | run02:HLM_STAB_066 | retained_strategy_id | HLM_STAB_055 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M056 | concrete | biphenyl → vector-matched naphthalene; ring fusion | run02 | run02:HLM_STAB_069 | retained_strategy_id | HLM_STAB_056 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M057 | concrete | ortho-accessible biaryl → ortho,ortho'-methylene-bridged biaryl; bridge installation | run02 | run02:HLM_STAB_082 | retained_strategy_id | HLM_STAB_057 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M058 | concrete | R-configured metabolism-sensitive center → S-configured center with identical connectivity; stereochemical_inversion | run00 | run00:HLM_STAB_099 | retained_strategy_id | HLM_STAB_058 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M059 | concrete | linker CH2 → linker CH(CH3); linker mono-methylation | run01 | run01:HLM_STAB_099 | retained_strategy_id | HLM_STAB_059 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. |
| M060 | concrete | R2CH → R2C(CN); soft-spot cyano substitution | run01 | run01:HLM_STAB_100 | retained_strategy_id | HLM_STAB_060 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. |
| M061 | concrete | R-O-CH2-R' → R-CH2-CH2-R'; ether-to-carbon-linker replacement | run00, run01 | run00:HLM_STAB_036; run01:HLM_STAB_027 | retained_strategy_id | HLM_STAB_061 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M062 | concrete | Ar-O-CH2-R → Ar-CH2-R; ether-oxygen deletion | run02 | run02:HLM_STAB_032 | retained_strategy_id | HLM_STAB_062 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M063 | concrete | A-CH2-O-CH2-B → A-CH2-CH2-B; heteroatom deletion | run01, run02 | run01:HLM_STAB_076; run01:HLM_STAB_082; run02:HLM_STAB_060 | retained_strategy_id | HLM_STAB_063 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M064 | concrete | A-CH2-O-CH2-B → A-CH2-CH2-CH2-B; linker atom replacement | run02 | run02:HLM_STAB_061 | retained_strategy_id | HLM_STAB_064 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M065 | concrete | Ar-O-CH3 → Ar-O-CHF2; methyl-to-difluoromethyl ether replacement | run02 | run02:HLM_STAB_033 | retained_strategy_id | HLM_STAB_065 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M066 | concrete | Ar-O-CH3 → Ar-O-CF3; methyl-to-trifluoromethyl ether replacement | run00, run02 | run00:HLM_STAB_037; run02:HLM_STAB_034 | retained_strategy_id | HLM_STAB_066 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M067 | concrete | R-O-CH2-R' → R-O-CF2-R'; alpha-difluoro ether replacement | run01 | run01:HLM_STAB_028 | retained_strategy_id | HLM_STAB_067 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M068 | concrete | R-O-CH2CH3 → R-O-cyclopropyl; cycloalkyl-ether replacement | run00, run01, run02 | run00:STAB-SEED-04.03; run01:HLM_STAB_029; run02:STAB-SEED-04.04 | retained_strategy_id | HLM_STAB_068 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M069 | concrete | R-O-alkyl → R-O-C(O)-NR'; ether-to-carbamate replacement | run00, run01, run02 | run00:HLM_STAB_038; run01:HLM_STAB_030; run02:STAB-SEED-04.05 | retained_strategy_id | HLM_STAB_069 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M070 | concrete | R-O-alkyl → R-O-pyridyl; alkyl-to-heteroaryl ether replacement | run00, run01, run02 | run00:HLM_STAB_039; run01:HLM_STAB_031; run02:STAB-SEED-04.06 | retained_strategy_id | HLM_STAB_070 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M071 | concrete | Ar-O-CH2-R → Ar-CH2-O-R; ether-linker direction reversal | run01, run02 | run01:HLM_STAB_102; run02:HLM_STAB_078 | retained_strategy_id | HLM_STAB_071 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. Conflicting run labels or dispositions were resolved conservatively. |
| M072 | concrete | R-N(CH3)-CH2CH3 → R-N1CCC1; amine_cyclization | run00, run01 | run00:HLM_STAB_040; run01:STAB-SEED-05.01 | retained_strategy_id | HLM_STAB_072 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M073 | concrete | acyclic N-alkyl amine → N-substituted pyrrolidine; cyclization | run00, run01, run02 | run00:HLM_STAB_041; run01:HLM_STAB_032; run02:HLM_STAB_035 | retained_strategy_id | HLM_STAB_073 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M074 | concrete | acyclic N-alkyl amine → N-substituted piperidine; cyclization | run01, run02 | run01:STAB-SEED-05.03; run02:HLM_STAB_081 | retained_strategy_id | HLM_STAB_074 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M075 | concrete | R2N-CH3 → R2N-cyclopropyl; N-cyclopropyl substitution | run02 | run02:HLM_STAB_036 | retained_strategy_id | HLM_STAB_075 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M076 | concrete | R-CH2-NH-R' → R-C(=O)-NH-R'; functional-group replacement | run00, run01, run02 | run00:HLM_STAB_043; run01:HLM_STAB_034; run02:HLM_STAB_037 | retained_strategy_id | HLM_STAB_076 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M077 | concrete | R-CH2-NH-R' → R-O-C(=O)-NH-R'; functional-group replacement | run00, run01, run02 | run00:HLM_STAB_044; run01:HLM_STAB_035; run02:HLM_STAB_038 | retained_strategy_id | HLM_STAB_077 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M078 | concrete | R-CH2-NH-R' → R-S(=O)2-NH-R'; functional-group replacement | run00, run01, run02 | run00:HLM_STAB_045; run01:HLM_STAB_036; run02:HLM_STAB_039 | retained_strategy_id | HLM_STAB_078 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M079 | concrete | R2N-CH2R' → R2NH; single N-dealkyl deletion | run00, run01, run02 | run00:HLM_STAB_046; run00:STAB-SEED-05.07; run01:HLM_STAB_037; run02:HLM_STAB_040 | retained_strategy_id | HLM_STAB_079 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M080 | concrete | R-NH-CH2R' → R-NH2; single N-dealkyl deletion | run00, run01 | run00:HLM_STAB_046; run00:STAB-SEED-05.07; run01:HLM_STAB_038 | retained_strategy_id | HLM_STAB_080 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M081 | concrete | Ar-CH2CH2-N(CH3)2 → Ar-H; side_chain_deletion | run00, run01 | run00:HLM_STAB_047; run01:HLM_STAB_039 | retained_strategy_id | HLM_STAB_081 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M082 | concrete | Ar-NR2 → Ar-H; amine deletion | run02 | run02:HLM_STAB_041 | retained_strategy_id | HLM_STAB_082 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M083 | concrete | piperidine → 3-fluoropiperidine; beta_fluorination | run00 | run00:HLM_STAB_048 | retained_strategy_id | HLM_STAB_083 | Atomic edit has bounded physicochemical-direction support; the HLM effect remains context-dependent. |
| M084 | concrete | R2N-CH2-R → R2N-CHF-R; alpha-fluorination | run02 | run02:HLM_STAB_043 | retained_strategy_id | HLM_STAB_084 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M085 | concrete | N-CH2-R → N-CF2-R; alpha-carbon difluorination | run01 | run01:HLM_STAB_042 | retained_strategy_id | HLM_STAB_085 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M086 | concrete | R2N-CH2-R → R2N-CH(CH3)-R; alpha-methyl substitution | run00, run01, run02 | run00:HLM_STAB_042; run00:HLM_STAB_050; run01:HLM_STAB_033; run01:HLM_STAB_041; run02:HLM_STAB_044; run02:STAB-SEED-05.02 | retained_strategy_id | HLM_STAB_086 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M087 | concrete | R-N-CH2-R' → R-N-C(CH3)2-R'; geminal_substitution | run00 | run00:HLM_STAB_051 | retained_strategy_id | HLM_STAB_087 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M088 | concrete | N-substituted piperidine → N-substituted morpholine; ring-atom replacement | run00, run01, run02 | run00:HLM_STAB_049; run01:HLM_STAB_040; run01:HLM_STAB_088; run02:HLM_STAB_042 | retained_strategy_id | HLM_STAB_088 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M089 | concrete | R-CH2-NH2 → R-C(=O)-NH2; oxidative-deamination-resistant replacement | run01, run02 | run01:HLM_STAB_043; run02:HLM_STAB_045 | retained_strategy_id | HLM_STAB_089 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M090 | concrete | tertiary N-alkyl amine → N,N,O-trisubstituted hydroxylamine; amine-to-hydroxylamine isostere | run00, run01 | run00:HLM_STAB_052; run01:HLM_STAB_096 | retained_strategy_id | HLM_STAB_090 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. Conflicting run labels or dispositions were resolved conservatively. |
| M091 | concrete | 2-azaspiro[3.3]heptane → 1-azaspiro[3.3]heptane; spiro-amine nitrogen-position isomerization | run01 | run01:HLM_STAB_101 | retained_strategy_id | HLM_STAB_091 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. |
| M092 | concrete | substituted piperidine → vector-matched pyrrolidine; ring contraction | run00, run02 | run00:HLM_STAB_089; run02:HLM_STAB_070; run02:STAB-SEED-12.08 | retained_strategy_id | HLM_STAB_092 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M093 | concrete | N-substituted piperidine → N-substituted azetidine; ring_contraction | run00, run02 | run00:HLM_STAB_102; run02:STAB-SEED-12.08 | retained_strategy_id | HLM_STAB_093 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M094 | concrete | N-substituted morpholine → N-substituted 2,6-dimethylmorpholine; alpha_carbon_methyl_shielding | run00 | run00:HLM_STAB_096 | retained_strategy_id | HLM_STAB_094 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M095 | concrete | R2N-CH3 → R2N-CD3; isotope substitution at N-dealkylation soft spot | run02 | run02:HLM_STAB_080 | retained_strategy_id | HLM_STAB_095 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M096 | concrete | R-C(=O)-O-R' → R-C(=O)-NH-R'; ester-to-amide replacement | run00, run01, run02 | run00:HLM_STAB_053; run01:HLM_STAB_044; run02:HLM_STAB_046 | retained_strategy_id | HLM_STAB_096 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M097 | concrete | ester → carbamate; ester-to-carbamate replacement | run00, run01, run02 | run00:HLM_STAB_054; run01:HLM_STAB_045; run02:STAB-SEED-07.02 | retained_strategy_id | HLM_STAB_097 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M098 | concrete | R-C(O)-O-R' → R-CH2-O-R'; ester-to-ether replacement | run01, run02 | run01:HLM_STAB_046; run02:STAB-SEED-07.03 | retained_strategy_id | HLM_STAB_098 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M099 | concrete | R-C(=O)-O-R' → R-O-R'; ester_to_ether_replacement | run00 | run00:HLM_STAB_055 | retained_strategy_id | HLM_STAB_099 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M100 | concrete | R-C(O)-O-R' → R-C(O)-R'; ester-to-ketone replacement | run00, run01, run02 | run00:HLM_STAB_056; run01:HLM_STAB_047; run02:STAB-SEED-07.04 | retained_strategy_id | HLM_STAB_100 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M101 | concrete | R-C(=O)-O-R' → R-1,2,4-oxadiazolyl-R'; bioisosteric replacement | run00, run01, run02 | run00:HLM_STAB_057; run01:HLM_STAB_048; run02:HLM_STAB_049 | retained_strategy_id | HLM_STAB_101 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M102 | concrete | R-C(=O)-O-R' → R-1,3,4-oxadiazolyl-R'; bioisosteric replacement | run01, run02 | run01:HLM_STAB_049; run02:HLM_STAB_050 | retained_strategy_id | HLM_STAB_102 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M103 | concrete | R-C(=O)-O-R' → 1-R-4-R'-1,2,3-triazole; ester_to_heteroaromatic_isostere | run00 | run00:HLM_STAB_058 | retained_strategy_id | HLM_STAB_103 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M104 | concrete | R-C(=O)-O-R' → R-1,2,4-triazolyl-R'; bioisosteric replacement | run01, run02 | run01:HLM_STAB_050; run02:HLM_STAB_051 | retained_strategy_id | HLM_STAB_104 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M105 | concrete | R-CH2-C(O)-NH-R' → R-CH(CH3)-C(O)-NH-R'; adjacent steric shielding | run01 | run01:HLM_STAB_051 | retained_strategy_id | HLM_STAB_105 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M106 | concrete | unbranched carbamate-adjacent carbon → alpha-branched carbamate-adjacent carbon; adjacent steric shielding | run01 | run01:HLM_STAB_052 | retained_strategy_id | HLM_STAB_106 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M107 | concrete | R-C(O)-NH-R' → R-C(O)-N(CH3)-R'; amide N-methylation | run00, run01, run02 | run00:HLM_STAB_059; run01:HLM_STAB_053; run02:STAB-SEED-08.01 | retained_strategy_id | HLM_STAB_107 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M108 | concrete | R-O-C(O)-NH-R' → R-O-C(O)-N(CH3)-R'; carbamate N-methylation | run00, run01, run02 | run00:HLM_STAB_060; run01:HLM_STAB_054; run02:STAB-SEED-08.06 | retained_strategy_id | HLM_STAB_108 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M109 | concrete | R-C(O)-NH-R' → R-NH-C(O)-R'; amide reversal | run00, run01, run02 | run00:STAB-SEED-08.05; run01:HLM_STAB_055; run02:STAB-SEED-08.03 | retained_strategy_id | HLM_STAB_109 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M110 | concrete | R-C(=O)-NH-R' → 3-R-5-R'-1,2,4-oxadiazole; amide_to_heteroaromatic_isostere | run00 | run00:HLM_STAB_061 | retained_strategy_id | HLM_STAB_110 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M111 | concrete | amide → 1,3,4-oxadiazole; amide-to-1,3,4-oxadiazole replacement | run01 | run01:HLM_STAB_057 | retained_strategy_id | HLM_STAB_111 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M112 | concrete | R-C(=O)-NH-R' → 1-R-4-R'-1,2,3-triazole; amide_to_heteroaromatic_isostere | run00 | run00:HLM_STAB_062 | retained_strategy_id | HLM_STAB_112 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M113 | concrete | R-C(=O)-NH-R' → R-1,2,4-triazolyl-R'; heterocycle replacement | run01, run02 | run01:HLM_STAB_056; run02:HLM_STAB_052 | retained_strategy_id | HLM_STAB_113 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M114 | concrete | acyclic carbamate → oxazolidinone; carbamate cyclization to oxazolidinone | run01 | run01:HLM_STAB_058 | retained_strategy_id | HLM_STAB_114 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M115 | concrete | R-C(O)-NH-R' → R-R'; amide-linker deletion | run00, run01, run02 | run00:HLM_STAB_063; run01:HLM_STAB_059; run02:STAB-SEED-08.05 | retained_strategy_id | HLM_STAB_115 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M116 | concrete | R-O-C(O)-NR' → R-O-R'; carbamate-to-ether simplification | run01 | run01:HLM_STAB_060 | retained_strategy_id | HLM_STAB_116 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M117 | concrete | R-O-C(=O)-NH-R' → R-R'; functional_group_deletion | run00, run02 | run00:HLM_STAB_064; run02:STAB-SEED-08.10 | retained_strategy_id | HLM_STAB_117 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M118 | concrete | gamma-lactam → delta-lactam; lactam ring expansion | run01 | run01:HLM_STAB_087 | retained_strategy_id | HLM_STAB_118 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. |
| M119 | concrete | R-S-R' → R-S(=O)2-R'; oxidation-state replacement | run00, run01, run02 | run00:HLM_STAB_065; run01:HLM_STAB_061; run02:HLM_STAB_053 | retained_strategy_id | HLM_STAB_119 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M120 | concrete | R-S-R' → R-S(=O)-R'; oxidation-state replacement | run00, run01, run02 | run00:HLM_STAB_066; run01:HLM_STAB_062; run02:HLM_STAB_054 | retained_strategy_id | HLM_STAB_120 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M121 | concrete | R-S-R' → R-O-R'; sulfur-to-oxygen atom replacement | run00, run01, run02 | run00:HLM_STAB_067; run01:HLM_STAB_063; run02:HLM_STAB_055 | retained_strategy_id | HLM_STAB_121 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M122 | concrete | R-S-R' → R-CH2-R'; sulfur-to-carbon replacement | run00, run01, run02 | run00:HLM_STAB_068; run01:HLM_STAB_064; run02:HLM_STAB_056 | retained_strategy_id | HLM_STAB_122 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M123 | concrete | R-S-CH2-R' → R-S-CH(CH3)-R'; alpha_methyl_substitution | run00 | run00:HLM_STAB_100 | retained_strategy_id | HLM_STAB_123 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M124 | concrete | R-S-cyclopropyl → R-S(=NH)-cyclopropyl; sulfur functional-group replacement | run02 | run02:HLM_STAB_079 | retained_strategy_id | HLM_STAB_124 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M125 | concrete | Ar-SO2-CH2CH2OCH3 → Ar-SO2-CH3; side-chain trimming | run02 | run02:HLM_STAB_076 | retained_strategy_id | HLM_STAB_125 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M126 | concrete | Ar-OH → Ar-H; phenolic-OH deletion | run00, run01, run02 | run00:HLM_STAB_069; run01:HLM_STAB_065; run02:STAB-SEED-10.01 | retained_strategy_id | HLM_STAB_126 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M127 | concrete | 1,2-dihydroxyphenyl → phenyl; functional_group_deletion | run00 | run00:HLM_STAB_070 | retained_strategy_id | HLM_STAB_127 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M128 | concrete | Ar-NH2 → Ar-H; aniline-NH2 deletion | run00, run01, run02 | run00:HLM_STAB_071; run01:HLM_STAB_070; run02:STAB-SEED-10.09 | retained_strategy_id | HLM_STAB_128 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M129 | concrete | Ar-OH → Ar-OCH3; phenolic-OH methyl masking | run00, run01 | run00:HLM_STAB_072; run01:HLM_STAB_066 | retained_strategy_id | HLM_STAB_129 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M130 | concrete | 1,2-dihydroxyphenyl → 1-hydroxy-2-methoxyphenyl; selective_O_methyl_masking | run00 | run00:HLM_STAB_073 | retained_strategy_id | HLM_STAB_130 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M131 | concrete | Ar-NH2 → Ar-NH-C(O)CH3; aniline acyl masking | run00, run01, run02 | run00:HLM_STAB_074; run01:HLM_STAB_071; run02:STAB-SEED-10.10 | retained_strategy_id | HLM_STAB_131 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M132 | concrete | unsubstituted ortho-phenol → ortho-methyl phenol; ortho steric shielding | run00, run01, run02 | run00:HLM_STAB_075; run01:HLM_STAB_067; run02:STAB-SEED-10.03 | retained_strategy_id | HLM_STAB_132 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M133 | concrete | unsubstituted catechol flank C-H → flank-methyl catechol; methyl_steric_shielding | run00, run01, run02 | run00:HLM_STAB_076; run01:STAB-SEED-10.08; run02:STAB-SEED-10.07 | retained_strategy_id | HLM_STAB_133 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M134 | concrete | unsubstituted ortho-aniline → ortho-methylaniline; ortho steric shielding | run00, run01, run02 | run00:HLM_STAB_077; run01:HLM_STAB_072; run02:STAB-SEED-10.11 | retained_strategy_id | HLM_STAB_134 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M135 | concrete | unsubstituted ortho-phenol → ortho-fluorophenol; aryl electronic deactivation | run01, run02 | run01:HLM_STAB_068; run02:STAB-SEED-10.04 | retained_strategy_id | HLM_STAB_135 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M136 | concrete | unsubstituted ortho-aniline → ortho-fluoroaniline; aryl electronic deactivation | run01, run02 | run01:HLM_STAB_073; run02:STAB-SEED-10.12 | retained_strategy_id | HLM_STAB_136 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M137 | concrete | hydroxyphenyl C-H → hydroxypyridyl N; ring_CH_to_N_replacement | run00 | run00:HLM_STAB_078 | retained_strategy_id | HLM_STAB_137 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M138 | concrete | dihydroxyphenyl C-H → dihydroxypyridyl N; ring_CH_to_N_replacement | run00, run01 | run00:HLM_STAB_079; run01:STAB-SEED-10.10 | retained_strategy_id | HLM_STAB_138 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M139 | concrete | aniline → 2-aminopyridine; aniline-to-aminopyridine bioisostere | run00, run01 | run00:HLM_STAB_080; run01:HLM_STAB_074 | retained_strategy_id | HLM_STAB_139 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M140 | concrete | phenol pharmacophore → 2-aminopyrimidine; phenol-to-aminopyrimidine bioisostere | run01 | run01:HLM_STAB_069 | retained_strategy_id | HLM_STAB_140 | Bounded edit with exact or close experimental metabolism evidence; direct-HLM fields remain incomplete. |
| M141 | concrete | substituted aniline → attachment-matched 1-aminonorbornane; aniline_bioisostere_replacement | run00 | run00:HLM_STAB_081 | retained_strategy_id | HLM_STAB_141 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M142 | concrete | Ar-OH → Ar-O-CHF2; fluoroalkyl masking | run02 | run02:HLM_STAB_057 | retained_strategy_id | HLM_STAB_142 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M143 | concrete | R-CH3 → R-CH2OH; polar-group installation | run00, run01, run02 | run00:STAB-SEED-13.04; run01:HLM_STAB_093; run02:HLM_STAB_074 | retained_strategy_id | HLM_STAB_143 | Atomic edit has bounded physicochemical-direction support; the HLM effect remains context-dependent. Conflicting run labels or dispositions were resolved conservatively. |
| M144 | concrete | pyrazole N-H → pyrazole N-CH2CH3; N-alkyl masking | run02 | run02:HLM_STAB_075 | retained_strategy_id | HLM_STAB_144 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. |
| M145 | concrete | R-CH2-R' → R-O-R'; carbon-to-heteroatom replacement | run01, run02 | run01:HLM_STAB_089; run02:HLM_STAB_071 | retained_strategy_id | HLM_STAB_145 | Atomic edit has bounded physicochemical-direction support; the HLM effect remains context-dependent. Conflicting run labels or dispositions were resolved conservatively. |
| M146 | concrete | R-CH2-R' → R-NH-R'; carbon-to-nitrogen replacement | run01 | run01:HLM_STAB_090 | retained_strategy_id | HLM_STAB_146 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M147 | concrete | substituted cyclohexane → attachment-matched cyclopentane; ring_contraction | run00, run01, run02 | run00:HLM_STAB_088; run01:STAB-SEED-12.01; run02:STAB-SEED-12.01 | retained_strategy_id | HLM_STAB_147 | Atomic edit has bounded physicochemical-direction support; the HLM effect remains context-dependent. Conflicting run labels or dispositions were resolved conservatively. |
| M148 | concrete | attachment-defined cyclohexane → attachment-matched tetrahydropyran; ring_atom_replacement | run00, run01, run02 | run00:HLM_STAB_092; run01:STAB-SEED-12.05; run02:STAB-SEED-12.03 | retained_strategy_id | HLM_STAB_148 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M149 | concrete | R-cyclohexyl → R-bicyclo[3.1.0]hexyl; matched_ring_replacement | run00, run01, run02 | run00:HLM_STAB_093; run01:STAB-SEED-12.07; run02:STAB-SEED-12.04 | retained_strategy_id | HLM_STAB_149 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. Conflicting run labels or dispositions were resolved conservatively. |
| M150 | concrete | substituted piperidine → attachment-matched 3-azabicyclo[3.1.0]hexane; matched_ring_replacement | run00 | run00:HLM_STAB_094 | retained_strategy_id | HLM_STAB_150 | Chemically valid atomic edit with an applicable microsomal-metabolism mechanism; no direct-HLM claim. |
| M151 | concrete | R-C(CH3)3 → R-C1(CF3)CC1; metabolically_hardened_group_replacement | run00, run01, run02 | run00:HLM_STAB_095; run01:HLM_STAB_094; run02:HLM_STAB_077 | retained_strategy_id | HLM_STAB_151 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M152 | concrete | aza-ring -CH2- → aza-ring -Si(CH3)2-; carbon_to_silicon_ring_atom_replacement | run00, run02 | run00:HLM_STAB_101; run02:STAB-DISC-007 | retained_strategy_id | HLM_STAB_152 | Atomic operation supported as a bounded medicinal-chemistry/MMP family; applicability limits are explicit. Conflicting run labels or dispositions were resolved conservatively. |
| M153 | concrete | aldehyde R-CHO → nitrile R-CN; carbonyl bioisosteric replacement | run02 | run02:STAB-DISC-012 | excluded_evidence_unverified | aldehyde_to_nitrile | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M154 | concrete | secondary amide N-H → N-CH2CF3 amide; N-trifluoroethyl substitution | run00 | run00:STAB-SEED-08.03 | excluded_evidence_unverified | amide_N_trifluoroethyl_substitution | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M155 | concrete | amide-adjacent CH2 → CHF; alpha-fluorination | run02 | run02:STAB-SEED-08.02 | excluded_evidence_unverified | amide_alpha_fluorination | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M156 | concrete | carbamate O-CH2-R → O-CHF-R; alpha-fluorination | run02 | run02:STAB-SEED-08.07 | excluded_evidence_unverified | carbamate_O_alpha_fluorination | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M157 | concrete | carbamate O-H → O-CH2CF3; O-trifluoroethyl substitution | run00 | run00:STAB-SEED-08.04 | excluded_evidence_unverified | carbamate_O_trifluoroethyl_substitution | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M158 | concrete | carbamate → 1,2,3-triazole; bioisosteric replacement | run00 | run00:STAB-SEED-08.09 | excluded_evidence_unverified | carbamate_to_123_triazole | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M159 | concrete | carbamate → 1,2,4-oxadiazole; bioisosteric replacement | run00, run02 | run00:STAB-SEED-08.08; run02:STAB-SEED-08.09 | excluded_evidence_unverified | carbamate_to_124_oxadiazole | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M160 | concrete | catechol ring C-H → C-F; ring fluorination | run01, run02 | run01:STAB-SEED-10.09; run02:STAB-SEED-10.08 | excluded_evidence_unverified | catechol_ring_fluorination | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M161 | concrete | catechol → methylenedioxy benzodioxole; cyclic acetal masking | run00, run01, run02 | run00:STAB-SEED-10.14; run01:STAB-SEED-10.07; run02:STAB-SEED-10.06 | excluded_evidence_unverified | catechol_to_benzodioxole | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M162 | concrete | lactone C(O)-O → lactam C(O)-NH; ring-linkage heteroatom replacement | run02 | run02:STAB-DISC-010 | excluded_evidence_unverified | lactone_to_lactam | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M163 | concrete | phenol → 2-pyridone; heteroaromatic bioisosteric replacement | run00 | run00:STAB-SEED-10.13 | excluded_evidence_unverified | phenol_to_2_pyridone | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M164 | concrete | piperidine → 1-azaspiro[3.3]heptane; matched-ring replacement | run01 | run01:STAB-SEED-12.08 | excluded_evidence_unverified | piperidine_to_azaspiro | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M165 | concrete | R-O-C(O)-NR′ → R-NR′-C(O)-O; carbamate reversal | run02 | run02:STAB-SEED-08.08 | excluded_evidence_unverified | reverse_carbamate | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M166 | concrete | catechol → monophenol; single hydroxyl deletion | run01, run02 | run01:STAB-SEED-10.06; run02:STAB-SEED-10.05 | excluded_evidence_unverified | single_catechol_OH_deletion | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M167 | concrete | tert-butyl → 1-(trifluoromethyl)cyclobutyl; bioisosteric replacement | run02 | run02:STAB-DISC-008 | excluded_evidence_unverified | tBu_to_CF3_cyclobutyl | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M168 | concrete | tetrahydropyran → tetrahydrofuran; ring contraction | run01 | run01:STAB-SEED-12.02 | excluded_evidence_unverified | tetrahydropyran_to_tetrahydrofuran | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M169 | concrete | thioether-linked scaffold → pyridyl scaffold; sulfur-linkage replacement | run01 | run01:STAB-SEED-09.05 | excluded_evidence_unverified | thioether_to_pyridyl_scaffold | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M170 | concrete | ring-adjacent acyclic linker → unspecified fused bicyclic linker; ring fusion | run00, run01 | run00:STAB-SEED-11.10; run01:HLM_STAB_085 | excluded_evidence_unverified | unbounded_fused_bicyclic_linker | Exact, bounded-family, and mechanism/precedent searches found no qualifying support. |
| M171 | concrete | pyrrolidine → piperidine; saturated N-heterocycle ring expansion | run00, run02 | run00:HLM_STAB_091; run02:STAB-SEED-12.06; run02:STAB-SEED-12.08 | excluded_mechanistically_indefensible | N_heterocycle_ring_expansion | No bounded context preserved a defensible positive HLM-stability direction. |
| M172 | concrete | cyclopentane → cyclohexane; saturated carbocycle ring expansion | run00, run01, run02 | run00:HLM_STAB_090; run01:STAB-SEED-12.03; run02:STAB-SEED-12.02 | excluded_mechanistically_indefensible | carbocycle_ring_expansion | No bounded context preserved a defensible positive HLM-stability direction. |
| M173 | concrete | ketone R-C(O)-R′ → secondary alcohol R-CH(OH)-R′; carbonyl reduction | run02 | run02:STAB-DISC-011 | excluded_mechanistically_indefensible | ketone_to_secondary_alcohol | No bounded context preserved a defensible positive HLM-stability direction. |
| M174 | concrete | piperazine → piperidine; diamine-to-monoamine ring replacement | run01 | run01:STAB-DISC-009 | excluded_out_of_scope | piperazine_to_piperidine | Available evidence addressed reactive-metabolite mitigation rather than parent-compound HLM stability. |

## 2. Compact merged evidence

| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | -------------------- | ------------ | ---------------------- | ---------- |
| S01 | Dossetter AG. *Statistical analysis of in vitro HLM metabolic stability of small phenyl substituents.* Bioorg Med Chem. 2010;18:4405–4414. DOI 10.1016/j.bmc.2010.04.077. fileciteturn0file1 | Primary HLM matched-pair/statistical study of small phenyl substituents; supports aryl soft-spot substitution and electronic blocking principles. | abstract/figure examined | HLM_STAB_001, HLM_STAB_002, HLM_STAB_003, HLM_STAB_012, HLM_STAB_013, HLM_STAB_014 | Abstract/result-level evidence; individual parent/child values and conditions were not verified, so no direct_HLM assignment. |
| S02 | Dossetter AG, Douglas AT, O’Donnell C. *Matched molecular pair analysis of HLM stability for heterocyclic replacements of disubstituted benzene.* MedChemComm. 2012;3:1164–1169. DOI 10.1039/C2MD20155K. fileciteturn0file1 | Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial. | abstract/figure examined | HLM_STAB_003, HLM_STAB_008, HLM_STAB_015, HLM_STAB_016, HLM_STAB_017, HLM_STAB_018, HLM_STAB_088, HLM_STAB_092, HLM_STAB_137, HLM_STAB_138, HLM_STAB_139, HLM_STAB_148, HLM_STAB_149, HLM_STAB_150 | abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support |
| S03 | Dossetter AG. *Matched molecular pair analysis of HLM stability for methylene substitutions or replacements.* MedChemComm. 2012;3:1518–1525. DOI 10.1039/C2MD20226C. fileciteturn0file1 | Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign. | abstract/figure examined | HLM_STAB_001, HLM_STAB_004, HLM_STAB_009, HLM_STAB_024, HLM_STAB_025, HLM_STAB_026, HLM_STAB_027, HLM_STAB_028, HLM_STAB_029, HLM_STAB_030, HLM_STAB_031, HLM_STAB_032, HLM_STAB_033, HLM_STAB_034, HLM_STAB_035, HLM_STAB_036, HLM_STAB_037, HLM_STAB_038, HLM_STAB_040, HLM_STAB_041, HLM_STAB_042, HLM_STAB_043, HLM_STAB_044, HLM_STAB_045, HLM_STAB_046, HLM_STAB_047, HLM_STAB_048, HLM_STAB_049, HLM_STAB_050, HLM_STAB_052, HLM_STAB_053, HLM_STAB_054, HLM_STAB_063, HLM_STAB_064, HLM_STAB_145, HLM_STAB_146 | Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims. |
| S04 | Lumley JA et al. *J Chem Inf Model.* 2020. DOI 10.1021/acs.jcim.0c00583. fileciteturn0file3 | Primary ADME matched-molecular-pair knowledge-base study; supports transformation-led HLM optimization and the context dependence of descriptor changes. | abstract/figure examined | HLM_STAB_001, HLM_STAB_003, HLM_STAB_004, HLM_STAB_008, HLM_STAB_009 | Database-level transformation evidence; no exact HLM result was independently verified for individual cards. |
| S05 | Kramer C et al. J Med Chem. 2018. DOI 10.1021/acs.jmedchem.7b00935. fileciteturn0file1 | primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships | full-text examined | HLM_STAB_001, HLM_STAB_008, HLM_STAB_013, HLM_STAB_018, HLM_STAB_045, HLM_STAB_046, HLM_STAB_125, HLM_STAB_143, HLM_STAB_144, HLM_STAB_145 | aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level |
| S06 | Landry ML et al. ACS Med Chem Lett. 2022. DOI: 10.1021/acsmedchemlett.2c00071 fileciteturn0file2 | Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign. | abstract/figure examined | HLM_STAB_006, HLM_STAB_096, HLM_STAB_097, HLM_STAB_098, HLM_STAB_099, HLM_STAB_100, HLM_STAB_101, HLM_STAB_103, HLM_STAB_104, HLM_STAB_105, HLM_STAB_106, HLM_STAB_107, HLM_STAB_108, HLM_STAB_109, HLM_STAB_110, HLM_STAB_111, HLM_STAB_112, HLM_STAB_114, HLM_STAB_115, HLM_STAB_116, HLM_STAB_117 | Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair. |
| S07 | Padilha EC et al. Front Pharmacol. 2019;10:234. DOI: 10.3389/fphar.2019.00234 fileciteturn0file2 | primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination | full-text examined | HLM_STAB_005, HLM_STAB_073, HLM_STAB_076, HLM_STAB_077, HLM_STAB_078, HLM_STAB_079, HLM_STAB_080, HLM_STAB_081, HLM_STAB_085, HLM_STAB_086, HLM_STAB_088, HLM_STAB_089, HLM_STAB_128, HLM_STAB_131, HLM_STAB_134, HLM_STAB_136, HLM_STAB_139 | mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source |
| S08 | Llona-Minguez S et al. Structure–metabolism relationship study of microsomal stability. 2017; PMCID PMC6072423. fileciteturn0file1 | primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching | abstract/figure examined | HLM_STAB_005, HLM_STAB_031, HLM_STAB_032, HLM_STAB_035, HLM_STAB_036, HLM_STAB_037, HLM_STAB_038, HLM_STAB_044, HLM_STAB_046, HLM_STAB_076, HLM_STAB_077, HLM_STAB_078, HLM_STAB_079, HLM_STAB_082, HLM_STAB_084, HLM_STAB_086, HLM_STAB_088, HLM_STAB_089 | abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support |
| S09 | Aprile S et al. In Vitro Metabolism Study of Combretastatin A-4 in Rat and Human Liver Microsomes. 2007; DOI not resolved. fileciteturn0file2 | primary HLM metabolism study; O-demethylation and aromatic hydroxylation identify ether/arene oxidative liabilities | abstract/figure examined | HLM_STAB_061, HLM_STAB_067, HLM_STAB_068, HLM_STAB_069, HLM_STAB_070 | mechanistic pathway evidence only; replacement operations extrapolated conservatively |
| S10 | Hill B, Crich D. *ACS Med Chem Lett.* 2022. DOI 10.1021/acsmedchemlett.1c00713. fileciteturn0file3 | Primary amine-isostere study; an N,N,O-trisubstituted hydroxylamine analogue showed increased oxidative stability in HLM relative to an amine comparator. | abstract/figure examined | HLM_STAB_004, HLM_STAB_076, HLM_STAB_077, HLM_STAB_078, HLM_STAB_079, HLM_STAB_080, HLM_STAB_081, HLM_STAB_090 | Exact support is strongest for the hydroxylamine edit; amide/carbamate/sulfonamide/deletion cards use the demonstrated amine-oxidation liability mechanistically. |
| S11 | Nguyen ST et al. Bioorg Med Chem. 2015;23:2024–2034; PMID 25818767; DOI needs verification. fileciteturn0file3 | Primary SAR study; morpholine was identified as a microsomal oxidation liability and 2,6-dimethylmorpholine markedly improved liver-microsome stability. | abstract/figure examined | HLM_STAB_004, HLM_STAB_079, HLM_STAB_080, HLM_STAB_081, HLM_STAB_086, HLM_STAB_087, HLM_STAB_088, HLM_STAB_094 | Exact positive evidence is for the dimethylmorpholine series; other alpha-branching/deactivation cards are family-level mechanistic extrapolations. |
| S12 | Arutyunova E et al. ACS Bio Med Chem Au. 2023. DOI: 10.1021/acsbiomedchemau.3c00039 fileciteturn0file2 | primary article; human microsomal oxidative metabolism; site-selective deuteration and lactam-ring homologation | abstract/figure examined | HLM_STAB_033, HLM_STAB_034, HLM_STAB_118 | HLM direction visible, but complete comparable assay conditions not independently verified; metabolic switching reported |
| S13 | Namjoshi OA et al. Bioorg Med Chem. 2013;21:93–101. DOI 10.1016/j.bmc.2012.10.057. fileciteturn0file2 | primary analogue study; HLM stability; amide and oxadiazole bioisosteres were more stable than the parent series member | abstract/figure examined | HLM_STAB_006, HLM_STAB_096, HLM_STAB_101, HLM_STAB_102 | abstract/figure only; exact oxadiazole regioisomer and full numerical assay details were not recovered; nonexact oxadiazole card is mechanistic-family support |
| S14 | Ong HW et al. More than an Amide Bioisostere: Discovery of a 1,2,4-Triazole Series. J Med Chem. 2024; PMCID PMC11284802; PMID 38959455. fileciteturn0file1 | primary analogue study; human and mouse microsomal plus hepatocyte stability; amide→1,2,4-triazole improved metabolic stability | abstract/figure examined | HLM_STAB_104, HLM_STAB_113 | abstract/figure only; exact comparison is amide→triazole; ester→triazole use is mechanistic extrapolation rather than an exact edit |
| S15 | Barnes-Seeman D et al. ACS Med Chem Lett. 2013;4:514-516. DOI: 10.1021/ml400045j fileciteturn0file2 | Primary medicinal-chemistry study; tert-butyl oxidation was mitigated by 1-(trifluoromethyl)cyclopropyl replacement, with improved in-vitro/in-vivo metabolic stability across examples. | abstract/figure examined | HLM_STAB_004, HLM_STAB_151 | Exact full HLM tables and assay conditions were not examined; evidence is not upgraded to direct_HLM. |
| S16 | Wang et al. ACS Med Chem Lett. 2022. DOI: 10.1021/acsmedchemlett.2c00312 fileciteturn0file2 | primary matched-pair study; HLM; saturated-carbon fluorination and cyclohexyl-to-all-cis-1,2,4,5-tetrafluorocyclohexyl replacement | abstract/figure examined | HLM_STAB_022, HLM_STAB_032 | context-dependent; fluorination can alter lipophilicity, conformation and permeability simultaneously |
| S17 | Staveness D et al. *Chem.* 2019;5:215–226. DOI 10.1016/j.chempr.2018.10.017. fileciteturn0file3 | Primary aniline-bioisostere study; 1-aminonorbornanes showed low oxidative processing in HLM/RLM and were proposed as aniline replacements. | abstract/figure examined | HLM_STAB_004, HLM_STAB_128, HLM_STAB_131, HLM_STAB_134, HLM_STAB_139, HLM_STAB_141 | Exact evidence is strongest for aminonorbornane replacement; deletion, masking, shielding, and aza-ring edits use the aniline-liability mechanism indirectly. |
| S18 | Denisenko A et al. Nat Chem. 2023. DOI: 10.1038/s41557-023-01222-0 fileciteturn0file2 | primary article; HLM examples; ortho-phenyl-to-2-oxabicyclo[2.1.1]hexane saturated bioisostere | abstract/figure examined | HLM_STAB_021 | effects compound-dependent; accessible results do not justify universal stability direction |
| S19 | Subbaiah MAM et al. J Med Chem. 2026. DOI: 10.1021/acs.jmedchem.5c03656 fileciteturn0file2 | Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series. | abstract/figure examined | HLM_STAB_008, HLM_STAB_009, HLM_STAB_020, HLM_STAB_021, HLM_STAB_023, HLM_STAB_041, HLM_STAB_047, HLM_STAB_048, HLM_STAB_052, HLM_STAB_149, HLM_STAB_150 | Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level. |
| S20 | “Solution-Phase Parallel Synthesis of Hsp90 Inhibitors.” 2009. DOI 10.1021/cc900056d. fileciteturn0file3 | Primary medicinal-chemistry study with HLM/hepatocyte profiling; saturated N-heterocycle size/basicity changes, including azetidine-containing analogues, altered metabolic stability. | abstract/figure examined | HLM_STAB_072, HLM_STAB_073, HLM_STAB_092, HLM_STAB_093 | Target-series evidence; ring expansion is not intrinsically favorable and is retained as high-risk exploratory editing. |
| S21 | Taft BR et al. Discovery and Preclinical Pharmacology of INE963. 2022; PMCID PMC9278664. fileciteturn0file1 | primary lead-optimization study; HLM stability reported at 0.5 and 6 μM; piperidine→pyrrolidine ring contraction in the optimized series | abstract/figure examined | HLM_STAB_092 | abstract/figure only; causal isolation of ring contraction from other series changes was not fully verified |
| S22 | Kirichok AA et al. Angew Chem Int Ed. 2023;62:e202311583. DOI: 10.1002/anie.202311583 fileciteturn0file2 | primary article; HLM model compounds; 2-azaspiro[3.3]heptane-to-1-azaspiro[3.3]heptane nitrogen-position isomerization | abstract/figure examined | HLM_STAB_091 | 1-aza improved versus 2-aza in the reported pair, while both were less stable than piperidine; strongly context-dependent |
| S23 | Baker JA et al. *ACS Med Chem Lett.* 2018. DOI 10.1021/acsmedchemlett.8b00259. fileciteturn0file3 | Primary microsomal-stability analysis demonstrating stereochemistry-dependent metabolic stability in matched stereochemical compounds. | abstract/figure examined | HLM_STAB_058 | Stereochemical effects are highly series- and enzyme-binding-dependent; inversion has no guaranteed favorable direction. |
| S24 | “Synthesis, Reactivity, Functionalization, and ADMET …” *J Am Chem Soc.* 2018. DOI 10.1021/jacs.8b03187. fileciteturn0file3 | Primary silicon medicinal-chemistry study including HLM stability of azasiline/silicon-containing analogues. | abstract/figure examined | HLM_STAB_152 | Narrow chemical class; carbon-to-silicon substitution can create new oxidation chemistry and is a special case. |
| S25 | Metabolism of sulfinpyrazone sulfide and sulfinpyrazone by human liver microsomes and cDNA-expressed CYPs; bibliography needs verification. fileciteturn0file3 | Primary HLM/recombinant-CYP metabolism study establishing microsomal thioether S-oxidation. | abstract/figure examined | HLM_STAB_004, HLM_STAB_119, HLM_STAB_120, HLM_STAB_121, HLM_STAB_122, HLM_STAB_123 | Supports the sulfur-oxidation liability mechanistically; individual replacement operations were not tested as matched pairs. |
| S26 | D'Erasmo MP et al. *J Med Chem.* 2024;67:18204–18220. DOI 10.1021/acs.jmedchem.4c01510. fileciteturn0file3 | Primary thioether-lipid medicinal-chemistry study; steric redesign around oxidizable sulfur-containing motifs supports alpha-site shielding. | abstract/figure examined | HLM_STAB_004, HLM_STAB_123 | Prodrug/lipid-like series; retained only as indirect mechanistic support transferable to ordinary small molecules with caution. |
| S27 | Elsheikh A et al. J Med Chem. 2026. DOI: 10.1021/acs.jmedchem.5c03424 fileciteturn0file2 | primary medicinal-chemistry article; oxidized sulfur analogues including sulfoxide and sulfone in metabolic-stability optimization | abstract/figure examined | HLM_STAB_119, HLM_STAB_120 | abstract/search-result evidence only; exact HLM matched-pair values not independently verified |
| S28 | *Physicochemical and in Vitro Parameters Relevant for Drug Discovery of S-Cyclopropyl Sulfilimines.* J Med Chem. 2025. DOI 10.1021/acs.jmedchem.4c02714. fileciteturn0file1 | primary analogue property study; HLM stability; S-cyclopropyl sulfilimines showed generally high HLM stability | abstract/figure examined | HLM_STAB_011, HLM_STAB_119, HLM_STAB_120, HLM_STAB_121, HLM_STAB_122, HLM_STAB_124 | abstract/figure only; sulfilimine is the directly bounded family; sulfone, sulfoxide, ether, and carbon-linker cards are mechanistic sulfur-oxidation extrapolations |
| S29 | Hainzl D et al. Mechanisms for selective toxicity of fipronil and its sulfone/desulfinyl products. 1998; DOI needs verification. fileciteturn0file2 | primary microsomal metabolism study; sulfur oxidation supports thioether oxidative-liability mechanism | abstract/figure examined | HLM_STAB_121, HLM_STAB_122 | non-drug insecticide context; mechanism support only |
| S30 | Zimmermann SC et al. Structure–Metabolism Relationships in Glucuronidation. 2014; DOI needs verification. fileciteturn0file3 | Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics. | abstract/figure examined | HLM_STAB_007, HLM_STAB_126, HLM_STAB_127, HLM_STAB_128, HLM_STAB_129, HLM_STAB_130, HLM_STAB_132, HLM_STAB_133, HLM_STAB_134, HLM_STAB_137, HLM_STAB_138 | Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays. |
| S31 | Ohwada J et al. Discovery and biological activity of the class I PI3K inhibitor CH5132799. 2011; DOI needs verification. fileciteturn0file2 | primary medicinal-chemistry article; phenol glucuronidation liability; phenol-to-aminopyrimidine redesign | abstract/figure examined | HLM_STAB_007, HLM_STAB_126, HLM_STAB_129, HLM_STAB_132, HLM_STAB_135, HLM_STAB_140 | conjugation relevance depends on microsomal cofactors/assay setup; exact support is strongest for the aminopyrimidine replacement |
| S32 | Late-Stage Conversion of a Metabolically Labile Aryl Methyl Ether to Fluoroalkyl Analogues. 2020; PMCID PMC7358012. fileciteturn0file1 | primary analogue chemistry/metabolism study; aryl OMe and phenol→fluoroalkoxy analogue family intended to address metabolic lability | abstract/figure examined | HLM_STAB_062, HLM_STAB_065, HLM_STAB_066, HLM_STAB_142 | abstract/figure only; exact HLM numerical comparisons were not fully recovered; bounded-family support only |
| S33 | Gioé-Gallo C et al. Conformational Restriction of Designer Drugs Reveals Structure–Metabolism Relationships. 2025; PMCID PMC12406204. fileciteturn0file1 | primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability | abstract/figure examined | HLM_STAB_009, HLM_STAB_039, HLM_STAB_041, HLM_STAB_042, HLM_STAB_043, HLM_STAB_047, HLM_STAB_048, HLM_STAB_051, HLM_STAB_053, HLM_STAB_055, HLM_STAB_056, HLM_STAB_057 | abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations |
| S34 | Hewlett E et al. *Med Chem Res.* 2020;29:962–978. DOI 10.1007/s00044-020-02537-0. fileciteturn0file3 | Primary HLM study; reducing a large saturated carbocycle from cyclododecyl toward smaller rings strongly increased +NADPH HLM half-life in the reported series, with no-NADPH controls supporting oxidative turnover. | abstract/figure examined | HLM_STAB_008, HLM_STAB_009, HLM_STAB_045, HLM_STAB_147, HLM_STAB_148 | Series-specific; ring contraction was favorable there, but the reverse ring-expansion card is retained only as a high-risk, site-dependent topology operation. |
| S35 | Ulenberg S et al. *PLoS One.* 2015. DOI 10.1371/journal.pone.0122772. fileciteturn0file3 | Primary HLM stability/modeling study of arylpiperazines linking structural/physicochemical features to microsomal stability. | abstract/figure examined | HLM_STAB_008, HLM_STAB_009 | Descriptor/conformation support only; does not prove any single edit will lower unbound intrinsic clearance. |
| S36 | Gan X et al. *J Labelled Comp Radiopharm.* 2019;62:202–208. DOI 10.1002/jlcr.3716. fileciteturn0file3 | Primary mouse, rat, and human microsome study of deuterated amlexanox; demonstrates that isotope blocking can fail because deuteration did not materially suppress CYP turnover. | abstract/figure examined | HLM_STAB_010, HLM_STAB_033, HLM_STAB_034 | Negative/context evidence rather than a universal benefit; metabolic switching and a non-rate-limiting C-H cleavage can nullify the isotope effect. |
| S37 | “Mono- and Difluorinated Saturated Heterocyclic Amines …” 2023. DOI 10.1002/chem.202301383. fileciteturn0file3 | Primary medicinal-chemistry study reporting pKa changes and improved intrinsic metabolic stability for many fluorinated saturated amines. | abstract/figure examined | HLM_STAB_031, HLM_STAB_032, HLM_STAB_083 | Strongest support is for fluorinated saturated amines; allylic and generic aliphatic fluorination remain context-dependent. |
| S38 | Primary pyrrolone antimalarial study. *J Med Chem.* 2013. DOI 10.1021/jm400009c. fileciteturn0file3 | Microsomal metabolite evidence includes O-demethylation and increased turnover when UDPGA was added, supporting O-alkyl ether and microsome-enabled conjugation liabilities. | abstract/figure examined | HLM_STAB_007, HLM_STAB_061, HLM_STAB_066, HLM_STAB_069, HLM_STAB_070 | Supports source-motif mechanisms, not the exact replacement targets; conjugation depends on supplied cofactors and assay format. |
| S39 | Hamaguchi W et al. MP-10 analogue optimization study. Chem Pharm Bull. 2014; DOI needs verification. fileciteturn0file1 | primary analogue study; mouse and human microsomal metabolic stability; phenoxymethyl→oxymethyl linker-order change improved stability | abstract/figure examined | HLM_STAB_019, HLM_STAB_071 | target-series evidence only; exact bibliography/DOI and complete assay conditions not independently verified |
| S40 | Aromatic–Amine Pendants Produce Highly Potent and Metabolically Improved Analogues. J Med Chem. 2020;63:1671 et seq.; bibliography needs verification. fileciteturn0file1 | primary analogue study; metabolic-stability ratios; acyclic/aromatic amine pendant→pyrrolidine or piperidine improved stability | abstract/figure examined | HLM_STAB_073, HLM_STAB_074, HLM_STAB_088 | abstract/figure only; exact HLM assay conditions and complete bibliography were not recovered |
| S41 | McGillan et al. Anti-Wolbachia pyrazolopyrimidine series. 2021; bibliography needs verification. fileciteturn0file2 | primary medicinal-chemistry result; human microsomal stability; linker mono-methylation | abstract/figure examined | HLM_STAB_038, HLM_STAB_059 | series-specific result; stability gain traded against potency; exact bibliography not independently verified |
| S42 | Primary isoxazole chiral-amide antimalarial series; bibliography needs verification. fileciteturn0file2 | primary medicinal-chemistry result; metabolic-stability metric; cyano substitution at metabolically exposed carbon | abstract/figure examined | HLM_STAB_060 | series-specific proxy; exact HLM assay details and bibliography not independently verified |
| S43 | Awalt JK et al. Eur J Med Chem. 2024;280:116921; DOI needs verification. fileciteturn0file1 | primary analogue study; HLM intrinsic clearance; branching and side-chain changes gave mixed effects, including improved isopropyl-containing analogues and a failed α-methyl edit | abstract/figure examined | HLM_STAB_035, HLM_STAB_036 | abstract/figure only; target-series specific and explicitly demonstrates nonmonotonic branching/methyl effects |
| S44 | Late-Stage Microsomal Oxidation Reduces Drug … 2018; bibliography needs verification. fileciteturn0file2 | primary medicinal-chemistry study; hydroxylated analogues, reduced lipophilicity and microsomal-clearance behavior | abstract/figure examined | HLM_STAB_143 | bounded physicochemical rationale only; hydroxyl installation can create phase-II or permeability liabilities |
| S45 | Methyl Effect on the Metabolism, Chemical Stability, and Related Properties of a Nitrogen Heterocycle Series; PMCID PMC9631887. fileciteturn0file1 | primary analogue study; microsomal metabolism; N-methylation at the heterocyclic nitrogen was protective in the reported series | abstract/figure examined | HLM_STAB_144 | abstract/figure only; narrow heterocycle series, so transferability is uncertain |
| S46 | Jiang J et al. Effect of N-methyl deuteration on metabolism and pharmacokinetics. 2016; DOI needs verification. fileciteturn0file1 | primary experimental study; HLM metabolism rates; N-CH3→N-CD3 reduced metabolism rates by 49.7% and 72.9% in reported comparisons | abstract/figure examined | HLM_STAB_010, HLM_STAB_033, HLM_STAB_034, HLM_STAB_095 | abstract/figure only; complete HLM assay conditions were not verified, so no direct_HLM designation |
| S47 | Aprile S et al. 1,2,4-Oxadiazole-Bearing Pyrazoles as Metabolically Stable Analogues. 2021; PMCID PMC8040252. fileciteturn0file1 | primary analogue study; microsomal metabolic stability; ester→1,2,4-oxadiazole replacement | abstract/figure examined | HLM_STAB_101 | abstract/figure only; full matched HLM values and conditions were not verified |
| S48 | Lang M et al. Synthesis and in Vitro Metabolic Stability of Sterically Shielded Antimycobacterial Analogues. ChemMedChem. 2024; DOI needs verification. fileciteturn0file3 | Primary microsomal-stability study supporting steric shielding of metabolically labile amide environments. | abstract/figure examined | HLM_STAB_004, HLM_STAB_107, HLM_STAB_108 | Proxy/series-specific evidence; direct comparable human-HLM parent/child values were not verified. |
| S49 | Jin et al. Fluorine-substituted NH2-biphenyl-diarylpyrimidines. Acta Pharm Sin B. 2023; DOI needs verification. fileciteturn0file2 | primary medicinal-chemistry article; HLM half-life; aryl fluorination-associated stability improvement | abstract/figure examined | HLM_STAB_012 | series-specific result; complete assay conditions and causal site assignment not independently verified |
| S50 | *Discovery of Novel, Potent Benzamide Inhibitors of 11β-HSD1.* J Med Chem. DOI 10.1021/jm800310g. fileciteturn0file1 | primary analogue study; HLM compound remaining; N-cyclopropyl analogue reported 81% remaining at 30 min | abstract/figure examined | HLM_STAB_075 | abstract/figure only; the exact parent comparator required for direct-HLM verification was not visible |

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
      "strategy_name": "Site-specific blocking of oxidative carbon soft spots",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "oxidative_carbon_soft_spot_blocking",
      "required_motif": [
        "localized carbon C-H microsomal soft spot"
      ],
      "edit_instruction": "Replace or sterically block the implicated oxidized C-H site with a defined local edit.",
      "property_liability_or_mechanism": [
        "CYP-mediated C-H oxidation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "oxidative metabolite mapping or SAR implicates a specific carbon site"
      ],
      "preserve_constraints": [
        "preserve attachment geometry and target contacts"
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
          "from": "aliphatic C-H soft spot",
          "to": "aliphatic C-D"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_003",
      "strategy_name": "Electronic deactivation of oxidation-prone aromatic motifs",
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
      "strategy_id": "HLM_STAB_004",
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
      "strategy_id": "HLM_STAB_005",
      "strategy_name": "Redesign heteroatom-adjacent oxidative liabilities",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "heteroatom-adjacent redesign",
      "required_motif": [
        "heteroatom motif susceptible to microsomal oxidation"
      ],
      "edit_instruction": "Apply one defined edit that removes, shields, electronically attenuates, or replaces the implicated heteroatom-adjacent liability.",
      "property_liability_or_mechanism": [
        "N-dealkylation, O-dealkylation, deamination, N-oxidation, or S-oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "heteroatom-centered metabolites implicate the motif"
      ],
      "preserve_constraints": [
        "preserve required charge state and hydrogen-bond geometry"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "N-ethyl amine",
          "to": "N-isopropyl amine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_006",
      "strategy_name": "Replace or shield hydrolysis-prone acyl motifs",
      "strategy_tier": "core",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "hydrolysis-liability redesign",
      "required_motif": [
        "acyl motif implicated in microsomal parent loss"
      ],
      "edit_instruction": "Replace the labile acyl motif with one defined resistant isostere or shield the cleaved bond.",
      "property_liability_or_mechanism": [
        "microsomal esterase or amidase hydrolysis"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "cofactor-independent parent loss or hydrolysis products implicate the motif"
      ],
      "preserve_constraints": [
        "preserve required donor-acceptor geometry"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "hydrolysis-prone ester",
          "to": "amide"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_007",
      "strategy_name": "Conditional removal or masking of conjugation sites",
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
      "strategy_id": "HLM_STAB_008",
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
      "strategy_id": "HLM_STAB_009",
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
      "strategy_id": "HLM_STAB_010",
      "strategy_name": "Kinetic-isotope blocking of rate-limiting C-H oxidation",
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
      "strategy_id": "HLM_STAB_011",
      "strategy_name": "Replace an oxidation-prone thioether with a bounded stable surrogate",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "sulfur functional-group replacement",
      "required_motif": [
        "thioether R-S-R'"
      ],
      "edit_instruction": "Replace the thioether with a less oxidation-prone, vector-compatible sulfur or non-sulfur linkage.",
      "property_liability_or_mechanism": [
        "S-oxidation to sulfoxide or sulfone"
      ],
      "allowed_modification_scope": [
        "linker",
        "non-core_substituent"
      ],
      "applicable_when": [
        "sulfur oxidation is plausible or observed and sulfur is not essential for target recognition"
      ],
      "preserve_constraints": [
        "preserve attachment identities and local geometry"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "polarity_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-S-R'",
          "to": "R-O-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_012",
      "strategy_name": "Aryl soft-spot fluorination",
      "strategy_tier": "core",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "H-to-F substitution",
      "required_motif": [
        "oxidation-prone aryl C-H"
      ],
      "edit_instruction": "oxidation-prone aryl C-H -> aryl C-F.",
      "property_liability_or_mechanism": [
        "aromatic_CYP_oxidation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the mapped aryl carbon is an oxidative soft spot"
      ],
      "preserve_constraints": [
        "preserve ring attachments and pharmacophore geometry"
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
          "from": "oxidation-prone aryl C-H",
          "to": "aryl C-F"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_013",
      "strategy_name": "Terminal phenyl para-soft-spot chlorination",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "H-to-Cl substitution",
      "required_motif": [
        "terminal phenyl para-C-H"
      ],
      "edit_instruction": "Replace the terminal phenyl para hydrogen with chlorine.",
      "property_liability_or_mechanism": [
        "aromatic oxidation at an accessible terminal phenyl position"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the para position is nonessential for target binding and is oxidation-prone"
      ],
      "preserve_constraints": [
        "preserve phenyl attachment and substitution topology"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "potency_loss"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "p-H-C6H4-R",
          "to": "p-Cl-C6H4-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_014",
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
      "strategy_id": "HLM_STAB_015",
      "strategy_name": "Phenyl ortho-CH to 2-pyridyl N replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring-atom replacement",
      "required_motif": [
        "phenyl ortho-CH corresponding to the intended ring-N position"
      ],
      "edit_instruction": "Replace the selected ortho phenyl CH with pyridyl nitrogen while retaining external attachments.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and excessive aromatic lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the ortho carbon can tolerate loss of C-H and altered ring electronics"
      ],
      "preserve_constraints": [
        "preserve attachment identities and relative exit vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "2-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_016",
      "strategy_name": "Phenyl meta-CH to 3-pyridyl N replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring-atom replacement",
      "required_motif": [
        "phenyl meta-CH corresponding to the intended ring-N position"
      ],
      "edit_instruction": "Replace the selected meta phenyl CH with pyridyl nitrogen while retaining external attachments.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and excessive aromatic lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the meta carbon can tolerate altered ring electronics"
      ],
      "preserve_constraints": [
        "preserve attachment identities and relative exit vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "3-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_017",
      "strategy_name": "Phenyl para-CH to 4-pyridyl N replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring-atom replacement",
      "required_motif": [
        "phenyl para-CH corresponding to the intended ring-N position"
      ],
      "edit_instruction": "Replace the selected para phenyl CH with pyridyl nitrogen while retaining external attachments.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and excessive aromatic lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the para carbon can tolerate altered ring electronics"
      ],
      "preserve_constraints": [
        "preserve attachment identities and relative exit vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "4-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_018",
      "strategy_name": "Phenyl-to-pyrimidinyl replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "heteroaryl replacement",
      "required_motif": [
        "electron-rich phenyl with replaceable ring carbons"
      ],
      "edit_instruction": "Replace the phenyl ring with a pyrimidinyl ring while matching the required attachment vectors.",
      "property_liability_or_mechanism": [
        "aromatic oxidation and lipophilic CYP recognition"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "target binding tolerates a more electron-poor diazine ring"
      ],
      "preserve_constraints": [
        "preserve attachment identities and relative exit vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "disubstituted phenyl",
          "to": "vector-matched pyrimidinyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_019",
      "strategy_name": "Phenyl-to-thiophene replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "phenyl-to-thiophene replacement",
      "required_motif": [
        "phenyl ring"
      ],
      "edit_instruction": "phenyl ring -> thiophene ring.",
      "property_liability_or_mechanism": [
        "series_specific_aromatic_metabolism"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "thiophene preserves the required phenyl attachment vectors in the series"
      ],
      "preserve_constraints": [
        "preserve attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "reactive_metabolite_risk",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl",
          "to": "thiophene"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_020",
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
      "strategy_id": "HLM_STAB_021",
      "strategy_name": "Ortho-phenyl-to-2-oxabicyclo[2.1.1]hexane replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "saturated O-bridged ring replacement",
      "required_motif": [
        "ortho-disubstituted phenyl ring"
      ],
      "edit_instruction": "ortho-disubstituted phenyl ring -> 2-oxabicyclo[2.1.1]hexane ring surrogate.",
      "property_liability_or_mechanism": [
        "aromatic_oxidation_and_lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the saturated surrogate reproduces the required ortho exit-vector relationship"
      ],
      "preserve_constraints": [
        "preserve attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "ortho-disubstituted phenyl",
          "to": "2-oxabicyclo[2.1.1]hexane surrogate"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_022",
      "strategy_name": "Cyclohexyl-to-all-cis-tetrafluorocyclohexyl replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "ring fluorination pattern replacement",
      "required_motif": [
        "cyclohexyl substituent"
      ],
      "edit_instruction": "cyclohexyl substituent -> all-cis-1,2,4,5-tetrafluorocyclohexyl substituent.",
      "property_liability_or_mechanism": [
        "cyclohexyl_C_H_oxidation_and_lipophilicity"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the fluorinated ring preserves the required cyclohexyl-like vector and shape"
      ],
      "preserve_constraints": [
        "preserve ring attachment identity and specified relative stereochemistry"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_change"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "cyclohexyl",
          "to": "all-cis-1,2,4,5-tetrafluorocyclohexyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_023",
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
      "strategy_id": "HLM_STAB_024",
      "strategy_name": "Benzylic CH2 to CF2 replacement",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "geminal fluorination",
      "required_motif": [
        "benzylic -CH2- with two retained attachments"
      ],
      "edit_instruction": "Replace the benzylic CH2 with CF2 without moving either attachment.",
      "property_liability_or_mechanism": [
        "benzylic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the benzylic hydrogens are plausible oxidation soft spots and increased fluorination is tolerated"
      ],
      "preserve_constraints": [
        "preserve both attachment identities and local vector geometry"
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
          "from": "Ar-CH2-R",
          "to": "Ar-CF2-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_025",
      "strategy_name": "Benzylic CH2 to CMe2 replacement",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "geminal substitution",
      "required_motif": [
        "benzylic -CH2- with two retained attachments"
      ],
      "edit_instruction": "Replace the benzylic CH2 with C(CH3)2 while retaining both original attachments.",
      "property_liability_or_mechanism": [
        "benzylic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "steric expansion is tolerated around the benzylic center"
      ],
      "preserve_constraints": [
        "preserve both attachment identities and principal exit vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "lipophilicity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-CH2-R",
          "to": "Ar-C(CH3)2-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_026",
      "strategy_name": "Benzylic CH2 to carbonyl replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "oxidation-state editing",
      "required_motif": [
        "benzylic -CH2- linker"
      ],
      "edit_instruction": "Replace the benzylic CH2 with C(=O) while retaining its two attachments.",
      "property_liability_or_mechanism": [
        "benzylic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the binding site tolerates a planar polar carbonyl at the linker position"
      ],
      "preserve_constraints": [
        "preserve attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "carbonyl_reduction_risk"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-CH2-R",
          "to": "Ar-C(=O)-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_027",
      "strategy_name": "Benzylic CH2 to oxygen replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "atom replacement",
      "required_motif": [
        "benzylic -CH2- linker"
      ],
      "edit_instruction": "Replace the benzylic methylene carbon with oxygen while retaining both attachments.",
      "property_liability_or_mechanism": [
        "benzylic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "ether formation preserves required spacing and does not create a dominant O-dealkylation liability"
      ],
      "preserve_constraints": [
        "preserve attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "O_dealkylation_risk",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-CH2-R",
          "to": "Ar-O-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_028",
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
      "strategy_id": "HLM_STAB_029",
      "strategy_name": "Benzylic methylene linker to cyclopropyl linker",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring replacement",
      "required_motif": [
        "1,1-disubstituted benzylic methylene linker"
      ],
      "edit_instruction": "Replace the liability-bearing methylene center with a 1,1-disubstituted cyclopropyl linker.",
      "property_liability_or_mechanism": [
        "benzylic C-H oxidation and conformational accessibility"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "additional ring carbons and altered vectors are tolerated"
      ],
      "preserve_constraints": [
        "preserve the identities of the two principal attachments"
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
          "from": "Ar-CH2-R",
          "to": "Ar-C1(R)CC1"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_030",
      "strategy_name": "Delete a benzylic methylene center",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "benzylic-center deletion",
      "required_motif": [
        "dispensable Ar-CH2-R linkage"
      ],
      "edit_instruction": "Delete the benzylic CH2 and connect its two neighboring fragments directly.",
      "property_liability_or_mechanism": [
        "benzylic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "one-carbon shortening preserves the pharmacophore and does not create steric clash"
      ],
      "preserve_constraints": [
        "preserve the identities of both neighboring fragments"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "conformational_shift"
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
      "strategy_id": "HLM_STAB_031",
      "strategy_name": "Allylic C-H to C-F substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "H-to-F substitution",
      "required_motif": [
        "allylic C-H at a mapped soft spot"
      ],
      "edit_instruction": "Replace the liability-bearing allylic hydrogen with fluorine.",
      "property_liability_or_mechanism": [
        "allylic oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the allylic carbon is a plausible dominant oxidation site"
      ],
      "preserve_constraints": [
        "preserve alkene geometry and attachment topology"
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
          "from": "R-CH=CH-CH2-R'",
          "to": "R-CH=CH-CHF-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_032",
      "strategy_name": "Aliphatic C-H to C-F substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "H-to-F substitution",
      "required_motif": [
        "aliphatic C-H at a mapped oxidation soft spot"
      ],
      "edit_instruction": "Replace one liability-bearing aliphatic hydrogen with fluorine.",
      "property_liability_or_mechanism": [
        "aliphatic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the selected carbon is the dominant or strongly plausible oxidative soft spot"
      ],
      "preserve_constraints": [
        "preserve stereochemistry when required"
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
          "from": "R-CH2-R'",
          "to": "R-CHF-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_033",
      "strategy_name": "Allylic C-H to C-D substitution",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "isotope substitution",
      "required_motif": [
        "allylic C-H at a mapped oxidation soft spot"
      ],
      "edit_instruction": "Replace the rate-limiting allylic hydrogen with deuterium.",
      "property_liability_or_mechanism": [
        "hydrogen-abstraction-limited allylic oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "C-H cleavage is substantially rate-limiting for the dominant pathway"
      ],
      "preserve_constraints": [
        "preserve connectivity and stereochemistry"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "metabolic_switching",
        "synthetic_complexity_increase"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH=CH-CH2-R'",
          "to": "R-CH=CH-CHD-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_034",
      "strategy_name": "Aliphatic C-H to C-D substitution",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "isotope substitution",
      "required_motif": [
        "aliphatic C-H at a mapped oxidation soft spot"
      ],
      "edit_instruction": "Replace the relevant aliphatic hydrogen with deuterium.",
      "property_liability_or_mechanism": [
        "hydrogen-abstraction-limited aliphatic oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "C-H cleavage is substantially rate-limiting"
      ],
      "preserve_constraints": [
        "preserve connectivity and stereochemistry"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "metabolic_switching",
        "synthetic_complexity_increase"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-R'",
          "to": "R-CHD-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_035",
      "strategy_name": "Allylic n-propyl to allylic isopropyl branching",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "skeletal branching",
      "required_motif": [
        "linear allylic n-propyl tail"
      ],
      "edit_instruction": "Rearrange the three-carbon tail from n-propyl to isopropyl at the same attachment.",
      "property_liability_or_mechanism": [
        "allylic or nearby aliphatic oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "branching sterically shields the mapped site without increasing productive CYP binding"
      ],
      "preserve_constraints": [
        "preserve total carbon count and attachment identity"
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
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "X-CH2-CH2-CH3",
          "to": "X-CH(CH3)2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_036",
      "strategy_name": "n-Propyl to isopropyl branching",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "skeletal branching",
      "required_motif": [
        "n-propyl side chain"
      ],
      "edit_instruction": "Convert n-propyl to isopropyl without changing carbon count.",
      "property_liability_or_mechanism": [
        "aliphatic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "branching shields the relevant site and does not simply create a new preferred oxidation site"
      ],
      "preserve_constraints": [
        "preserve attachment identity and carbon count"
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
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "X-CH2CH2CH3",
          "to": "X-CH(CH3)2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_037",
      "strategy_name": "Allylic CH2 to CHMe substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "mono-methyl substitution",
      "required_motif": [
        "allylic -CH2- at a mapped soft spot"
      ],
      "edit_instruction": "Install one methyl group on the liability-bearing allylic methylene.",
      "property_liability_or_mechanism": [
        "allylic oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "local steric shielding is tolerated and the new methyl does not become a preferred soft spot"
      ],
      "preserve_constraints": [
        "preserve original attachment topology"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "metabolic_switching"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH=CH-CH2-R'",
          "to": "R-CH=CH-CH(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_038",
      "strategy_name": "Aliphatic CH2 to CHMe substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "mono-methyl substitution",
      "required_motif": [
        "aliphatic -CH2- at a mapped soft spot"
      ],
      "edit_instruction": "Install one methyl substituent on the liability-bearing aliphatic methylene.",
      "property_liability_or_mechanism": [
        "aliphatic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "local steric shielding is tolerated"
      ],
      "preserve_constraints": [
        "preserve original attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "metabolic_switching"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-R'",
          "to": "R-CH(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_039",
      "strategy_name": "Cyclize a pentenyl allylic side chain",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring closure",
      "required_motif": [
        "pent-4-en-1-yl side chain compatible with ring closure"
      ],
      "edit_instruction": "Convert the acyclic allylic chain to a cyclopentenyl side chain at the same molecular attachment.",
      "property_liability_or_mechanism": [
        "allylic oxidation and flexibility-enabled metabolic binding"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "ring closure retains the pharmacophore orientation"
      ],
      "preserve_constraints": [
        "preserve the attachment identity and intended alkene relationship"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "pent-4-en-1-yl",
          "to": "cyclopent-2-en-1-yl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_040",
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
      "strategy_id": "HLM_STAB_041",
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
      "strategy_id": "HLM_STAB_042",
      "strategy_name": "n-Butyl to cyclobutyl cyclization",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring closure",
      "required_motif": [
        "n-butyl side chain"
      ],
      "edit_instruction": "Replace the n-butyl side chain with cyclobutyl at the same attachment.",
      "property_liability_or_mechanism": [
        "aliphatic oxidation and flexibility-enabled metabolic recognition"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the target tolerates the compact ring geometry"
      ],
      "preserve_constraints": [
        "preserve molecular attachment identity"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "ring_strain"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "n-butyl",
          "to": "cyclobutyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_043",
      "strategy_name": "n-Pentyl to cyclopentyl side-chain cyclization",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "cyclization",
      "required_motif": [
        "n-pentyl side chain"
      ],
      "edit_instruction": "Replace n-pentyl with cyclopentyl at the same attachment.",
      "property_liability_or_mechanism": [
        "flexibility-enabled metabolic binding and distributed aliphatic oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "a compact five-membered ring preserves the required hydrophobic volume"
      ],
      "preserve_constraints": [
        "preserve attachment identity"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "lipophilicity_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "n-pentyl",
          "to": "cyclopentyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_044",
      "strategy_name": "Allylic side-chain one-carbon shortening",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbon deletion",
      "required_motif": [
        "dispensable allylic -CH2- spacer"
      ],
      "edit_instruction": "Delete the liability-bearing allylic methylene and join its neighboring fragments.",
      "property_liability_or_mechanism": [
        "allylic C-H oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only",
        "linker"
      ],
      "applicable_when": [
        "one-carbon shortening preserves target-binding geometry"
      ],
      "preserve_constraints": [
        "preserve neighboring fragment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "geometry_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A-CH2-B",
          "to": "A-B"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_045",
      "strategy_name": "Terminal aliphatic side-chain one-carbon shortening",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "chain shortening",
      "required_motif": [
        "nonessential terminal flexible alkyl side chain"
      ],
      "edit_instruction": "Remove one terminal carbon while keeping the same scaffold attachment.",
      "property_liability_or_mechanism": [
        "nonessential oxidizable carbon surface and flexibility"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the terminal carbon is dispensable for potency and contributes to metabolic exposure"
      ],
      "preserve_constraints": [
        "preserve the side-chain attachment identity"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "reduce_CYP_binding_lipophilicity"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "X-CH2-CH2-CH3",
          "to": "X-CH2-CH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_046",
      "strategy_name": "Delete one nonterminal aliphatic methylene",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker shortening",
      "required_motif": [
        "nonessential aliphatic methylene joining two retained fragments"
      ],
      "edit_instruction": "Delete the selected methylene and connect its two neighboring fragments directly.",
      "property_liability_or_mechanism": [
        "oxidizable methylene surface and flexibility-enabled productive binding"
      ],
      "allowed_modification_scope": [
        "side_chain_only",
        "linker"
      ],
      "applicable_when": [
        "the selected methylene is not required for pharmacophore spacing and is a mapped or exposure-driving soft spot"
      ],
      "preserve_constraints": [
        "the two neighboring fragment identities and their intended relative vectors"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "geometry_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A-CH2-B",
          "to": "A-B"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_047",
      "strategy_name": "Side-chain single bond to double bond editing",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bond-order editing",
      "required_motif": [
        "flexible side-chain C-C single bond with removable hydrogens"
      ],
      "edit_instruction": "Convert the selected C-C single bond to C=C while keeping the same endpoints.",
      "property_liability_or_mechanism": [
        "flexibility-enabled metabolic recognition"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "alkene geometry can be selected without disrupting target binding"
      ],
      "preserve_constraints": [
        "preserve endpoint identities and choose the required E/Z geometry"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "alkene_oxidation_risk",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A-CH2-CH2-B",
          "to": "A-CH=CH-B"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_048",
      "strategy_name": "Linker ethylene to alkene editing",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bond-order editing",
      "required_motif": [
        "A-CH2-CH2-B flexible linker"
      ],
      "edit_instruction": "Convert A-CH2-CH2-B to A-CH=CH-B.",
      "property_liability_or_mechanism": [
        "linker flexibility and aliphatic oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the required endpoint geometry can be maintained by an alkene"
      ],
      "preserve_constraints": [
        "preserve A and B identities and define alkene stereochemistry"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "alkene_oxidation_risk",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A-CH2-CH2-B",
          "to": "A-CH=CH-B"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_049",
      "strategy_name": "Side-chain alkyne installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "side-chain alkyne installation",
      "required_motif": [
        "flexible side-chain C-C single bond"
      ],
      "edit_instruction": "flexible side-chain C-C single bond -> C≡C bond at the same mapped atoms.",
      "property_liability_or_mechanism": [
        "conformational_flexibility_and_soft_spot_exposure"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "linearized geometry is compatible with target binding"
      ],
      "preserve_constraints": [
        "preserve both mapped atoms and their external attachment identities"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "reactive_metabolism_risk"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "side-chain C-C",
          "to": "side-chain C≡C"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_050",
      "strategy_name": "Linker alkyne installation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker alkyne installation",
      "required_motif": [
        "flexible linker C-C single bond"
      ],
      "edit_instruction": "flexible linker C-C single bond -> C≡C linker at the same mapped atoms.",
      "property_liability_or_mechanism": [
        "productive_CYP_binding_and_flexibility"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "linear alkyne geometry preserves the required terminal vectors"
      ],
      "preserve_constraints": [
        "preserve both mapped atoms and their external attachment identities"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "reactive_metabolism_risk"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "linker C-C",
          "to": "linker C≡C"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_051",
      "strategy_name": "Flexible four-carbon linker to 1,4-disubstituted cyclobutane",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "cyclization",
      "required_motif": [
        "A-(CH2)4-B flexible linker"
      ],
      "edit_instruction": "Cyclize the linker into a 1,4-disubstituted cyclobutane retaining A and B exits.",
      "property_liability_or_mechanism": [
        "flexibility-enabled productive metabolic binding"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the target-bound A/B vector relationship is compatible with the cyclic linker"
      ],
      "preserve_constraints": [
        "preserve A and B attachment identities and intended relative vectors"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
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
          "from": "A-(CH2)4-B",
          "to": "A-(1,4-cyclobutyl)-B"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_052",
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
      "strategy_id": "HLM_STAB_053",
      "strategy_name": "Ethylene linker to cyclopropyl linker",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "conformational restriction",
      "required_motif": [
        "flexible A-CH2-CH2-B linker"
      ],
      "edit_instruction": "Replace the ethylene linker with an A/B-disubstituted cyclopropyl linker.",
      "property_liability_or_mechanism": [
        "flexibility-enabled metabolic binding and linker oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the appropriate cyclopropane substitution pattern reproduces the required A/B vectors"
      ],
      "preserve_constraints": [
        "preserve A and B identities and relative vectors"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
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
          "from": "A-CH2-CH2-B",
          "to": "A-cyclopropyl-B"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_054",
      "strategy_name": "Phenyl-ethyl side-chain fusion to indane",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "side-chain ring fusion",
      "required_motif": [
        "ring-adjacent flexible side chain"
      ],
      "edit_instruction": "ring-adjacent flexible side chain -> indane-like fused carbocycle preserving mapped attachments.",
      "property_liability_or_mechanism": [
        "flexibility_and_soft_spot_exposure"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "fusion can capture the bioactive vector geometry"
      ],
      "preserve_constraints": [
        "preserve mapped attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "phenyl-ethyl tether",
          "to": "indane-like fused analogue"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_055",
      "strategy_name": "Phenyl-cyclohexyl unit to tetralin ring fusion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring fusion",
      "required_motif": [
        "phenyl-cyclohexyl unit joined by a rotatable bond"
      ],
      "edit_instruction": "Fuse the phenyl and cyclohexyl elements into a tetralin topology with matched external exits.",
      "property_liability_or_mechanism": [
        "flexibility-enabled productive metabolic binding"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "fusion preserves the pharmacophore's external vectors"
      ],
      "preserve_constraints": [
        "preserve external attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "phenyl-cyclohexyl",
          "to": "tetralin"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_056",
      "strategy_name": "Biphenyl to naphthalene ring fusion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ring fusion",
      "required_motif": [
        "biphenyl unit with compatible external substitutions"
      ],
      "edit_instruction": "Replace biphenyl with a naphthalene analogue that retains the relevant external attachment vectors.",
      "property_liability_or_mechanism": [
        "rotatable biaryl conformations enabling productive metabolic binding"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "fusion can maintain target-contact geometry"
      ],
      "preserve_constraints": [
        "preserve external attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "biphenyl",
          "to": "vector-matched naphthalene"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_057",
      "strategy_name": "Install an ortho,ortho'-methylene bridge across a biaryl",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bridge installation",
      "required_motif": [
        "ortho-accessible biaryl with compatible external substituents"
      ],
      "edit_instruction": "Install a methylene bridge between the two selected ortho positions to restrict biaryl rotation.",
      "property_liability_or_mechanism": [
        "rotational flexibility enabling productive metabolic binding"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the bridged conformation approximates the target-bound biaryl geometry"
      ],
      "preserve_constraints": [
        "preserve external attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "ortho-accessible biaryl",
          "to": "ortho,ortho'-methylene-bridged biaryl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_058",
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
      "strategy_id": "HLM_STAB_059",
      "strategy_name": "Linker mono-methylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "linker mono-methylation",
      "required_motif": [
        "metabolically exposed linker CH2"
      ],
      "edit_instruction": "metabolically exposed linker CH2 -> linker CH(CH3).",
      "property_liability_or_mechanism": [
        "linker_C_H_oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the mapped linker carbon is a soft spot and added steric volume is tolerated"
      ],
      "preserve_constraints": [
        "preserve linker attachments and required stereochemistry"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "lipophilicity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "linker CH2",
          "to": "linker CH(CH3)"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_060",
      "strategy_name": "Soft-spot cyano substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "soft-spot cyano substitution",
      "required_motif": [
        "metabolically exposed methine C-H"
      ],
      "edit_instruction": "metabolically exposed methine C-H -> same carbon bearing a cyano substituent.",
      "property_liability_or_mechanism": [
        "carbon_C_H_oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the mapped methine tolerates CN substitution without disrupting binding"
      ],
      "preserve_constraints": [
        "preserve existing carbon attachments and stereochemical requirements"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "polarity_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R2CH",
          "to": "R2C(CN)"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_061",
      "strategy_name": "Aryl ether oxygen-to-methylene replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ether-to-carbon-linker replacement",
      "required_motif": [
        "O-alkyl ether R-O-CH2-R'"
      ],
      "edit_instruction": "O-alkyl ether R-O-CH2-R' -> carbon-linked R-CH2-CH2-R' analogue.",
      "property_liability_or_mechanism": [
        "O_dealkylation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "O-dealkylation implicates the ether and the oxygen is not pharmacophorically essential"
      ],
      "preserve_constraints": [
        "preserve mapped terminal attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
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
          "from": "R-O-CH2-R'",
          "to": "R-CH2-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_062",
      "strategy_name": "Aryl ether oxygen deletion",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ether-oxygen deletion",
      "required_motif": [
        "Ar-O-CH2-R ether"
      ],
      "edit_instruction": "Delete the ether oxygen to give the corresponding Ar-CH2-R carbon-linked analogue.",
      "property_liability_or_mechanism": [
        "O-dealkylation and ether-adjacent oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only",
        "linker"
      ],
      "applicable_when": [
        "the ether oxygen is not required as a target-binding acceptor"
      ],
      "preserve_constraints": [
        "preserve aryl and side-chain attachment identities"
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
          "from": "Ar-O-CH2-R",
          "to": "Ar-CH2-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_063",
      "strategy_name": "Aliphatic ether oxygen deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "heteroatom deletion",
      "required_motif": [
        "A-CH2-O-CH2-B aliphatic ether segment"
      ],
      "edit_instruction": "Delete the ether oxygen and connect the two carbon flanks through a direct C-C bond.",
      "property_liability_or_mechanism": [
        "O-dealkylation or oxygen-adjacent oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only",
        "linker"
      ],
      "applicable_when": [
        "the ether oxygen is not an essential hydrogen-bond acceptor and the one-atom-shorter carbon linkage preserves the required vectors"
      ],
      "preserve_constraints": [
        "A and B attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A-CH2-O-CH2-B",
          "to": "A-CH2-CH2-B"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_064",
      "strategy_name": "Internal linker oxygen-to-methylene replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker atom replacement",
      "required_motif": [
        "A-CH2-O-CH2-B linker"
      ],
      "edit_instruction": "Replace the linker oxygen with CH2 to give A-CH2-CH2-CH2-B or the vector-equivalent local carbon linker.",
      "property_liability_or_mechanism": [
        "O-dealkylation and oxygen-adjacent oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the ether oxygen is not an essential pharmacophore acceptor"
      ],
      "preserve_constraints": [
        "preserve A and B attachment identities and approximate relative vectors"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "aliphatic_oxidation_risk"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A-CH2-O-CH2-B",
          "to": "A-CH2-CH2-CH2-B"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_065",
      "strategy_name": "Aryl methyl ether to difluoromethyl ether",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "methyl-to-difluoromethyl ether replacement",
      "required_motif": [
        "Ar-O-CH3"
      ],
      "edit_instruction": "Replace the O-methyl group with O-CHF2.",
      "property_liability_or_mechanism": [
        "O-dealkylation requiring alpha C-H oxidation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the aryl ether is a plausible dealkylation soft spot"
      ],
      "preserve_constraints": [
        "preserve the aryl-oxygen bond and attachment position"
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
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-O-CH3",
          "to": "Ar-O-CHF2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_066",
      "strategy_name": "Aryl methyl ether to trifluoromethyl ether",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "methyl-to-trifluoromethyl ether replacement",
      "required_motif": [
        "Ar-O-CH3"
      ],
      "edit_instruction": "Replace the O-methyl group with O-CF3.",
      "property_liability_or_mechanism": [
        "O-dealkylation requiring alpha C-H oxidation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the ether is a dealkylation liability and the larger electron-withdrawing group is tolerated"
      ],
      "preserve_constraints": [
        "preserve aryl-oxygen attachment"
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
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-O-CH3",
          "to": "Ar-O-CF3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_067",
      "strategy_name": "Alpha-difluoro ether replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alpha-difluoro ether replacement",
      "required_motif": [
        "O-alkyl ether R-O-CH2-R'"
      ],
      "edit_instruction": "O-alkyl ether R-O-CH2-R' -> fluoroalkyl ether R-O-CF2-R'.",
      "property_liability_or_mechanism": [
        "O_dealkylation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "alpha-C-H oxidation initiates O-dealkylation"
      ],
      "preserve_constraints": [
        "preserve ether oxygen and terminal attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_switching"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-O-CH2-R'",
          "to": "R-O-CF2-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_068",
      "strategy_name": "O-Alkyl-to-O-cyclopropyl ether replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "cycloalkyl-ether replacement",
      "required_motif": [
        "O-alkyl ether with an oxidizable alpha carbon and a single distal alkyl attachment"
      ],
      "edit_instruction": "Replace the selected O-alkyl substituent with O-cyclopropyl at the same oxygen atom.",
      "property_liability_or_mechanism": [
        "O_dealkylation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "cyclopropyl preserves the required hydrophobic vector and does not introduce a worse ring soft spot"
      ],
      "preserve_constraints": [
        "scaffold-oxygen attachment identity"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-O-CH2CH3",
          "to": "R-O-cyclopropyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_069",
      "strategy_name": "Ether-to-carbamate replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ether-to-carbamate replacement",
      "required_motif": [
        "O-alkyl ether R-O-alkyl"
      ],
      "edit_instruction": "O-alkyl ether R-O-alkyl -> O-carbamate R-O-C(O)-NR'.",
      "property_liability_or_mechanism": [
        "O_dealkylation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "added carbonyl polarity and altered electronics are compatible with permeability"
      ],
      "preserve_constraints": [
        "preserve O-side attachment identity"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "hydrolysis_risk"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-O-alkyl",
          "to": "R-O-C(O)-NR'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_070",
      "strategy_name": "Alkyl-to-heteroaryl ether replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alkyl-to-heteroaryl ether replacement",
      "required_motif": [
        "O-alkyl ether R-O-alkyl"
      ],
      "edit_instruction": "O-alkyl ether R-O-alkyl -> heteroaryl ether R-O-pyridyl.",
      "property_liability_or_mechanism": [
        "O_dealkylation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the alkyl side of the ether is replaceable by a vector-matched aromatic group"
      ],
      "preserve_constraints": [
        "preserve O attachment and required exit vector"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "aromaticity_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "R-O-alkyl",
          "to": "R-O-pyridyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_071",
      "strategy_name": "Ether-linker direction reversal",
      "strategy_tier": "exploratory",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "ether-linker direction reversal",
      "required_motif": [
        "phenoxymethyl linker"
      ],
      "edit_instruction": "phenoxymethyl linker -> oxymethylphenyl linker.",
      "property_liability_or_mechanism": [
        "O_dealkylation_and_benzylic_oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "reversing the ether orientation preserves the two pharmacophore attachment vectors"
      ],
      "preserve_constraints": [
        "preserve attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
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
          "from": "Ar-O-CH2-R",
          "to": "Ar-CH2-O-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_072",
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
      "strategy_id": "HLM_STAB_073",
      "strategy_name": "Acyclic N-alkyl amine to pyrrolidine cyclization",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "cyclization",
      "required_motif": [
        "acyclic N-alkyl amine whose substituent topology can be closed into pyrrolidine"
      ],
      "edit_instruction": "Cyclize the acyclic amine into an N-substituted pyrrolidine while retaining the required N attachment.",
      "property_liability_or_mechanism": [
        "N-dealkylation and amine-adjacent oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the target tolerates restricted amine geometry"
      ],
      "preserve_constraints": [
        "preserve required amine attachment and pharmacophore vectors"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "acyclic N-alkyl amine",
          "to": "N-substituted pyrrolidine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_074",
      "strategy_name": "Acyclic N-alkyl amine to piperidine cyclization",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "cyclization",
      "required_motif": [
        "acyclic N-alkyl amine whose topology can be closed into piperidine"
      ],
      "edit_instruction": "Cyclize the acyclic amine into an N-substituted piperidine while retaining the required N attachment.",
      "property_liability_or_mechanism": [
        "N-dealkylation and flexible amine-adjacent oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the target tolerates a six-membered cyclic amine geometry"
      ],
      "preserve_constraints": [
        "preserve required N attachment and pharmacophore exit vectors"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "block_soft_spot"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "acyclic N-alkyl amine",
          "to": "N-substituted piperidine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_075",
      "strategy_name": "N-Methyl amine to N-cyclopropyl amine",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "N-cyclopropyl substitution",
      "required_motif": [
        "N-methyl amine"
      ],
      "edit_instruction": "Replace the N-methyl substituent with N-cyclopropyl.",
      "property_liability_or_mechanism": [
        "N-dealkylation at a small N-alkyl substituent"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the amine can accommodate a bulkier N substituent"
      ],
      "preserve_constraints": [
        "preserve the amine nitrogen and other N substituents"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R2N-CH3",
          "to": "R2N-cyclopropyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_076",
      "strategy_name": "Oxidation-prone N-alkyl amine to amide",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional-group replacement",
      "required_motif": [
        "amine linker containing R-CH2-NH-R'"
      ],
      "edit_instruction": "Replace R-CH2-NH-R' with R-C(=O)-NH-R' when the basic amine is dispensable.",
      "property_liability_or_mechanism": [
        "N-dealkylation, oxidative deamination, or amine-adjacent oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "loss of basicity is pharmacologically acceptable"
      ],
      "preserve_constraints": [
        "preserve the two principal fragment attachments"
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
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-NH-R'",
          "to": "R-C(=O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_077",
      "strategy_name": "Oxidation-prone N-alkyl amine to carbamate",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional-group replacement",
      "required_motif": [
        "dispensable basic N-alkyl amine"
      ],
      "edit_instruction": "Replace the amine region with a vector-matched carbamate.",
      "property_liability_or_mechanism": [
        "N-dealkylation and amine-adjacent oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "reduced basicity and an additional carbonyl/oxygen are tolerated"
      ],
      "preserve_constraints": [
        "preserve principal fragment attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "hydrolysis_risk"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-NH-R'",
          "to": "R-O-C(=O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_078",
      "strategy_name": "Oxidation-prone N-alkyl amine to sulfonamide",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "functional-group replacement",
      "required_motif": [
        "dispensable basic N-alkyl amine"
      ],
      "edit_instruction": "Replace the amine region with a vector-matched sulfonamide.",
      "property_liability_or_mechanism": [
        "N-dealkylation and amine-adjacent oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "loss of amine basicity and increased polarity are acceptable"
      ],
      "preserve_constraints": [
        "preserve principal fragment attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-NH-R'",
          "to": "R-S(=O)2-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_079",
      "strategy_name": "Tertiary-amine N-dealkylation by one-substituent deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "single N-dealkyl deletion",
      "required_motif": [
        "tertiary N-alkyl amine with one mapped labile N-alkyl substituent"
      ],
      "edit_instruction": "Delete the mapped N-alkyl substituent to convert the tertiary amine to the corresponding secondary amine.",
      "property_liability_or_mechanism": [
        "N_dealkylation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "one N-substituent is not required for potency"
      ],
      "preserve_constraints": [
        "the two retained nitrogen substituent identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R2N-CH2R'",
          "to": "R2NH"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_080",
      "strategy_name": "Secondary-amine N-dealkylation by one-substituent deletion",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "single N-dealkyl deletion",
      "required_motif": [
        "secondary N-alkyl amine with one mapped labile N-alkyl substituent"
      ],
      "edit_instruction": "Delete the mapped N-alkyl substituent to convert the secondary amine to the corresponding primary amine.",
      "property_liability_or_mechanism": [
        "N_dealkylation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the deleted N-substituent is nonessential"
      ],
      "preserve_constraints": [
        "the retained nitrogen substituent identity"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-NH-CH2R'",
          "to": "R-NH2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_081",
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
      "strategy_id": "HLM_STAB_082",
      "strategy_name": "Delete a directly attached oxidation-prone amino substituent",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amine deletion",
      "required_motif": [
        "pendant amine substituent not essential to the pharmacophore"
      ],
      "edit_instruction": "Delete the pendant amine and restore hydrogen at its molecular attachment point.",
      "property_liability_or_mechanism": [
        "amine oxidation, N-dealkylation, or oxidative deamination"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the pendant basic group is pharmacologically dispensable"
      ],
      "preserve_constraints": [
        "preserve the parent scaffold and attachment position"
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
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-NR2",
          "to": "Ar-H"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_083",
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
      "strategy_id": "HLM_STAB_084",
      "strategy_name": "Amine alpha-CH2 to alpha-CHF substitution",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alpha-fluorination",
      "required_motif": [
        "amine alpha-CH2"
      ],
      "edit_instruction": "Replace one alpha hydrogen adjacent to the amine with fluorine.",
      "property_liability_or_mechanism": [
        "amine-adjacent oxidation and oxidative dealkylation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the alpha carbon is the mapped or plausible oxidation site"
      ],
      "preserve_constraints": [
        "preserve amine connectivity and required stereochemistry"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "pKa_shift",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R2N-CH2-R",
          "to": "R2N-CHF-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_085",
      "strategy_name": "Amine alpha-carbon difluorination",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alpha-carbon difluorination",
      "required_motif": [
        "amine alpha-CH2 soft spot"
      ],
      "edit_instruction": "amine alpha-CH2 soft spot -> amine alpha-CF2 center.",
      "property_liability_or_mechanism": [
        "N_dealkylation_or_alpha_C_oxidation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "alpha-C-H oxidation is implicated and the electronic change is acceptable"
      ],
      "preserve_constraints": [
        "preserve N-C connectivity and mapped attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "N-CH2-R",
          "to": "N-CF2-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_086",
      "strategy_name": "Amine alpha-CH2 mono-methylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "alpha-methyl substitution",
      "required_motif": [
        "amine alpha-CH2"
      ],
      "edit_instruction": "Install one methyl group on the carbon alpha to the amine.",
      "property_liability_or_mechanism": [
        "amine-adjacent oxidation and oxidative dealkylation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "steric shielding is tolerated and the methyl does not create a preferred soft spot"
      ],
      "preserve_constraints": [
        "preserve amine connectivity"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "metabolic_switching",
        "lipophilicity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R2N-CH2-R",
          "to": "R2N-CH(CH3)-R"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_087",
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
      "strategy_id": "HLM_STAB_088",
      "strategy_name": "Piperidine ring carbon to morpholine oxygen replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring-atom replacement",
      "required_motif": [
        "piperidine with a replaceable non-pharmacophore CH2"
      ],
      "edit_instruction": "Replace the selected piperidine CH2 with oxygen to give the corresponding morpholine topology.",
      "property_liability_or_mechanism": [
        "amine-adjacent oxidation and productive CYP binding influenced by basicity/lipophilicity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the selected carbon is not required for target contacts and reduced basicity is tolerated"
      ],
      "preserve_constraints": [
        "preserve ring N attachment and mapped external exit vector"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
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
          "from": "N-substituted piperidine",
          "to": "N-substituted morpholine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_089",
      "strategy_name": "Primary alkyl amine to primary amide replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "oxidative-deamination-resistant replacement",
      "required_motif": [
        "primary alkyl amine R-CH2-NH2"
      ],
      "edit_instruction": "Replace R-CH2-NH2 with R-C(=O)-NH2.",
      "property_liability_or_mechanism": [
        "oxidative deamination of a primary alkyl amine"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the cationic/basic amine is not essential to target engagement"
      ],
      "preserve_constraints": [
        "preserve the R-fragment attachment"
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
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-CH2-NH2",
          "to": "R-C(=O)-NH2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_090",
      "strategy_name": "Tertiary-amine-to-N,N,O-trisubstituted hydroxylamine isostere",
      "strategy_tier": "exploratory",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "amine-to-hydroxylamine isostere",
      "required_motif": [
        "tertiary N-alkyl amine"
      ],
      "edit_instruction": "tertiary N-alkyl amine -> N,N,O-trisubstituted hydroxylamine.",
      "property_liability_or_mechanism": [
        "tertiary_amine_oxidative_turnover"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "altered ionization and N-O connectivity are compatible with the pharmacophore"
      ],
      "preserve_constraints": [
        "preserve the principal substituent vectors around nitrogen"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "pKa_shift",
        "safety_risk"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "tertiary N-alkyl amine",
          "to": "N,N,O-trisubstituted hydroxylamine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_091",
      "strategy_name": "Azaspiro nitrogen-position isomerization",
      "strategy_tier": "exploratory",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "spiro-amine nitrogen-position isomerization",
      "required_motif": [
        "2-azaspiro[3.3]heptane"
      ],
      "edit_instruction": "2-azaspiro[3.3]heptane -> 1-azaspiro[3.3]heptane.",
      "property_liability_or_mechanism": [
        "topology_dependent_amine_metabolism"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the alternative nitrogen position preserves pharmacophore vectors and improves the specific series"
      ],
      "preserve_constraints": [
        "preserve spiro skeleton attachments and relative vectors"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "2-azaspiro[3.3]heptane",
          "to": "1-azaspiro[3.3]heptane"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_092",
      "strategy_name": "Piperidine to pyrrolidine ring contraction",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring contraction",
      "required_motif": [
        "piperidine with a defined N attachment and mapped carbon exit"
      ],
      "edit_instruction": "Contract the six-membered N-heterocycle to pyrrolidine while preserving the N attachment and intended carbon exit.",
      "property_liability_or_mechanism": [
        "ring C-H oxidation and conformationally enabled metabolic binding"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the target tolerates the shorter N-to-exit distance"
      ],
      "preserve_constraints": [
        "preserve N attachment identity and the mapped external carbon exit"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "substituted piperidine",
          "to": "vector-matched pyrrolidine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_093",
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
    },
    {
      "strategy_id": "HLM_STAB_094",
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
      "strategy_id": "HLM_STAB_095",
      "strategy_name": "N-Methyl CH3 to N-CD3 substitution",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "isotope substitution at N-dealkylation soft spot",
      "required_motif": [
        "N-methyl group undergoing or plausibly undergoing oxidative dealkylation"
      ],
      "edit_instruction": "Replace the three N-methyl hydrogens with deuterium.",
      "property_liability_or_mechanism": [
        "rate-limiting C-H abstraction during N-dealkylation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "N-methyl C-H cleavage materially controls the dominant microsomal pathway"
      ],
      "preserve_constraints": [
        "preserve connectivity and amine substitution pattern"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "metabolic_switching",
        "synthetic_complexity_increase"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R2N-CH3",
          "to": "R2N-CD3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_096",
      "strategy_name": "Ester to amide replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ester-to-amide replacement",
      "required_motif": [
        "ester R-C(=O)-O-R'"
      ],
      "edit_instruction": "Replace the ester oxygen-side linkage with the corresponding amide while preserving the acyl attachment.",
      "property_liability_or_mechanism": [
        "microsomal ester hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "ester cleavage contributes to HLM parent loss and an amide donor or substituent is tolerated"
      ],
      "preserve_constraints": [
        "preserve the acyl-side attachment and principal second exit"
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
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=O)-O-R'",
          "to": "R-C(=O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_097",
      "strategy_name": "Ester-to-carbamate replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ester-to-carbamate replacement",
      "required_motif": [
        "hydrolysis-prone ester"
      ],
      "edit_instruction": "hydrolysis-prone ester -> carbamate.",
      "property_liability_or_mechanism": [
        "microsomal_ester_hydrolysis"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the ester is labile and added NH character is acceptable"
      ],
      "preserve_constraints": [
        "preserve carbonyl-side attachment identity"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "residual_hydrolysis_risk"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "ester",
          "to": "carbamate"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_098",
      "strategy_name": "Ester-carbonyl-to-methylene ether replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ester-to-ether replacement",
      "required_motif": [
        "hydrolysis-prone ester"
      ],
      "edit_instruction": "hydrolysis-prone ester -> ether.",
      "property_liability_or_mechanism": [
        "microsomal_ester_hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the ester carbonyl is not required for potency"
      ],
      "preserve_constraints": [
        "preserve terminal attachment identities"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "O_dealkylation_risk"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(O)-O-R'",
          "to": "R-CH2-O-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_099",
      "strategy_name": "Ester-unit contraction to ether",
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
      "strategy_id": "HLM_STAB_100",
      "strategy_name": "Ester-to-ketone replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ester-to-ketone replacement",
      "required_motif": [
        "hydrolysis-prone ester"
      ],
      "edit_instruction": "hydrolysis-prone ester -> ketone.",
      "property_liability_or_mechanism": [
        "microsomal_ester_hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "loss of the ester heteroatom is compatible with binding geometry"
      ],
      "preserve_constraints": [
        "preserve carbonyl-side attachment identity"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "carbonyl_reduction_risk"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(O)-O-R'",
          "to": "R-C(O)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_101",
      "strategy_name": "Ester to 1,2,4-oxadiazole replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "bioisosteric replacement",
      "required_motif": [
        "two-vector ester motif"
      ],
      "edit_instruction": "Replace the ester with a vector-matched disubstituted 1,2,4-oxadiazole.",
      "property_liability_or_mechanism": [
        "ester hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the target tolerates a rigid aromatic neutral heterocycle in place of the ester"
      ],
      "preserve_constraints": [
        "preserve both attachment identities and approximate relative vectors"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=O)-O-R'",
          "to": "R-1,2,4-oxadiazolyl-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_102",
      "strategy_name": "Ester to 1,3,4-oxadiazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bioisosteric replacement",
      "required_motif": [
        "two-vector ester motif"
      ],
      "edit_instruction": "Replace the ester with a vector-matched disubstituted 1,3,4-oxadiazole.",
      "property_liability_or_mechanism": [
        "ester hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the target tolerates the altered oxadiazole regiochemistry"
      ],
      "preserve_constraints": [
        "preserve both attachment identities and approximate relative vectors"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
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
          "to": "R-1,3,4-oxadiazolyl-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_103",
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
      "strategy_id": "HLM_STAB_104",
      "strategy_name": "Ester to 1,2,4-triazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "bioisosteric replacement",
      "required_motif": [
        "two-vector ester motif"
      ],
      "edit_instruction": "Replace the ester with a vector-matched disubstituted 1,2,4-triazole.",
      "property_liability_or_mechanism": [
        "ester hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the target tolerates triazole electronics and hydrogen-bonding properties"
      ],
      "preserve_constraints": [
        "preserve both attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "polarity_shift"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=O)-O-R'",
          "to": "R-1,2,4-triazolyl-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_105",
      "strategy_name": "Sterically shield a hydrolysis-prone amide",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "adjacent steric shielding",
      "required_motif": [
        "hydrolysis-prone amide"
      ],
      "edit_instruction": "hydrolysis-prone amide -> alpha-branched sterically shielded amide.",
      "property_liability_or_mechanism": [
        "microsomal_amide_hydrolysis"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "hydrolysis is localized to the amide and adjacent substitution is tolerated"
      ],
      "preserve_constraints": [
        "preserve amide orientation and attachment identities"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "stereochemical_complexity"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-C(O)-NH-R'",
          "to": "R-CH(CH3)-C(O)-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_106",
      "strategy_name": "Sterically shield a hydrolysis-prone carbamate",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "adjacent steric shielding",
      "required_motif": [
        "hydrolysis-prone carbamate"
      ],
      "edit_instruction": "hydrolysis-prone carbamate -> alpha-branched sterically shielded carbamate.",
      "property_liability_or_mechanism": [
        "microsomal_carbamate_hydrolysis"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "cleavage is localized to the carbamate and local branching is tolerated"
      ],
      "preserve_constraints": [
        "preserve carbamate attachment identities"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "stereochemical_complexity"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "unbranched carbamate-adjacent carbon",
          "to": "alpha-branched carbamate-adjacent carbon"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_107",
      "strategy_name": "Amide N-methylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amide N-methylation",
      "required_motif": [
        "secondary amide N-H"
      ],
      "edit_instruction": "secondary amide N-H -> N-methyl amide.",
      "property_liability_or_mechanism": [
        "amide_hydrolysis_or_binding_mode"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the amide NH is not an essential target hydrogen-bond donor"
      ],
      "preserve_constraints": [
        "preserve carbonyl orientation and both attachments"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_change"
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
      "strategy_id": "HLM_STAB_108",
      "strategy_name": "Carbamate N-methylation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbamate N-methylation",
      "required_motif": [
        "carbamate N-H"
      ],
      "edit_instruction": "carbamate N-H -> N-methyl carbamate.",
      "property_liability_or_mechanism": [
        "carbamate_hydrolysis_or_binding_mode"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the carbamate NH is not an essential target donor"
      ],
      "preserve_constraints": [
        "preserve carbamate attachment topology"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_change"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-O-C(O)-NH-R'",
          "to": "R-O-C(O)-N(CH3)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_109",
      "strategy_name": "Reverse-amide replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amide reversal",
      "required_motif": [
        "amide R-C(O)-NH-R'"
      ],
      "edit_instruction": "amide R-C(O)-NH-R' -> reverse amide R-NH-C(O)-R'.",
      "property_liability_or_mechanism": [
        "amide_hydrolysis_and_local_electronics"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "reversal retains the two pharmacophoric vectors"
      ],
      "preserve_constraints": [
        "preserve attachment identities while reversing carbonyl/NH orientation"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(O)-NH-R'",
          "to": "R-NH-C(O)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_110",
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
      "strategy_id": "HLM_STAB_111",
      "strategy_name": "Amide-to-1,3,4-oxadiazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amide-to-1,3,4-oxadiazole replacement",
      "required_motif": [
        "amide"
      ],
      "edit_instruction": "amide -> 1,3,4-oxadiazole.",
      "property_liability_or_mechanism": [
        "amide_hydrolysis_or_metabolic_turnover"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a rigid acceptor-rich isostere retains required exit vectors"
      ],
      "preserve_constraints": [
        "preserve mapped attachment identities"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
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
          "from": "amide",
          "to": "1,3,4-oxadiazole"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_112",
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
      "strategy_id": "HLM_STAB_113",
      "strategy_name": "Amide to 1,2,4-triazole replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "heterocycle replacement",
      "required_motif": [
        "two-vector amide motif"
      ],
      "edit_instruction": "Replace the amide with a vector-matched 1,2,4-triazole.",
      "property_liability_or_mechanism": [
        "amide-associated metabolic or hydrolytic liability"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the amide donor/acceptor pattern is replaceable by triazole interactions"
      ],
      "preserve_constraints": [
        "preserve both principal attachment identities and vectors"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-C(=O)-NH-R'",
          "to": "R-1,2,4-triazolyl-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_114",
      "strategy_name": "Carbamate cyclization to oxazolidinone",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbamate cyclization to oxazolidinone",
      "required_motif": [
        "acyclic carbamate"
      ],
      "edit_instruction": "acyclic carbamate -> oxazolidinone.",
      "property_liability_or_mechanism": [
        "carbamate_hydrolysis_and_conformational_exposure"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the carbamate substituents can be tethered into a five-membered ring"
      ],
      "preserve_constraints": [
        "preserve mapped carbamate attachment identities"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "acyclic carbamate",
          "to": "oxazolidinone"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_115",
      "strategy_name": "Amide-linker deletion",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "amide-linker deletion",
      "required_motif": [
        "amide linker R-C(O)-NH-R'"
      ],
      "edit_instruction": "amide linker R-C(O)-NH-R' -> direct R-R' bond.",
      "property_liability_or_mechanism": [
        "amide_hydrolysis_or_acyl_turnover"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the amide interaction is dispensable and direct coupling retains geometry"
      ],
      "preserve_constraints": [
        "preserve terminal attachment identities while intentionally shortening the linker"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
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
          "from": "R-C(O)-NH-R'",
          "to": "R-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_116",
      "strategy_name": "Carbamate-to-ether simplification",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbamate-to-ether simplification",
      "required_motif": [
        "carbamate linker R-O-C(O)-NR'"
      ],
      "edit_instruction": "carbamate linker R-O-C(O)-NR' -> ether R-O-R'.",
      "property_liability_or_mechanism": [
        "carbamate_hydrolysis"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "carbonyl and carbamate nitrogen are not essential target contacts"
      ],
      "preserve_constraints": [
        "preserve terminal attachment identities"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "O_dealkylation_risk"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-O-C(O)-NR'",
          "to": "R-O-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_117",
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
      "strategy_id": "HLM_STAB_118",
      "strategy_name": "Lactam ring expansion",
      "strategy_tier": "exploratory",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "lactam ring expansion",
      "required_motif": [
        "five-membered lactam ring"
      ],
      "edit_instruction": "five-membered lactam ring -> six-membered lactam ring.",
      "property_liability_or_mechanism": [
        "topology_dependent_oxidative_metabolism"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "ring homologation preserves the required lactam pharmacophore"
      ],
      "preserve_constraints": [
        "preserve lactam attachments and mapped substituent identities"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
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
          "from": "gamma-lactam",
          "to": "delta-lactam"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_119",
      "strategy_name": "Thioether to sulfone replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "oxidation-state replacement",
      "required_motif": [
        "thioether R-S-R'"
      ],
      "edit_instruction": "Replace the thioether with the corresponding sulfone.",
      "property_liability_or_mechanism": [
        "thioether S-oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "sulfur oxidation is a liability and the much more polar tetrahedral sulfone is tolerated"
      ],
      "preserve_constraints": [
        "preserve both sulfur-linked fragment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-S-R'",
          "to": "R-S(=O)2-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_120",
      "strategy_name": "Thioether to sulfoxide replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "oxidation-state replacement",
      "required_motif": [
        "thioether R-S-R'"
      ],
      "edit_instruction": "Replace the thioether with the corresponding sulfoxide.",
      "property_liability_or_mechanism": [
        "initial thioether S-oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the sulfoxide is tolerated and further oxidation to sulfone is not dominant"
      ],
      "preserve_constraints": [
        "preserve both sulfur-linked fragment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "further_S_oxidation",
        "stereochemical_complexity"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-S-R'",
          "to": "R-S(=O)-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_121",
      "strategy_name": "Thioether to ether replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "sulfur-to-oxygen atom replacement",
      "required_motif": [
        "thioether R-S-R'"
      ],
      "edit_instruction": "Replace sulfur with oxygen while preserving both attachments.",
      "property_liability_or_mechanism": [
        "thioether S-oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "an ether maintains the required geometry and does not become an O-dealkylation soft spot"
      ],
      "preserve_constraints": [
        "preserve attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "O_dealkylation_risk",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-S-R'",
          "to": "R-O-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_122",
      "strategy_name": "Thioether to methylene linker replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "sulfur-to-carbon replacement",
      "required_motif": [
        "thioether R-S-R'"
      ],
      "edit_instruction": "Replace sulfur with CH2 while retaining both molecular attachments.",
      "property_liability_or_mechanism": [
        "thioether S-oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "sulfur is not a required target-binding feature and a more hydrophobic carbon linker is tolerated"
      ],
      "preserve_constraints": [
        "preserve both attachment identities"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "aliphatic_oxidation_risk",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-S-R'",
          "to": "R-CH2-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_123",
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
      "strategy_id": "HLM_STAB_124",
      "strategy_name": "S-Cyclopropyl thioether to sulfilimine replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "sulfur functional-group replacement",
      "required_motif": [
        "R-S-cyclopropyl thioether"
      ],
      "edit_instruction": "Convert the sulfur center to the corresponding S-cyclopropyl sulfilimine.",
      "property_liability_or_mechanism": [
        "thioether sulfur oxidation"
      ],
      "allowed_modification_scope": [
        "linker",
        "non-core_substituent"
      ],
      "applicable_when": [
        "the target tolerates the altered sulfur oxidation state, geometry, and hydrogen-bonding profile"
      ],
      "preserve_constraints": [
        "preserve the R and cyclopropyl sulfur attachments"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "stereochemical_complexity"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-S-cyclopropyl",
          "to": "R-S(=NH)-cyclopropyl"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_125",
      "strategy_name": "Trim a methoxyethyl sulfone side chain to methyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "side-chain trimming",
      "required_motif": [
        "aryl-SO2-CH2CH2OCH3"
      ],
      "edit_instruction": "Replace the sulfone methoxyethyl substituent with methyl while retaining the aryl-sulfone attachment.",
      "property_liability_or_mechanism": [
        "nonessential side-chain metabolic surface"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the extended sulfone side chain is not required for potency"
      ],
      "preserve_constraints": [
        "preserve the aryl-SO2 linkage"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-SO2-CH2CH2OCH3",
          "to": "Ar-SO2-CH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_126",
      "strategy_name": "Phenolic-OH deletion",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "phenolic-OH deletion",
      "required_motif": [
        "phenol"
      ],
      "edit_instruction": "phenol -> aryl H.",
      "property_liability_or_mechanism": [
        "phenol_conjugation_or_oxidation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the phenolic OH is metabolically implicated and not an essential target donor"
      ],
      "preserve_constraints": [
        "preserve aryl attachment pattern"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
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
      "strategy_id": "HLM_STAB_127",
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
      "strategy_id": "HLM_STAB_128",
      "strategy_name": "Aniline-NH2 deletion",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "aniline-NH2 deletion",
      "required_motif": [
        "aniline"
      ],
      "edit_instruction": "aniline -> aryl H.",
      "property_liability_or_mechanism": [
        "aniline_oxidation_or_conjugation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the aniline NH2 is metabolically implicated and dispensable for potency"
      ],
      "preserve_constraints": [
        "preserve aryl attachment pattern"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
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
      "strategy_id": "HLM_STAB_129",
      "strategy_name": "Phenolic-OH methyl masking",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "phenolic-OH methyl masking",
      "required_motif": [
        "phenol"
      ],
      "edit_instruction": "phenol -> anisole.",
      "property_liability_or_mechanism": [
        "phenol_conjugation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "loss of the phenolic donor is tolerated"
      ],
      "preserve_constraints": [
        "preserve aryl oxygen position"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "O_dealkylation_risk",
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
      "strategy_id": "HLM_STAB_130",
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
      "strategy_id": "HLM_STAB_131",
      "strategy_name": "Aniline acyl masking",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "aniline acyl masking",
      "required_motif": [
        "aniline"
      ],
      "edit_instruction": "aniline -> acetanilide.",
      "property_liability_or_mechanism": [
        "aniline_oxidation_or_conjugation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "loss of free-aniline basicity and donor strength is acceptable"
      ],
      "preserve_constraints": [
        "preserve aryl-N attachment"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "amide_hydrolysis_risk"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-NH2",
          "to": "Ar-NH-C(O)CH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_132",
      "strategy_name": "Phenol ortho-methyl shielding",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ortho steric shielding",
      "required_motif": [
        "phenol with free ortho C-H"
      ],
      "edit_instruction": "phenol with free ortho C-H -> ortho-methyl phenol.",
      "property_liability_or_mechanism": [
        "phenol_conjugation_or_aromatic_oxidation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "an ortho position is nonpharmacophoric and added steric volume is tolerated"
      ],
      "preserve_constraints": [
        "preserve phenolic OH and existing ring attachments"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "unsubstituted ortho-phenol",
          "to": "ortho-methyl phenol"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_133",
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
      "strategy_id": "HLM_STAB_134",
      "strategy_name": "Aniline ortho-methyl shielding",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "ortho steric shielding",
      "required_motif": [
        "aniline with free ortho C-H"
      ],
      "edit_instruction": "aniline with free ortho C-H -> ortho-methylaniline.",
      "property_liability_or_mechanism": [
        "aniline_oxidation_or_conjugation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "a free ortho position is nonessential"
      ],
      "preserve_constraints": [
        "preserve aniline NH2 and existing ring attachments"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "unsubstituted ortho-aniline",
          "to": "ortho-methylaniline"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_135",
      "strategy_name": "Phenol ortho-fluoro electronic deactivation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "aryl electronic deactivation",
      "required_motif": [
        "phenol with free ortho C-H"
      ],
      "edit_instruction": "phenol with free ortho C-H -> ortho-fluorophenol.",
      "property_liability_or_mechanism": [
        "phenol_conjugation_or_aromatic_oxidation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "an ortho position can accept fluorine without disrupting binding"
      ],
      "preserve_constraints": [
        "preserve phenolic OH and ring attachment pattern"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_switching"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "unsubstituted ortho-phenol",
          "to": "ortho-fluorophenol"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_136",
      "strategy_name": "Aniline ortho-fluoro electronic deactivation",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "aryl electronic deactivation",
      "required_motif": [
        "aniline with free ortho C-H"
      ],
      "edit_instruction": "aniline with free ortho C-H -> ortho-fluoroaniline.",
      "property_liability_or_mechanism": [
        "aniline_oxidation_or_conjugation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the selected ortho position can accept fluorine"
      ],
      "preserve_constraints": [
        "preserve aniline NH2 and ring attachment pattern"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_switching"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "unsubstituted ortho-aniline",
          "to": "ortho-fluoroaniline"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_137",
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
      "strategy_id": "HLM_STAB_138",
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
      "strategy_id": "HLM_STAB_139",
      "strategy_name": "Aniline-to-2-aminopyridine replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "aniline-to-aminopyridine bioisostere",
      "required_motif": [
        "aniline pharmacophore"
      ],
      "edit_instruction": "aniline pharmacophore -> 2-aminopyridine.",
      "property_liability_or_mechanism": [
        "aniline_oxidation_and_aromatic_electronics"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "ring-N incorporation preserves the aniline pharmacophore vectors"
      ],
      "preserve_constraints": [
        "preserve amino position and principal ring attachments"
      ],
      "expected_directional_changes": [
        "decrease_intrinsic_clearance",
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
          "from": "aniline",
          "to": "2-aminopyridine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_140",
      "strategy_name": "Phenol-to-2-aminopyrimidine bioisostere",
      "strategy_tier": "core",
      "evidence_basis": "metabolism_proxy",
      "primary_edit_type": "phenol-to-aminopyrimidine bioisostere",
      "required_motif": [
        "phenol pharmacophore"
      ],
      "edit_instruction": "phenol pharmacophore -> 2-aminopyrimidine.",
      "property_liability_or_mechanism": [
        "phenol_glucuronidation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the aminopyrimidine can reproduce the required polar interaction geometry"
      ],
      "preserve_constraints": [
        "preserve principal pharmacophore attachment vector"
      ],
      "expected_directional_changes": [
        "block_soft_spot",
        "increase_HLM_half_life"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "pKa_shift"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "phenol pharmacophore",
          "to": "2-aminopyrimidine"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_141",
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
      "strategy_id": "HLM_STAB_142",
      "strategy_name": "Phenol to difluoromethyl ether masking",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "fluoroalkyl masking",
      "required_motif": [
        "phenol Ar-OH"
      ],
      "edit_instruction": "Replace the phenolic hydrogen with a difluoromethyl group to form Ar-O-CHF2.",
      "property_liability_or_mechanism": [
        "phenolic conjugation when relevant cofactors are present and oxidation-prone phenol chemistry"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the phenolic donor is not essential for potency and masking is compatible with the assay-relevant pathway"
      ],
      "preserve_constraints": [
        "preserve the aryl-oxygen attachment"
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
          "from": "Ar-OH",
          "to": "Ar-O-CHF2"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_143",
      "strategy_name": "Install a terminal alcohol on a solvent-exposed alkyl group",
      "strategy_tier": "exploratory",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "polar-group installation",
      "required_motif": [
        "solvent-exposed terminal alkyl C-H"
      ],
      "edit_instruction": "Convert a terminal alkyl carbon to the corresponding primary alcohol.",
      "property_liability_or_mechanism": [
        "excess lipophilicity and productive microsomal partitioning"
      ],
      "allowed_modification_scope": [
        "solvent_exposed_region"
      ],
      "applicable_when": [
        "added polarity is tolerated by permeability and target binding"
      ],
      "preserve_constraints": [
        "preserve the carbon skeleton and scaffold attachment"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "phase_II_metabolism_risk"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH3",
          "to": "R-CH2OH"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_144",
      "strategy_name": "Pyrazole N-H to N-ethyl masking",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "N-alkyl masking",
      "required_motif": [
        "pyrazole N-H"
      ],
      "edit_instruction": "Replace pyrazole N-H with N-ethyl at the same ring nitrogen.",
      "property_liability_or_mechanism": [
        "transform-specific microsomal turnover altered by pyrazole N-substitution"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the pyrazole NH is not required as a hydrogen-bond donor and the N-ethyl vector is tolerated"
      ],
      "preserve_constraints": [
        "preserve pyrazole regiochemistry and all ring attachments"
      ],
      "expected_directional_changes": [
        "increase_HLM_half_life",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "N_dealkylation_risk"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "pyrazole N-H",
          "to": "pyrazole N-CH2CH3"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_145",
      "strategy_name": "Aliphatic linker CH2 to oxygen replacement",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "carbon-to-heteroatom replacement",
      "required_motif": [
        "nonessential aliphatic linker CH2 with two attachments"
      ],
      "edit_instruction": "Replace the selected linker CH2 with oxygen without moving either neighboring attachment.",
      "property_liability_or_mechanism": [
        "excess carbon-rich lipophilicity and aliphatic oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "additional polarity is tolerated and an ether does not become the dominant O-dealkylation site"
      ],
      "preserve_constraints": [
        "preserve both attachment identities"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "O_dealkylation_risk",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-R'",
          "to": "R-O-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_146",
      "strategy_name": "Linker carbon-to-nitrogen replacement",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "carbon-to-nitrogen replacement",
      "required_motif": [
        "nonessential linker CH2"
      ],
      "edit_instruction": "nonessential linker CH2 -> secondary-amine NH.",
      "property_liability_or_mechanism": [
        "lipophilicity_and_aliphatic_C_H_oxidation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "added ionization and hydrogen bonding are compatible with permeability and potency"
      ],
      "preserve_constraints": [
        "preserve terminal attachment identities"
      ],
      "expected_directional_changes": [
        "reduce_CYP_binding_lipophilicity",
        "decrease_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "N_dealkylation_risk",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-CH2-R'",
          "to": "R-NH-R'"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_147",
      "strategy_name": "Cyclohexane-to-cyclopentane ring contraction",
      "strategy_tier": "core",
      "evidence_basis": "physicochemical_rationale",
      "primary_edit_type": "ring_contraction",
      "required_motif": [
        "cyclohexane ring with attachment vectors reproducible by cyclopentane"
      ],
      "edit_instruction": "Contract the selected cyclohexane to an attachment-matched cyclopentane while retaining all external substituent identities.",
      "property_liability_or_mechanism": [
        "high lipophilicity and saturated-ring oxidation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the five-membered ring preserves the required exit vectors and removes or repositions a mapped oxidation-prone methylene"
      ],
      "preserve_constraints": [
        "external attachment identities and intended relative vectors"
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
          "from": "substituted cyclohexane",
          "to": "attachment-matched cyclopentane"
        }
      ]
    },
    {
      "strategy_id": "HLM_STAB_148",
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
      "strategy_id": "HLM_STAB_149",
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
      "strategy_id": "HLM_STAB_150",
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
      "strategy_id": "HLM_STAB_151",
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
      "strategy_id": "HLM_STAB_152",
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
      "strategy_id": "HLM_STAB_153",
      "strategy_name": "Propose an HLM stability edit using model-internal knowledge",
      "strategy_tier": "special_case",
      "evidence_basis": "model_internal_knowledge",
      "primary_edit_type": "model_selected_single_transformation",
      "required_motif": [
        "any_valid_small_molecule"
      ],
      "edit_instruction": "Inspect the input molecule and use internal medicinal-chemistry knowledge to propose one chemically valid source-to-target transformation that may improve human liver microsomal metabolic stability. The proposal may use structure-based, ligand-based, physicochemical, empirical, or general medicinal-chemistry reasoning. Do not require a predefined structural motif, known metabolic liability, or established mechanism. When detailed mechanistic information is unavailable, choose a conservative local edit and state the HLM-stability-improvement hypothesis.",
      "property_liability_or_mechanism": [
        "model_generated_HLM_stability_improvement_hypothesis"
      ],
      "allowed_modification_scope": [
        "any local region that can be modified while respecting explicitly supplied structural and pharmacophore constraints"
      ],
      "applicable_when": [
        "always eligible as an open-ended additional proposal for the target-property optimization task"
      ],
      "preserve_constraints": [
        "preserve essential pharmacophore interactions, attachment identities, stereochemistry, and scaffold integrity unless the proposed transformation explicitly requires otherwise"
      ],
      "expected_directional_changes": [
        "hypothesize_increased_HLM_metabolic_stability",
        "hypothesize_decreased_microsomal_intrinsic_clearance"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss",
        "permeability_loss",
        "metabolic_switching",
        "reactive_metabolite_risk",
        "unsupported_model_assumption"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": []
    }
  ]
}
```
