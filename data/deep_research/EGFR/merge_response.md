## 1. Compact merge and strategy audit

merge_inputs: target_property=EGFR_wild_type_inhibitory_activity; runs_received=3/3; input_JSON_strategy_counts={run00:24, run01:32, run02:67}. EGFR_prompt EGFR_output_run00 EGFR_output_run01 EGFR_output_run02
input_validation: all_json_parsed=yes; same_target_property=yes; same_source_prompt=yes.
candidate_union: input_strategy_occurrences=123; unique_higher_level_principles=9; unique_concrete_signatures=187; split_input_cards=3.
merge_disposition: retained_higher_level=9; retained_concrete=78; exact_duplicates_merged=175; near_matches_kept_separate=28; split_candidates_created=6; excluded_chemically_invalid=0; excluded_mechanistically_indefensible=10; excluded_evidence_unverified=79; excluded_out_of_scope=20; excluded_blocked_source_dependent=0.
run_coverage: retained_in_all_three=24; retained_in_two_runs=13; retained_in_one_run=50.
evidence_reconciliation: evidence_labels_retained={binding_proxy:4, covalent_engagement_proxy:8, structural_rationale:26, medicinal_chemistry_heuristic:32, mechanistic_hypothesis:17, direct_wild_type_EGFR_inhibition:0}; upgraded_after_verification=2; downgraded=3; conflicts_resolved=8.
sources: sources_included=27; sources_used_directly=27; full_primary_results_examined=6.
source_reconciliation: evidence_table_rows=27; supported_strategy_id_union_count=87; literature_strategy_count=87; internal_knowledge_strategy_ids=[EGFR_WT_INHIB_088]; final_strategy_count=88; unsupported_literature_strategy_ids=[]; unknown_supported_strategy_ids=[].
source_exclusion_audit: blocked_sources=7; overlaps_detected=0; blocked_sources_used=0.
final_validation: duplicate_final_operation_signatures=[]; unresolved_merge_conflicts=[]; internal_knowledge_strategy_count=1; internal_knowledge_strategy_is_last=yes; json_parse=pass.
merge_limitations: Evidence depth was uneven across runs and several primary tables/SI were inaccessible, so uncertain direct labels were downgraded and family-level or mechanistic cards remain narrowly context-bounded.

| merge_id | kind | normalized_operation_or_principle | observed_in_runs | input_strategy_ids | disposition | final_ref | rationale |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M-H001 | higher_level | Met793 hinge-recognition preservation during ATP-site core redesign; retain binding-competent hinge geometry and established vectors | run00, run01, run02 | run00:EGFR_WT_INHIB_001; run01:EGFR_WT_INHIB_001; run02:EGFR_WT_INHIB_001 | retained_strategy_id | EGFR_WT_INHIB_001 | Normalized principle retained; source-level re-audit supports structural_rationale. |
| M-H002 | higher_level | wild-type Thr790-adjacent hydrophobic-vector optimization; edit size, shape, or regiochemistry only along a supported pocket vector | run00, run01, run02 | run00:EGFR_WT_INHIB_002; run01:EGFR_WT_INHIB_002; run02:EGFR_WT_INHIB_002 | retained_strategy_id | EGFR_WT_INHIB_002 | Normalized principle retained; source-level re-audit supports structural_rationale. |
| M-H003 | higher_level | quinazoline C6/C7 peripheral-vector optimization; edit only scaffold-specific experimentally anchored exit vectors | run00, run01, run02 | run00:EGFR_WT_INHIB_003; run01:EGFR_WT_INHIB_004; run02:EGFR_WT_INHIB_003 | retained_strategy_id | EGFR_WT_INHIB_003 | Normalized principle retained; source-level re-audit supports medicinal_chemistry_heuristic. |
| M-H004 | higher_level | inactive-state back-pocket occupancy; extend or contract an alpha-C-out-compatible vector without moving the hinge anchor | run01, run02 | run01:EGFR_WT_INHIB_003; run02:EGFR_WT_INHIB_004 | retained_strategy_id | EGFR_WT_INHIB_004 | Normalized principle retained; source-level re-audit supports structural_rationale. |
| M-H005 | higher_level | direct and water-mediated polar-network design; preserve productive contacts and avoid buried unsatisfied polarity | run00, run01, run02 | run00:EGFR_WT_INHIB_006; run01:EGFR_WT_INHIB_006; run02:EGFR_WT_INHIB_005 | retained_strategy_id | EGFR_WT_INHIB_005 | Normalized principle retained; source-level re-audit supports structural_rationale. |
| M-H006 | higher_level | bound-conformation preorganization; reduce ligand strain and entropy while preserving endpoint identities and relative vectors | run00, run01, run02 | run00:EGFR_WT_INHIB_004; run01:EGFR_WT_INHIB_005; run02:EGFR_WT_INHIB_006 | retained_strategy_id | EGFR_WT_INHIB_006 | Normalized principle retained; source-level re-audit supports medicinal_chemistry_heuristic. |
| M-H007 | higher_level | vector-preserving scaffold hopping; use a named replacement core that preserves hinge geometry and principal exit vectors | run02 | run02:EGFR_WT_INHIB_007 | retained_strategy_id | EGFR_WT_INHIB_007 | Normalized principle retained; source-level re-audit supports medicinal_chemistry_heuristic. |
| M-H008 | higher_level | wild-type Cys797 covalent design; co-optimize reversible recognition, attack trajectory, spacer geometry, and electrophile reactivity | run00, run01, run02 | run00:EGFR_WT_INHIB_005; run01:EGFR_WT_INHIB_007; run02:EGFR_WT_INHIB_008 | retained_strategy_id | EGFR_WT_INHIB_008 | Normalized principle retained; source-level re-audit supports covalent_engagement_proxy. |
| M-H009 | higher_level | solvent-front tail optimization; edit one tail feature at a fixed validated attachment atom and exit direction | run02 | run02:EGFR_WT_INHIB_009 | retained_strategy_id | EGFR_WT_INHIB_009 | Normalized principle retained; source-level re-audit supports medicinal_chemistry_heuristic. |
| M-C001 | concrete | 4-anilinoquinoline C3-H -> 4-anilinoquinazoline N3; ring CH-to-N insertion | run01 | run01:EGFR_WT_INHIB_008; run01:EGFR_WT_INHIB_008 | retained_strategy_id | EGFR_WT_INHIB_010 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C002 | concrete | hinge-core ring N at a nonproductive position -> Met793-aligned neighboring ring N; ring-N relocation | run00, run01, run02 | run00:EGFR-SEED-01.04; run00:EGFR-SEED-02.03; run01:EGFR-SEED-01.05; run01:EGFR-SEED-02.03; run02:EGFR_WT_INHIB_058; run02:EGFR_WT_INHIB_013; run02:EGFR_WT_INHIB_013 | retained_strategy_id | EGFR_WT_INHIB_011 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C003 | concrete | pyrimidine C2-H -> C2-NH2; exocyclic hinge-donor installation | run00, run01, run02 | run00:EGFR_WT_INHIB_008; run00:EGFR_WT_INHIB_008; run01:EGFR-SEED-02.04; run02:EGFR-SEED-02.04 | retained_strategy_id | EGFR_WT_INHIB_012 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C004 | concrete | 4-anilinoquinazoline -> pyrrolo[3,2-d]pyrimidine preserving hinge and exit vectors; whole-core replacement | run00 | run00:EGFR_WT_INHIB_007; run00:EGFR_WT_INHIB_007 | retained_strategy_id | EGFR_WT_INHIB_013 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C005 | concrete | 4-anilinoquinazoline -> 4,6-disubstituted pyrimidine preserving hinge and exit vectors; whole-core replacement | run01 | run01:EGFR_WT_INHIB_009; run01:EGFR_WT_INHIB_009 | retained_strategy_id | EGFR_WT_INHIB_014 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C006 | concrete | pyrimidine -> thieno[2,3-d]pyrimidine preserving hinge and exit vectors; ring fusion | run01 | run01:EGFR_WT_INHIB_010; run01:EGFR_WT_INHIB_010; run01:EGFR_WT_INHIB_010 | retained_strategy_id | EGFR_WT_INHIB_015 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C007 | concrete | 3-pyridylamino quinazoline -> 3-phenylamino quinazoline; ring N-to-CH replacement | run01 | run01:EGFR_WT_INHIB_011; run01:EGFR_WT_INHIB_011; run01:EGFR_WT_INHIB_011; run01:EGFR_WT_INHIB_011 | retained_strategy_id | EGFR_WT_INHIB_016 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C008 | concrete | quinazoline -> imidazo[1,2-a]quinoxaline preserving hinge and exit vectors; whole-core replacement | run02 | run02:EGFR_WT_INHIB_041; run02:EGFR_WT_INHIB_041 | retained_strategy_id | EGFR_WT_INHIB_017 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C009 | concrete | aromatic quinoline-like core -> hexahydroquinoline-like core preserving attachments; partial core saturation | run02 | run02:EGFR_WT_INHIB_042 | retained_strategy_id | EGFR_WT_INHIB_018 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C010 | concrete | TAK-285-like distal water-facing ring CH -> ring N; polar-atom installation | run00 | run00:EGFR_WT_INHIB_018 | retained_strategy_id | EGFR_WT_INHIB_019 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C011 | concrete | 2-fluoro-5-chloroaniline -> 2-fluoro-3-chloroaniline; chlorine relocation | run00, run01 | run00:EGFR_WT_INHIB_009; run00:EGFR_WT_INHIB_009; run00:EGFR_WT_INHIB_009; run01:EGFR_WT_INHIB_013; run01:EGFR_WT_INHIB_013; run01:EGFR_WT_INHIB_013 | retained_strategy_id | EGFR_WT_INHIB_020 | Distinct bounded operation retained at binding_proxy after source-level re-audit. |
| M-C012 | concrete | 3-chloro-4-fluoroaniline -> 2-fluoro-3-chloroaniline; halogen-pattern relocation | run02 | run02:EGFR_WT_INHIB_014; run02:EGFR_WT_INHIB_014 | retained_strategy_id | EGFR_WT_INHIB_021 | Distinct bounded operation retained at binding_proxy after source-level re-audit. |
| M-C013 | concrete | 2-fluoro-3-chloroaniline -> 2-fluoro-3,4-dichloroaniline; chlorine installation | run00 | run00:EGFR_WT_INHIB_010; run00:EGFR_WT_INHIB_010; run00:EGFR_WT_INHIB_010 | retained_strategy_id | EGFR_WT_INHIB_022 | Distinct bounded operation retained at binding_proxy after source-level re-audit. |
| M-C014 | concrete | pocket-facing aniline C3-H -> C3-Cl; chlorine installation | run00, run01, run02 | run00:EGFR-SEED-04.01; run01:EGFR_WT_INHIB_012; run01:EGFR_WT_INHIB_012; run02:EGFR_WT_INHIB_015; run02:EGFR_WT_INHIB_015 | retained_strategy_id | EGFR_WT_INHIB_023 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C015 | concrete | pocket-facing aniline C3-Cl -> C3-Br; halogen growth | run01 | run01:EGFR_WT_INHIB_014; run01:EGFR_WT_INHIB_014 | retained_strategy_id | EGFR_WT_INHIB_024 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C016 | concrete | pocket-facing aniline chlorine -> H; dehalogenation | run00, run01, run02 | run00:EGFR-SEED-04.02; run01:EGFR-SEED-04.02; run01:EGFR-SEED-07.05; run02:EGFR_WT_INHIB_059; run02:EGFR_WT_INHIB_059; run02:EGFR_WT_INHIB_059 | retained_strategy_id | EGFR_WT_INHIB_025 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C017 | concrete | pocket-facing aniline chlorine -> ethynyl; hydrophobe-class replacement | run02 | run02:EGFR_WT_INHIB_061 | retained_strategy_id | EGFR_WT_INHIB_026 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C018 | concrete | gatekeeper-facing aniline H -> ethynyl; substituent installation | run02 | run02:EGFR_WT_INHIB_016; run02:EGFR_WT_INHIB_016 | retained_strategy_id | EGFR_WT_INHIB_027 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C019 | concrete | gatekeeper-facing ethynyl -> methyl; hydrophobe contraction | run02 | run02:EGFR_WT_INHIB_064 | retained_strategy_id | EGFR_WT_INHIB_028 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C020 | concrete | pocket-facing ethyl -> isopropyl; hydrophobe branching | run00, run01, run02 | run00:EGFR-SEED-04.04; run00:EGFR-SEED-04.06; run00:EGFR-SEED-07.03; run01:EGFR-SEED-04.06; run01:EGFR-SEED-07.03; run02:EGFR_WT_INHIB_060; run02:EGFR_WT_INHIB_060 | retained_strategy_id | EGFR_WT_INHIB_029 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C021 | concrete | N9-isopropyl purine-like substituent -> N9-cyclopentyl; hydrophobe replacement | run00 | run00:EGFR_WT_INHIB_013 | retained_strategy_id | EGFR_WT_INHIB_030 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C022 | concrete | aniline para-H -> para-(3-fluorobenzyloxy); inactive-pocket extension | run01 | run01:EGFR_WT_INHIB_015 | retained_strategy_id | EGFR_WT_INHIB_031 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C023 | concrete | aniline para-alkoxy -> benzyloxy; inactive-pocket substituent growth | run02 | run02:EGFR_WT_INHIB_017; run02:EGFR_WT_INHIB_017 | retained_strategy_id | EGFR_WT_INHIB_032 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C024 | concrete | aniline back-pocket benzyloxy -> shorter alkoxy; substituent contraction | run02 | run02:EGFR_WT_INHIB_018 | retained_strategy_id | EGFR_WT_INHIB_033 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C025 | concrete | 6-salicyl quinazoline ortho-H -> ortho-OH; donor installation | run00 | run00:EGFR_WT_INHIB_019; run00:EGFR_WT_INHIB_019 | retained_strategy_id | EGFR_WT_INHIB_034 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C026 | concrete | 6-salicyl quinazoline para-H -> para-CF3; substituent installation | run00 | run00:EGFR_WT_INHIB_020 | retained_strategy_id | EGFR_WT_INHIB_035 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C027 | concrete | 6-salicyl quinazoline aryl-Br -> aryl-Cl at the same site; halogen replacement | run00 | run00:EGFR_WT_INHIB_021 | retained_strategy_id | EGFR_WT_INHIB_036 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C028 | concrete | 6-salicyl quinazoline meta-CF3 -> para-CF3; substituent relocation | run00 | run00:EGFR_WT_INHIB_024 | retained_strategy_id | EGFR_WT_INHIB_037 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C029 | concrete | 4-anilinoquinazoline C7-H -> C7-OMe; methoxy installation | run00, run01, run02 | run00:EGFR_WT_INHIB_011; run01:EGFR_WT_INHIB_017; run01:EGFR-SEED-05.08; run01:EGFR-SEED-20.04; run02:EGFR_WT_INHIB_019 | retained_strategy_id | EGFR_WT_INHIB_038 | Distinct bounded operation retained at binding_proxy after source-level re-audit. |
| M-C030 | concrete | C7-alkoxy quinazoline C6-H -> matched C6,C7-dialkoxy analogue; C6 alkoxy installation | run00, run01, run02 | run00:EGFR_WT_INHIB_012; run01:EGFR_WT_INHIB_016; run01:EGFR_WT_INHIB_016; run02:EGFR_WT_INHIB_023 | retained_strategy_id | EGFR_WT_INHIB_039 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C031 | concrete | short C6 alkoxy substituent -> C6 secondary-aminoalkoxy side chain; side-chain extension | run01 | run01:EGFR_WT_INHIB_019; run01:EGFR_WT_INHIB_019; run01:EGFR_WT_INHIB_019; run01:EGFR_WT_INHIB_019 | retained_strategy_id | EGFR_WT_INHIB_040 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C032 | concrete | quinazoline C6-NH2 -> C6-NHCONHAr; arylurea extension | run01 | run01:EGFR_WT_INHIB_020 | retained_strategy_id | EGFR_WT_INHIB_041 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C033 | concrete | quinazoline C6-H -> C6-phenyl; aryl installation | run01 | run01:EGFR_WT_INHIB_021 | retained_strategy_id | EGFR_WT_INHIB_042 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C034 | concrete | quinazoline C6-H -> C6-thienyl; heteroaryl installation | run01 | run01:EGFR_WT_INHIB_022 | retained_strategy_id | EGFR_WT_INHIB_043 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C035 | concrete | quinazoline C6-H -> C6-pyridyl; heteroaryl installation | run01 | run01:EGFR_WT_INHIB_022 | retained_strategy_id | EGFR_WT_INHIB_044 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C036 | concrete | quinazoline C6-H -> C6-benzamide; substituent installation | run02 | run02:EGFR_WT_INHIB_020 | retained_strategy_id | EGFR_WT_INHIB_045 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C037 | concrete | quinazoline C6-H -> C6-(2-methoxyethoxy); alkoxy installation | run02 | run02:EGFR_WT_INHIB_021 | retained_strategy_id | EGFR_WT_INHIB_046 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C038 | concrete | quinazoline C7-H -> C7-(2-methoxyethoxy); alkoxy installation | run02 | run02:EGFR_WT_INHIB_022 | retained_strategy_id | EGFR_WT_INHIB_047 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C039 | concrete | adjacent quinazoline C6/C7 oxygen substituents -> fused dioxino/alkylenedioxy annulus; annulation | run00, run01, run02 | run00:EGFR_WT_INHIB_023; run01:EGFR_WT_INHIB_023; run01:EGFR_WT_INHIB_023; run01:EGFR_WT_INHIB_023; run02:EGFR_WT_INHIB_026 | retained_strategy_id | EGFR_WT_INHIB_048 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C040 | concrete | 4-anilinoquinazoline 6,7 edge -> morpholin-3-one-fused quinazoline; annulation | run00 | run00:EGFR_WT_INHIB_022 | retained_strategy_id | EGFR_WT_INHIB_049 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C041 | concrete | quinazoline C7 alkoxy tail -> homolog with one added ethylene unit; side-chain extension | run02 | run02:EGFR_WT_INHIB_024; run02:EGFR_WT_INHIB_024 | retained_strategy_id | EGFR_WT_INHIB_050 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C042 | concrete | quinazoline C7 alkoxy tail -> homolog shortened by one ethylene unit; side-chain contraction | run02 | run02:EGFR_WT_INHIB_025; run02:EGFR_WT_INHIB_025 | retained_strategy_id | EGFR_WT_INHIB_051 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C043 | concrete | solvent-front morpholine -> piperazine at the same attachment; heterocycle replacement | run00, run01, run02 | run00:EGFR-SEED-13.07; run01:EGFR-SEED-13.07; run02:EGFR_WT_INHIB_027 | retained_strategy_id | EGFR_WT_INHIB_052 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C044 | concrete | neutral solvent-front tail -> tertiary aminoalkyl tail; basic-amine installation | run00, run02 | run00:EGFR-SEED-13.05; run02:EGFR_WT_INHIB_028 | retained_strategy_id | EGFR_WT_INHIB_053 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C045 | concrete | tertiary aminoalkyl solvent-front tail -> neutral tail; basic-amine removal | run00, run01, run02 | run00:EGFR-SEED-13.06; run01:EGFR-SEED-13.06; run02:EGFR_WT_INHIB_029 | retained_strategy_id | EGFR_WT_INHIB_054 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C046 | concrete | tertiary aminoalkyl solvent-front tail -> morpholine tail; basic-amine replacement | run02 | run02:EGFR_WT_INHIB_030 | retained_strategy_id | EGFR_WT_INHIB_055 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C047 | concrete | C6 propoxy quinazoline tail -> C6 morpholin-4-ylpropoxy tail; terminal heterocycle installation | run01 | run01:EGFR_WT_INHIB_032; run01:EGFR_WT_INHIB_032 | retained_strategy_id | EGFR_WT_INHIB_056 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C048 | concrete | quinazoline C6-H -> C6-NH2; amino installation | run01, run02 | run01:EGFR-SEED-05.02; run02:EGFR_WT_INHIB_062 | retained_strategy_id | EGFR_WT_INHIB_057 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C049 | concrete | quinazoline C6-OR -> C6-NH2; substituent-class replacement | run01, run02 | run01:EGFR-SEED-05.03; run02:EGFR_WT_INHIB_063 | retained_strategy_id | EGFR_WT_INHIB_058 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C050 | concrete | quinazoline C6-alkoxy -> identical C7-alkoxy; substituent relocation | run00, run01, run02 | run01:EGFR-SEED-20.02; run02:EGFR_WT_INHIB_054; run00:EGFR-SEED-20.01 | retained_strategy_id | EGFR_WT_INHIB_059 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C051 | concrete | quinazoline C6-attached solvent tail -> identical C7-attached tail; exit-vector relocation | run00, run02 | run00:EGFR-SEED-20.02; run02:EGFR_WT_INHIB_055 | retained_strategy_id | EGFR_WT_INHIB_060 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C052 | concrete | linear solvent-front tail -> singly branched tail; branching | run00, run01, run02 | run00:EGFR-SEED-13.03; run01:EGFR-SEED-13.03; run02:EGFR_WT_INHIB_065 | retained_strategy_id | EGFR_WT_INHIB_061 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C053 | concrete | quinazoline C6 alkoxy tail -> homolog with one added ethylene unit; side-chain extension | run02 | run02:EGFR_WT_INHIB_066 | retained_strategy_id | EGFR_WT_INHIB_062 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C054 | concrete | quinazoline C6 alkoxy tail -> homolog shortened by one ethylene unit; side-chain contraction | run02 | run02:EGFR_WT_INHIB_067 | retained_strategy_id | EGFR_WT_INHIB_063 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C055 | concrete | water-bridging ring N -> CH; water-network acceptor deletion | run02 | run02:EGFR_WT_INHIB_032; run02:EGFR_WT_INHIB_032 | retained_strategy_id | EGFR_WT_INHIB_064 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C056 | concrete | water-bridging ring N -> adjacent aza-regioisomer retaining the bridge; acceptor relocation | run02 | run02:EGFR_WT_INHIB_053; run02:EGFR_WT_INHIB_053 | retained_strategy_id | EGFR_WT_INHIB_065 | Distinct bounded operation retained at structural_rationale after source-level re-audit. |
| M-C057 | concrete | flexible noncovalent linker -> cyclic linker preserving endpoints; cyclization | run02 | run02:EGFR_WT_INHIB_033; run02:EGFR_WT_INHIB_033; run02:EGFR_WT_INHIB_033 | retained_strategy_id | EGFR_WT_INHIB_066 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C058 | concrete | flexible noncovalent linker -> homolog shortened by one atom; linker shortening | run00, run02 | run00:EGFR-SEED-18.01; run02:EGFR_WT_INHIB_034 | retained_strategy_id | EGFR_WT_INHIB_067 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C059 | concrete | flexible noncovalent linker -> homolog lengthened by one atom; linker lengthening | run00, run02 | run00:EGFR-SEED-18.02; run02:EGFR_WT_INHIB_035 | retained_strategy_id | EGFR_WT_INHIB_068 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C060 | concrete | noncovalent linker ether O -> CH2 at fixed attachments; linker atom replacement | run02 | run02:EGFR_WT_INHIB_036 | retained_strategy_id | EGFR_WT_INHIB_069 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C061 | concrete | rotatable linker single bond -> E-alkene at fixed attachments; bond-order editing | run01, run02 | run01:EGFR-SEED-18.04; run02:EGFR_WT_INHIB_037 | retained_strategy_id | EGFR_WT_INHIB_070 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C062 | concrete | R-pyrrolidine Cys797-warhead spacer -> S-pyrrolidine enantiomer; stereochemical inversion | run00, run01, run02 | run00:EGFR_WT_INHIB_017; run00:EGFR_WT_INHIB_017; run01:EGFR_WT_INHIB_026; run01:EGFR_WT_INHIB_026; run02:EGFR_WT_INHIB_038; run02:EGFR_WT_INHIB_038 | retained_strategy_id | EGFR_WT_INHIB_071 | Distinct bounded operation retained at covalent_engagement_proxy after source-level re-audit. |
| M-C063 | concrete | achiral EGFR-facing side-chain carbon -> S-configured substituted carbon; stereocenter installation | run01, run02 | run02:EGFR_WT_INHIB_039; run01:EGFR-SEED-19.02 | retained_strategy_id | EGFR_WT_INHIB_072 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C064 | concrete | piperidine Cys797-warhead spacer -> S-pyrrolidine spacer at fixed attachments; ring contraction | run01, run02 | run01:EGFR_WT_INHIB_024; run01:EGFR_WT_INHIB_024; run02:EGFR_WT_INHIB_040 | retained_strategy_id | EGFR_WT_INHIB_073 | Distinct bounded operation retained at covalent_engagement_proxy after source-level re-audit. |
| M-C065 | concrete | Cys797-directed saturated amide -> E-acrylamide at the same attachment; electrophile installation | run00, run01, run02 | run00:EGFR_WT_INHIB_014; run00:EGFR_WT_INHIB_014; run01:EGFR_WT_INHIB_027; run02:EGFR_WT_INHIB_043 | retained_strategy_id | EGFR_WT_INHIB_074 | Distinct bounded operation retained at covalent_engagement_proxy after source-level re-audit. |
| M-C066 | concrete | Cys797-directed acrylamide -> saturated amide at the same attachment; warhead deletion | run00, run01, run02 | run00:EGFR-SEED-11.01; run01:EGFR_WT_INHIB_031; run01:EGFR_WT_INHIB_031; run01:EGFR_WT_INHIB_031; run02:EGFR_WT_INHIB_044; run02:EGFR_WT_INHIB_044 | retained_strategy_id | EGFR_WT_INHIB_075 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C067 | concrete | Cys797-directed acrylamide -> propiolamide at the same attachment; warhead replacement | run00, run01, run02 | run00:EGFR_WT_INHIB_015; run00:EGFR_WT_INHIB_015; run01:EGFR_WT_INHIB_028; run01:EGFR_WT_INHIB_028; run02:EGFR_WT_INHIB_045; run02:EGFR_WT_INHIB_045 | retained_strategy_id | EGFR_WT_INHIB_076 | Distinct bounded operation retained at covalent_engagement_proxy after source-level re-audit. |
| M-C068 | concrete | Cys797-directed propiolamide -> E-acrylamide at the same attachment; warhead replacement | run02 | run02:EGFR_WT_INHIB_046 | retained_strategy_id | EGFR_WT_INHIB_077 | Distinct bounded operation retained at covalent_engagement_proxy after source-level re-audit. |
| M-C069 | concrete | Cys797-directed acrylamide -> vinylpyridine electrophile; warhead replacement | run00 | run00:EGFR_WT_INHIB_016 | retained_strategy_id | EGFR_WT_INHIB_078 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C070 | concrete | Cys797-directed acrylamide alpha-H -> alpha-F; warhead fluorination | run01 | run01:EGFR_WT_INHIB_029 | retained_strategy_id | EGFR_WT_INHIB_079 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C071 | concrete | Cys797-directed acrylamide beta-H -> beta-F; warhead fluorination | run01 | run01:EGFR_WT_INHIB_033 | retained_strategy_id | EGFR_WT_INHIB_080 | Distinct bounded operation retained at medicinal_chemistry_heuristic after source-level re-audit. |
| M-C072 | concrete | Cys797-directed acrylamide -> 3-aminopropanamide cysteine-trap motif; warhead replacement | run01 | run01:EGFR_WT_INHIB_030 | retained_strategy_id | EGFR_WT_INHIB_081 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C073 | concrete | Cys797-directed acrylamide -> acrylate at fixed alkene geometry; warhead heteroatom replacement | run02 | run02:EGFR_WT_INHIB_047; run02:EGFR_WT_INHIB_047 | retained_strategy_id | EGFR_WT_INHIB_082 | Distinct bounded operation retained at covalent_engagement_proxy after source-level re-audit. |
| M-C074 | concrete | Cys797-warhead linker -> homolog shortened by one atom; linker shortening | run00, run02 | run00:EGFR-SEED-10.01; run02:EGFR_WT_INHIB_048 | retained_strategy_id | EGFR_WT_INHIB_083 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C075 | concrete | Cys797-warhead linker -> homolog lengthened by one atom; linker lengthening | run00, run02 | run00:EGFR-SEED-10.02; run02:EGFR_WT_INHIB_049 | retained_strategy_id | EGFR_WT_INHIB_084 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C076 | concrete | Cys797-warhead linker ether O -> CH2 at fixed attachments; linker atom replacement | run02 | run02:EGFR_WT_INHIB_050 | retained_strategy_id | EGFR_WT_INHIB_085 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C077 | concrete | linear Cys797-warhead linker -> singly branched linker at fixed endpoints; branching | run00, run01, run02 | run00:EGFR-SEED-10.04; run01:EGFR-SEED-10.04; run02:EGFR_WT_INHIB_051 | retained_strategy_id | EGFR_WT_INHIB_086 | Distinct bounded operation retained at mechanistic_hypothesis after source-level re-audit. |
| M-C078 | concrete | flexible Cys797-warhead linker -> cyclic constrained linker preserving endpoints; cyclization | run00, run01, run02 | run00:EGFR-SEED-10.05; run01:EGFR-SEED-18.06; run02:EGFR_WT_INHIB_052 | retained_strategy_id | EGFR_WT_INHIB_087 | Distinct bounded operation retained at covalent_engagement_proxy after source-level re-audit. |
| M-C079 | concrete | piperidine Cys797-warhead spacer -> R-pyrrolidine spacer at fixed attachments; ring contraction | run01, run02 | run01:EGFR_WT_INHIB_024; run01:EGFR_WT_INHIB_024; run02:EGFR_WT_INHIB_040 | excluded_mechanistically_indefensible | direction not defensible | R configuration was the unfavorable contraction outcome in the examined WT series |
| M-C080 | concrete | 2-aminopyrimidine exocyclic NH2 -> H; hinge-donor deletion | run00, run01, run02 | run00:EGFR-SEED-01.03; run00:EGFR-SEED-02.05; run00:EGFR-SEED-14.03; run01:EGFR-SEED-02.05; run02:EGFR-SEED-02.05 | excluded_mechanistically_indefensible | direction not defensible | removes a supported hinge donor without a compensating interaction |
| M-C081 | concrete | hinge-core CH -> ring N in an otherwise unspecified aza core; generic acceptor installation | run00, run01, run02 | run00:EGFR-SEED-02.01; run00:EGFR-SEED-03.01; run01:EGFR-SEED-01.02; run02:EGFR_WT_INHIB_011; run02:EGFR_WT_INHIB_011 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C082 | concrete | Met793-facing hinge-core ring N -> CH; principal acceptor deletion | run00, run01, run02 | run00:EGFR-SEED-02.02; run01:EGFR-SEED-01.03; run01:EGFR-SEED-02.02; run02:EGFR-SEED-01.03 | excluded_mechanistically_indefensible | direction not defensible | removes the principal Met793-directed acceptor in the stated motifs |
| M-C083 | concrete | heteroaryl hinge core with a Met793 acceptor -> quinazoline-like core retaining that acceptor; open-ended core replacement | run02 | run02:EGFR_WT_INHIB_010 | excluded_evidence_unverified | no qualifying support | target class remained broader than a single normalized operation after named scaffold hops were registered |
| M-C084 | concrete | hinge core lacking a Met793 acceptor -> unspecified aza-heteroaryl core adding one acceptor; open-ended core replacement | run02 | run02:EGFR_WT_INHIB_057 | excluded_evidence_unverified | no qualifying support | target class remained broader than a single normalized operation after named scaffold hops were registered |
| M-C085 | concrete | 2-aminopyrimidine NH2 -> N-acetylamino; donor masking | run00, run01 | run00:EGFR-SEED-02.06; run01:EGFR-SEED-03.02 | excluded_mechanistically_indefensible | direction not defensible | masks the supported hinge donor without a verified compensating geometry |
| M-C086 | concrete | 2-aminopyrimidine NH2 -> N,N-dimethylamino; donor masking | run01, run02 | run01:EGFR-SEED-02.06; run02:EGFR-SEED-02.06 | excluded_mechanistically_indefensible | direction not defensible | removes hinge-donor capacity and no compensating WT interaction was verified |
| M-C087 | concrete | 2-aminopyrimidine NH2 -> N-methylamino; exocyclic donor electronic editing | run00 | run00:EGFR-SEED-03.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C088 | concrete | pyrimidinone C=O -> thiopyrimidinone C=S; exocyclic acceptor replacement | run00 | run00:EGFR-SEED-03.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C089 | concrete | 2-aminopyridine -> 2-aminopyrimidine; ring CH-to-N state-control edit | run01, run02 | run01:EGFR-SEED-03.01; run02:EGFR-SEED-03.01 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C090 | concrete | 2-aminopyridine NH2 -> 2-methoxypyridine OMe; donor replacement | run02 | run02:EGFR-SEED-03.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C091 | concrete | hinge aza-heteroaryl H adjacent to ring N -> F; local electronic substitution | run00, run01, run02 | run00:EGFR-SEED-03.04; run01:EGFR-SEED-03.03; run02:EGFR-SEED-03.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C092 | concrete | pocket-facing isopropyl -> ethyl; hydrophobe contraction | run00 | run00:EGFR-SEED-04.05 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C093 | concrete | 2-fluoro-3,4-dichloroaniline -> 2-fluoro-3-chloroaniline; chlorine deletion | run00 | run00:EGFR-SEED-04.08; run00:EGFR-SEED-07.05 | excluded_mechanistically_indefensible | direction not defensible | reverse of the binding-favored chlorination in the examined WT series |
| M-C094 | concrete | pocket-facing aniline 3-Br -> 3-Cl; halogen contraction | run01 | run01:EGFR-SEED-04.05; run01:EGFR-SEED-07.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C095 | concrete | pocket-facing aniline H -> F; fluorination | run01 | run01:EGFR-SEED-04.07 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C096 | concrete | pocket-facing aniline F -> H; defluorination | run01 | run01:EGFR-SEED-04.08 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C097 | concrete | 3-chloro-4-fluorophenylamino -> 3-chloropyridin-4-ylamino; phenyl-to-pyridyl replacement | run00 | run00:EGFR-SEED-04.09 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C098 | concrete | 4-anilinoquinazoline C7-H -> C7-NH2; amino installation | run00 | run00:EGFR-SEED-05.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C099 | concrete | 4-anilinoquinazoline C7-OMe -> C7-NH2; alkoxy-to-amino replacement | run00 | run00:EGFR-SEED-05.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C100 | concrete | 4-anilinoquinazoline C7-OMe -> C7-H; methoxy deletion | run00, run01, run02 | run00:EGFR-SEED-05.05; run00:EGFR-DISC-010; run01:EGFR-SEED-05.05; run02:EGFR-SEED-05.05 | excluded_mechanistically_indefensible | direction not defensible | the examined WT series reported a potency loss after C7-methoxy deletion |
| M-C101 | concrete | C6-(2-hydroxyethoxy) -> C6-(3-hydroxypropoxy); side-chain extension | run00 | run00:EGFR-SEED-05.06; run00:EGFR-SEED-13.01 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C102 | concrete | C6-(3-hydroxypropoxy) -> C6-(2-hydroxyethoxy); side-chain contraction | run00 | run00:EGFR-SEED-05.07; run00:EGFR-SEED-13.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C103 | concrete | C6 aminoalkoxy tail -> shorter C6 alkoxy or aminoalkoxy tail; side-chain contraction | run01 | run01:EGFR-SEED-05.07; run01:EGFR-SEED-13.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C104 | concrete | pocket-facing phenyl -> pyridyl while preserving attachment vectors; ring replacement | run00, run01, run02 | run00:EGFR-SEED-06.01; run01:EGFR-SEED-06.01; run02:EGFR-SEED-06.01 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C105 | concrete | pocket-facing phenyl -> cyclohexenyl while preserving attachment vectors; partial-saturation replacement | run00, run01, run02 | run00:EGFR-SEED-06.02; run01:EGFR-SEED-06.02; run02:EGFR-SEED-06.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C106 | concrete | pocket-facing phenyl -> naphthyl while preserving attachment vectors; fused-ring replacement | run00, run01, run02 | run00:EGFR-SEED-06.03; run01:EGFR-SEED-06.03; run02:EGFR-SEED-06.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C107 | concrete | 1,4-disubstituted pocket phenyl -> bicyclo[1.1.1]pentane vector mimic; bicyclic replacement | run00, run02 | run00:EGFR-SEED-06.04; run02:EGFR-SEED-06.04 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C108 | concrete | pocket-facing phenyl -> bicyclo[2.2.1]heptyl; bicyclic replacement | run01 | run01:EGFR-SEED-06.04 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C109 | concrete | 1,4-disubstituted pocket phenyl -> spiro[3.3]heptane vector mimic; spiro replacement | run00, run01, run02 | run00:EGFR-SEED-06.05; run01:EGFR-SEED-06.05; run02:EGFR-SEED-06.05 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C110 | concrete | Thr790-adjacent methyl -> ethyl at the same vector; hydrophobe growth | run00 | run00:EGFR-SEED-07.01 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C111 | concrete | Thr790-adjacent ethyl -> methyl at the same vector; hydrophobe contraction | run00 | run00:EGFR-SEED-07.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C112 | concrete | Cys797-directed acrylamide -> non-electrophilic hydrogen terminus; electrophile deletion | run00 | run00:EGFR-SEED-08.02 | excluded_mechanistically_indefensible | direction not defensible | removes the supported covalent contribution without retaining the local amide geometry |
| M-C113 | concrete | Cys797-directed cyanoacrylamide -> acrylamide; reversible-to-irreversible conversion | run01, run02 | run01:EGFR-SEED-08.04; run02:EGFR-SEED-08.04 | excluded_out_of_scope | outside WT scope | available evidence was mutation-specific or WT-sparing |
| M-C114 | concrete | Cys797-directed acrylamide -> cyanoacrylamide; irreversible-to-reversible conversion | run00, run01, run02 | run00:EGFR-SEED-08.05; run01:EGFR-SEED-08.05; run02:EGFR-SEED-08.05 | excluded_out_of_scope | outside WT scope | available evidence was mutation-specific or WT-sparing |
| M-C115 | concrete | Cys797-directed acrylamide alpha-H -> alpha-methyl; alpha-substitution | run00, run02 | run00:EGFR-SEED-09.01; run02:EGFR-SEED-09.01 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C116 | concrete | Cys797-directed acrylamide beta-H -> beta-methyl; beta-substitution | run00, run02 | run00:EGFR-SEED-09.02; run02:EGFR-SEED-09.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C117 | concrete | Cys797-directed acrylamide -> vinyl sulfonamide; warhead replacement | run00 | run00:EGFR-SEED-09.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C118 | concrete | Cys797-directed acrylamide carbonyl -> thioacrylamide thiocarbonyl; O-to-S replacement | run00 | run00:EGFR-SEED-09.04 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C119 | concrete | Cys797-directed acrylamide -> unspecified fluoro-olefin EWG pattern; electronic editing | run01 | run01:EGFR-SEED-09.03 | excluded_evidence_unverified | no qualifying support | operation remained broader than the separately retained alpha- and beta-fluoro edits |
| M-C120 | concrete | Cys797-directed acrylamide -> vinyl sulfone; warhead replacement | run01 | run01:EGFR-SEED-09.05 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C121 | concrete | Cys797-warhead linker CH2 -> O at the corresponding position; linker atom replacement | run00 | run00:EGFR-SEED-10.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C122 | concrete | Cys797-warhead linker O -> NH at the corresponding position; linker atom replacement | run01 | run01:EGFR-SEED-10.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C123 | concrete | Cys797-warhead pyrrolidine spacer -> piperidine spacer; ring expansion | run01 | run01:EGFR-SEED-10.02; run01:EGFR-DISC-007 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C124 | concrete | Cys797-warhead piperidine spacer -> azetidine spacer; ring contraction | run01 | run01:EGFR_WT_INHIB_025; run01:EGFR_WT_INHIB_025 | excluded_out_of_scope | outside WT scope | examined improvement evidence was not isolated for wild-type EGFR |
| M-C125 | concrete | warhead attached at spacer nitrogen -> alternative ring-carbon attachment; vector relocation | run00 | run00:EGFR-SEED-10.06 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C126 | concrete | quinazoline C6-attached Cys797 warhead -> identical C7-attached warhead; vector relocation | run01, run02 | run01:EGFR-SEED-10.06; run02:EGFR-SEED-10.06 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C127 | concrete | EAI045-like quinazolinone core -> fused quinazolinone core; allosteric scaffold replacement | run00 | run00:EGFR-SEED-12.01 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C128 | concrete | EAI045-like aryl methyl -> ethyl; allosteric growth | run00 | run00:EGFR-SEED-12.02 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C129 | concrete | EAI045-like aryl ethyl -> methyl; allosteric contraction | run00 | run00:EGFR-SEED-12.03 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C130 | concrete | EAI045-like phenyl H -> OH; allosteric polar edit | run00 | run00:EGFR-SEED-12.04 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C131 | concrete | EAI045-like flexible biaryl -> fused biaryl; allosteric restriction | run00 | run00:EGFR-SEED-12.05 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C132 | concrete | phenylglycine-like phenylglycine core -> alternative heterocycle; allosteric scaffold replacement | run01 | run01:EGFR-SEED-12.01 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C133 | concrete | phenylglycine-like aryl H -> larger hydrophobe; allosteric growth | run01 | run01:EGFR-SEED-12.02 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C134 | concrete | phenylglycine-like bulky substituent -> smaller substituent; allosteric contraction | run01 | run01:EGFR-SEED-12.03 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C135 | concrete | phenylglycine-like neutral heteroatom -> matched polar motif; allosteric polar edit | run01 | run01:EGFR-SEED-12.04 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C136 | concrete | phenylglycine-like flexible side chain -> cyclic side chain; allosteric restriction | run01 | run01:EGFR-SEED-12.05 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C137 | concrete | mutant-selective allosteric scaffold -> alternative scaffold; allosteric replacement | run02 | run02:EGFR-SEED-12.01 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C138 | concrete | mutant-selective allosteric pocket substituent -> larger substituent; allosteric growth | run02 | run02:EGFR-SEED-12.02 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C139 | concrete | mutant-selective allosteric pocket substituent -> smaller substituent; allosteric contraction | run02 | run02:EGFR-SEED-12.03 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C140 | concrete | mutant-selective allosteric polar group -> edited polar group; allosteric polar edit | run02 | run02:EGFR-SEED-12.04 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C141 | concrete | mutant-selective allosteric flexible ligand -> restricted analogue; allosteric restriction | run02 | run02:EGFR-SEED-12.05 | excluded_out_of_scope | outside WT scope | available examined evidence was mutant-selective or WT-sparing |
| M-C142 | concrete | solvent-front propoxy or alkyl tail -> hydroxyalkyl tail; polarity installation | run00, run01 | run00:EGFR-SEED-13.04; run01:EGFR-SEED-13.04 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C143 | concrete | pyridyl ring N -> positional-isomeric pyridyl N; acceptor relocation | run00, run01 | run00:EGFR-SEED-14.02; run01:EGFR-SEED-14.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C144 | concrete | phenolic OH -> OMe; donor masking | run00 | run00:EGFR-SEED-14.04 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C145 | concrete | phenolic OH -> primary sulfonamide; donor/acceptor bioisosteric replacement | run00 | run00:EGFR-SEED-14.05 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C146 | concrete | secondary aminoalkoxy NH -> N-methyl tertiary amine; donor masking | run01 | run01:EGFR-SEED-14.04 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C147 | concrete | carbonyl acceptor -> oxadiazole acceptor bioisostere; functional-group replacement | run01 | run01:EGFR-SEED-14.05 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C148 | concrete | quinoline C7-H -> C7-NH2 at a defined polar vector; donor installation | run02 | run02:EGFR-SEED-14.01 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C149 | concrete | 2-aminopyrimidine C2-NH2 -> C4-NH2 positional isomer; donor relocation | run02 | run02:EGFR-SEED-14.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C150 | concrete | 3-aminopyridine C3-NH2 -> C3-H; donor deletion | run02 | run02:EGFR-SEED-14.05 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C151 | concrete | anilino linker NH -> N-methyl anilino linker; donor masking | run02 | run02:EGFR-SEED-14.07 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C152 | concrete | pyridyl ring N -> N-methylpyridinium; acceptor masking and charge installation | run02 | run02:EGFR-SEED-14.08 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C153 | concrete | 2-aminopyrimidine C2-NH2 -> 2-hydroxypyrimidine C2-OH; donor bioisosteric replacement | run02 | run02:EGFR-SEED-14.09 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C154 | concrete | pyridyl ring N -> aligned phenyl nitrile; acceptor bioisosteric replacement | run02 | run02:EGFR-SEED-14.10 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C155 | concrete | buried aryl ether O -> CH2 at fixed attachments; heteroatom deletion | run00, run01, run02 | run00:EGFR-SEED-15.01; run01:EGFR-SEED-15.02; run02:EGFR-SEED-15.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C156 | concrete | buried aryl ether O -> S at fixed attachments; heteroatom replacement | run00 | run00:EGFR-SEED-15.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C157 | concrete | buried noninteracting ring N -> CH in an unspecified aza core; heteroatom deletion | run02 | run02:EGFR_WT_INHIB_012; run02:EGFR_WT_INHIB_012 | excluded_evidence_unverified | no qualifying support | specific 3-pyridyl-to-phenyl support did not justify the broader unspecified core edit |
| M-C158 | concrete | TAK-285-like water-facing ring N -> adjacent ring-N regioisomer; acceptor relocation | run00 | run00:EGFR-SEED-16.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C159 | concrete | quinazoline N3 -> adjacent ring-N positional isomer; water-network relocation | run01 | run01:EGFR-SEED-16.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C160 | concrete | water-facing hinge-region CH -> unspecified ring N; generic acceptor installation | run02 | run02:EGFR_WT_INHIB_031 | excluded_evidence_unverified | no qualifying support | specific named CH-to-N operations were retained instead of this open-ended target |
| M-C161 | concrete | water-facing pyridine N -> nitrile-bearing phenyl; acceptor replacement | run00 | run00:EGFR-SEED-16.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C162 | concrete | quinazoline N3 -> quinoline-3-carbonitrile; acceptor replacement | run01 | run01:EGFR-SEED-16.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C163 | concrete | water-bridging pyridyl N -> pyridone carbonyl; acceptor replacement | run02 | run02:EGFR-SEED-16.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C164 | concrete | TAK-285-like water-facing ring N -> CH; acceptor deletion | run00 | run00:EGFR-SEED-16.04 | excluded_mechanistically_indefensible | direction not defensible | removes an experimentally observed WT water-mediated interaction without compensating evidence |
| M-C165 | concrete | quinazoline N3 -> CH; water-network acceptor deletion | run01 | run01:EGFR-SEED-16.04 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C166 | concrete | pocket-facing C-H at a water site -> methyl; hydrophobe installation for water displacement | run00, run01, run02 | run00:EGFR-SEED-17.01; run01:EGFR-SEED-17.01; run02:EGFR-SEED-17.01 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C167 | concrete | pocket-facing methyl at a water site -> isopropyl; hydrophobe growth for water displacement | run00, run01 | run00:EGFR-SEED-17.02; run01:EGFR-SEED-17.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C168 | concrete | pocket-facing methyl at a water site -> ethyl; hydrophobe growth for water displacement | run02 | run02:EGFR-SEED-17.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C169 | concrete | noncovalent linker CH2 -> O at fixed attachments; linker atom replacement | run00 | run00:EGFR-SEED-18.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C170 | concrete | aminoalkoxy linker O -> NH at fixed attachments; linker atom replacement | run01 | run01:EGFR-SEED-18.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C171 | concrete | quinazoline-salicyl CH2-NH linker -> CO-NH linker; linker electronic edit | run00 | run00:EGFR-SEED-18.04; run00:EGFR-DISC-014 | excluded_mechanistically_indefensible | direction not defensible | examined WT enzyme SAR showed no material potency advantage |
| M-C172 | concrete | acyclic solvent-front aminoalkyl linker -> small cyclic amine linker; cyclization | run00 | run00:EGFR-SEED-18.05 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C173 | concrete | three-carbon aminoalkoxy linker -> two-carbon linker; shortening | run01 | run01:EGFR-SEED-18.01 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C174 | concrete | two-carbon aminoalkoxy linker -> three-carbon linker; lengthening | run01 | run01:EGFR-SEED-18.02 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C175 | concrete | achiral cyclic Cys797 spacer -> configured carbon-substituted pyrrolidine; stereocenter installation | run00 | run00:EGFR-SEED-19.02 | excluded_evidence_unverified | no qualifying support | topology and stereocenter effects were not isolated |
| M-C176 | concrete | freely rotating biaryl -> configurationally stable atropisomer; atropisomer control | run00, run01 | run00:EGFR-SEED-19.03; run01:EGFR-SEED-19.03 | excluded_out_of_scope | outside WT scope | examined applications were not transferable to WT-EGFR activity |
| M-C177 | concrete | 2-monosubstituted biaryl -> 2,2-dimethyl stable atropisomer; atropisomer-control substitution | run02 | run02:EGFR-SEED-19.03 | excluded_out_of_scope | outside WT scope | no transferable WT-EGFR support was verified |
| M-C178 | concrete | flexible aryl-linker-aryl motif -> fused or bridged rigid analogue; rigidification | run00 | run00:EGFR-SEED-19.04 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C179 | concrete | quinazoline C7 substituent -> identical C6 substituent; reverse exit-vector relocation | run00 | run00:EGFR-SEED-20.01 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C180 | concrete | quinazoline C5-H -> C5-OMe; peripheral methoxy installation | run01 | run01:EGFR-SEED-20.05 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C181 | concrete | quinazoline C8-H -> C8-OMe; peripheral methoxy installation | run01 | run01:EGFR-SEED-20.06 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C182 | concrete | 4-anilinoquinazoline-like core -> tetrahydropyridothieno[2,3-d]pyrimidine; scaffold hop | run01 | run01:EGFR-SEED-21.03 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C183 | concrete | 4-anilinoquinazoline fused core -> 4-arylaminopyrimidine monocycle; deannulation | run00 | run00:EGFR-DISC-007 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C184 | concrete | quinazoline-like six-membered fused system -> pyrimidoazepine-like seven-membered system; ring expansion | run00 | run00:EGFR-DISC-008 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C185 | concrete | monocyclic aza-hinge core -> unspecified fused bicyclic aza-hinge core; ring fusion | run02 | run02:EGFR_WT_INHIB_056 | excluded_evidence_unverified | no qualifying support | named fused-core operations were retained instead of this open target |
| M-C186 | concrete | fused six-membered aza-hinge ring -> five-membered fused ring; ring contraction | run02 | run02:EGFR-DISC-009 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |
| M-C187 | concrete | five-membered fused aza-hinge ring -> six-membered fused ring; ring expansion | run02 | run02:EGFR-DISC-010 | excluded_evidence_unverified | no qualifying support | exact+family+mechanism searched; no qualifying support |

## 2. Compact merged evidence

| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --- | --- | --- | --- | --- | --- |
| S01 | [S01] Morese PA et al. Factors affecting irreversible inhibition of EGFR and influence of chirality on covalent binding. Commun Chem. 2025;8:111. DOI: 10.1038/s42004-025-01501-6. | [S01] Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry. | full-text examined | EGFR_WT_INHIB_002, EGFR_WT_INHIB_003, EGFR_WT_INHIB_006, EGFR_WT_INHIB_008, EGFR_WT_INHIB_009, EGFR_WT_INHIB_020, EGFR_WT_INHIB_021, EGFR_WT_INHIB_022, EGFR_WT_INHIB_025, EGFR_WT_INHIB_029, EGFR_WT_INHIB_038, EGFR_WT_INHIB_039, EGFR_WT_INHIB_052, EGFR_WT_INHIB_053, EGFR_WT_INHIB_054, EGFR_WT_INHIB_055, EGFR_WT_INHIB_057, EGFR_WT_INHIB_058, EGFR_WT_INHIB_059, EGFR_WT_INHIB_060, EGFR_WT_INHIB_061, EGFR_WT_INHIB_062, EGFR_WT_INHIB_063, EGFR_WT_INHIB_071, EGFR_WT_INHIB_072, EGFR_WT_INHIB_073, EGFR_WT_INHIB_074, EGFR_WT_INHIB_075, EGFR_WT_INHIB_076, EGFR_WT_INHIB_077, EGFR_WT_INHIB_082, EGFR_WT_INHIB_083, EGFR_WT_INHIB_084, EGFR_WT_INHIB_085, EGFR_WT_INHIB_086, EGFR_WT_INHIB_087 | TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned. |
| S02 | [S02] Aertgeerts K et al. Structural Analysis of the Mechanism of Inhibition and Allosteric Activation of the Kinase Domain of HER2 Protein. J Biol Chem. 2011;286:18756-18765. DOI: 10.1074/jbc.M110.206193. | [S02] Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose. | full-text examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_002, EGFR_WT_INHIB_004, EGFR_WT_INHIB_005, EGFR_WT_INHIB_006, EGFR_WT_INHIB_007, EGFR_WT_INHIB_011, EGFR_WT_INHIB_013, EGFR_WT_INHIB_019, EGFR_WT_INHIB_027, EGFR_WT_INHIB_028, EGFR_WT_INHIB_030, EGFR_WT_INHIB_064, EGFR_WT_INHIB_065 | Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2. |
| S03 | [S03] Stamos J, Sliwkowski MX, Eigenbrot C. Structure of the epidermal growth factor receptor kinase domain alone and in complex with a 4-anilinoquinazoline inhibitor. J Biol Chem. 2002;277:46265-46272. DOI: 10.1074/jbc.M207135200. | [S03] Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors. | abstract/figure examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_002, EGFR_WT_INHIB_005, EGFR_WT_INHIB_007, EGFR_WT_INHIB_010, EGFR_WT_INHIB_011, EGFR_WT_INHIB_016, EGFR_WT_INHIB_023, EGFR_WT_INHIB_026, EGFR_WT_INHIB_027, EGFR_WT_INHIB_028 | Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit. |
| S04 | [S04] Wood ER et al. A unique structure for epidermal growth factor receptor bound to GW572016 (lapatinib). Cancer Res. 2004;64:6652-6659. DOI: 10.1158/0008-5472.CAN-04-1168. | [S04] Primary structural article; experimental wild-type EGFR-lapatinib inactive-state complex supports alpha-C-out back-pocket accommodation and the extended benzyloxy vector. | abstract/figure examined | EGFR_WT_INHIB_002, EGFR_WT_INHIB_004, EGFR_WT_INHIB_031, EGFR_WT_INHIB_032, EGFR_WT_INHIB_033 | Structure and conformational rationale only; back-pocket growth or contraction remains series- and conformation-dependent. |
| S05 | [S05] Park JH et al. Erlotinib binds both inactive and active conformations of the EGFR tyrosine kinase domain. Biochem J. 2012;448:417-423. DOI: 10.1042/BJ20121513. | [S05] Primary structural/binding article; EGFR active/inactive conformational compatibility and hinge-region water geometry support conformation-aware polar-network editing. | abstract/figure examined | EGFR_WT_INHIB_004, EGFR_WT_INHIB_005, EGFR_WT_INHIB_006, EGFR_WT_INHIB_010, EGFR_WT_INHIB_064, EGFR_WT_INHIB_065 | Some structures use C797S; geometry is treated as transferable, not direct wild-type inhibition evidence. |
| S06 | [S06] Solca F et al. Target Binding Properties and Cellular Activity of Afatinib (BIBW 2992), an Irreversible ErbB Family Blocker. J Pharmacol Exp Ther. 2012;343:342-350. DOI: 10.1124/jpet.112.197756. | [S06] Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator. | abstract/figure examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_008, EGFR_WT_INHIB_009, EGFR_WT_INHIB_038, EGFR_WT_INHIB_039, EGFR_WT_INHIB_046, EGFR_WT_INHIB_047, EGFR_WT_INHIB_050, EGFR_WT_INHIB_051, EGFR_WT_INHIB_052, EGFR_WT_INHIB_053, EGFR_WT_INHIB_054, EGFR_WT_INHIB_055, EGFR_WT_INHIB_056, EGFR_WT_INHIB_057, EGFR_WT_INHIB_058, EGFR_WT_INHIB_059, EGFR_WT_INHIB_060, EGFR_WT_INHIB_062, EGFR_WT_INHIB_063, EGFR_WT_INHIB_074, EGFR_WT_INHIB_075, EGFR_WT_INHIB_082 | Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified. |
| S07 | [S07] Li DD et al. Optimization of Substituted 6-Salicyl-4-Anilinoquinazoline Derivatives as Dual EGFR/HER2 Tyrosine Kinase Inhibitors. PLoS One. 2013;8:e69427. DOI: 10.1371/journal.pone.0069427. | [S07] Primary medicinal-chemistry article; human EGFR enzyme SAR supports salicyl ortho-hydroxyl, para-CF3 placement, halogen replacement, and meta-to-para CF3 relocation. | full-text examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_034, EGFR_WT_INHIB_035, EGFR_WT_INHIB_036, EGFR_WT_INHIB_037 | Series-specific SAR; full strict matched-pair construct, ATP, and condition fields were not all available for direct-evidence assignment, and docking claims were not treated as experimental structures. |
| S08 | [S08] Lu S et al. Synthesis, characterization, screening and docking analysis of 4-anilinoquinazoline derivatives as tyrosine kinase inhibitors. Eur J Med Chem. 2013;61:84-94. DOI: 10.1016/j.ejmech.2012.07.036. | [S08] Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families. | abstract/figure examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_003, EGFR_WT_INHIB_005, EGFR_WT_INHIB_009, EGFR_WT_INHIB_010, EGFR_WT_INHIB_016, EGFR_WT_INHIB_039, EGFR_WT_INHIB_040, EGFR_WT_INHIB_052, EGFR_WT_INHIB_053, EGFR_WT_INHIB_054, EGFR_WT_INHIB_055, EGFR_WT_INHIB_056 | Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose. |
| S09 | [S09] Zhang Q et al. Discovery of EGFR Selective 4,6-Disubstituted Pyrimidines from a Combinatorial Kinase-Directed Heterocycle Library. J Am Chem Soc. 2006. DOI: 10.1021/ja0567485. | [S09] Primary medicinal-chemistry article; enzymatically potent EGFR 4,6-disubstituted pyrimidines support the bounded vector-preserving pyrimidine scaffold-hop family. | abstract/figure examined | EGFR_WT_INHIB_007, EGFR_WT_INHIB_014 | Family-level support; no exact vector-matched quinazoline-to-pyrimidine matched pair was verified. |
| S10 | [S10] Bugge S et al. Structure-activity study leading to identification of a highly active thienopyrimidine based EGFR inhibitor. Eur J Med Chem. 2014;75:354-374. DOI: 10.1016/j.ejmech.2014.01.042.  [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0223523414000889?utm_source=chatgpt.com) | [S10] Primary medicinal-chemistry article; biochemical EGFR SAR and subnanomolar examples support the thieno[2,3-d]pyrimidine ring-fusion/scaffold family and stereochemistry-sensitive preorganization. | abstract/figure examined | EGFR_WT_INHIB_006, EGFR_WT_INHIB_007, EGFR_WT_INHIB_015, EGFR_WT_INHIB_072 | No exact pyrimidine-to-thienopyrimidine matched ring-fusion pair with all strict wild-type assay fields was verified. |
| S11 | [S11] Kumar M et al. Design and Synthesis of Non-Covalent Imidazo[1,2-a]quinoxaline-Based EGFR Inhibitors. Molecules. 2021;26:1490. DOI: 10.3390/molecules26051490. | [S11] Primary medicinal-chemistry article; biochemical wild-type EGFR inhibition supports the imidazo[1,2-a]quinoxaline bounded scaffold family. | abstract/figure examined | EGFR_WT_INHIB_007, EGFR_WT_INHIB_017 | No matched quinazoline-to-imidazoquinoxaline pair; scaffold hopping remains a family-level heuristic. |
| S12 | [S12] Abo Al-Hamd MG et al. Recruitment of hexahydroquinoline as anticancer scaffold targeting inhibition of wild and mutants EGFR. J Enzyme Inhib Med Chem. 2023;38. DOI: 10.1080/14756366.2023.2241674. | [S12] Primary medicinal-chemistry article; wild-type-EGFR-active hexahydroquinoline series supports partial core saturation as a bounded scaffold family. | abstract/figure examined | EGFR_WT_INHIB_007, EGFR_WT_INHIB_018 | No exact aromatic-core-to-hexahydroquinoline biochemical matched pair was verified. |
| S13 | [S13] Li M et al. Discovery of Potent EGFR Inhibitors With 6-Arylureido-4-anilinoquinazoline Derivatives. Front Pharmacol. 2021;12:647591. DOI: 10.3389/fphar.2021.647591. | [S13] Primary medicinal-chemistry article; EGFR enzyme SAR supports C6 arylurea extension and pocket-facing aniline halogen installation/growth families. | full-text examined | EGFR_WT_INHIB_002, EGFR_WT_INHIB_003, EGFR_WT_INHIB_023, EGFR_WT_INHIB_024, EGFR_WT_INHIB_041 | Binding mode was modeled rather than experimentally resolved; exact matched edits were not assigned direct evidence. |
| S14 | [S14] Hou W et al. Novel quinazoline derivatives bearing various 6-benzamide moieties as highly selective and potent EGFR inhibitors. Bioorg Med Chem. 2018;26:1740-1750. DOI: 10.1016/j.bmc.2018.02.022. | [S14] Primary medicinal-chemistry article; wild-type EGFR biochemical activity supports the C6-benzamide quinazoline family. | abstract/figure examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_045 | No verified isogenic C6-H-to-C6-benzamide matched pair with all assay conditions. |
| S15 | [S15] Hamed MM et al. 6-Aryl and heterocycle quinazoline derivatives as potent EGFR inhibitors with improved activity toward gefitinib-sensitive and -resistant tumor cell lines. ChemMedChem. 2013;8:1495-1504. DOI: 10.1002/cmdc.201300147.  [PubMed](https://pubmed.ncbi.nlm.nih.gov/23847159/?utm_source=chatgpt.com) | [S15] Primary medicinal-chemistry article; low-nanomolar wild-type EGFR inhibition supports bounded C6 phenyl, thienyl, and pyridyl installation families. | abstract/figure examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_042, EGFR_WT_INHIB_043, EGFR_WT_INHIB_044 | Family-level support; exact C6-H matched pairs and linkage effects were not fully verified. |
| S16 | [S16] Li DD et al. Discovery of 6-substituted 4-anilinoquinazolines with dioxygenated rings as novel EGFR tyrosine kinase inhibitors. Bioorg Med Chem Lett. 2012;22:5870-5875. DOI: 10.1016/j.bmcl.2012.07.079. | [S16] Primary medicinal-chemistry article; EGFR-active fused dioxygenated quinazoline series supports C6/C7 alkylenedioxy annulation. | abstract/figure examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_006, EGFR_WT_INHIB_048 | No exact open-chain-to-annulated wild-type biochemical matched pair was verified. |
| S17 | [S17] Qin X et al. Novel morpholin-3-one fused quinazoline derivatives as EGFR tyrosine kinase inhibitors. Bioorg Med Chem Lett. 2016;26:1571-1575. DOI: 10.1016/j.bmcl.2016.02.009.  [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0960894X16301123?utm_source=chatgpt.com) | [S17] Primary medicinal-chemistry article; EGFR-active morpholin-3-one-fused quinazoline series supports the bounded C6/C7 annulation operation. | abstract/figure examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_006, EGFR_WT_INHIB_049 | Abstract/figure only; no isolated unannulated-to-annulated matched pair was verified. |
| S18 | [S18] Wu J et al. Design, Synthesis, and Biological Evaluation of Novel Conformationally Constrained Inhibitors Targeting EGFR. ACS Med Chem Lett. 2013;4:974-978. DOI: 10.1021/ml4002437.  [American Chemical Society Publications](https://pubs.acs.org/doi/abs/10.1021/ml4002437?utm_source=chatgpt.com) | [S18] Primary medicinal-chemistry article; conformationally constrained EGFR inhibitor series supports linker cyclization and bounded linker-geometry optimization. | abstract/figure examined | EGFR_WT_INHIB_006, EGFR_WT_INHIB_066, EGFR_WT_INHIB_067, EGFR_WT_INHIB_068, EGFR_WT_INHIB_069, EGFR_WT_INHIB_070 | Family-level support; exact wild-type potency deltas were not verified for every linker edit. |
| S19 | [S19] Morese PA et al. Targeting Cytotoxic Agents through EGFR-Mediated Covalent Binding and Release. J Med Chem. 2023;66:12324-12341. DOI: 10.1021/acs.jmedchem.3c00845. | [S19] Primary article; wild-type EGFR TR-FRET inhibition and intact-protein adducts support acrylamide/acrylate classes and cyclic or length-tuned Cys797-linker geometry. | full-text examined | EGFR_WT_INHIB_008, EGFR_WT_INHIB_074, EGFR_WT_INHIB_075, EGFR_WT_INHIB_082, EGFR_WT_INHIB_083, EGFR_WT_INHIB_084, EGFR_WT_INHIB_085, EGFR_WT_INHIB_086, EGFR_WT_INHIB_087 | Payload-release/prodrug aspects were excluded; only direct EGFR-binding-relevant warhead and linker observations were used. |
| S20 | [S20] Pemberton N et al. Vinylpyridine as a Tunable Covalent Warhead Targeting C797 in EGFR. ACS Med Chem Lett. 2024. DOI: 10.1021/acsmedchemlett.3c00425. | [S20] Primary medicinal-chemistry article; experimental C797-targeting establishes vinylpyridine as a bounded alternative covalent-warhead class. | abstract/figure examined | EGFR_WT_INHIB_008, EGFR_WT_INHIB_078 | No exact acrylamide-to-vinylpyridine wild-type biochemical matched pair was verified; use is mechanistic. |
| S21 | [S21] Xia G et al. A Chemical Tuned Strategy to Develop Novel Irreversible EGFR-TK Inhibitors with Improved Safety and Pharmacokinetic Profiles. J Med Chem. 2014. DOI: 10.1021/jm5014659.  [American Chemical Society Publications](https://pubs.acs.org/doi/10.1021/jm5014659?utm_source=chatgpt.com) | [S21] Primary medicinal-chemistry article; fluoro-substituted olefins support alpha- and beta-fluoro tuning of EGFR-directed Michael acceptors. | abstract/figure examined | EGFR_WT_INHIB_008, EGFR_WT_INHIB_079, EGFR_WT_INHIB_080 | Exact wild-type parent-child biochemical comparisons were not independently verified; mapped as a warhead-family heuristic. |
| S22 | [S22] Schwartz PA et al. Covalent EGFR inhibitor analysis reveals importance of reversible interactions to potency and mechanisms of drug resistance. Proc Natl Acad Sci USA. 2014;111:173-178. DOI: 10.1073/pnas.1313733111. | [S22] Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency. | abstract/figure examined | EGFR_WT_INHIB_008, EGFR_WT_INHIB_074, EGFR_WT_INHIB_075, EGFR_WT_INHIB_076, EGFR_WT_INHIB_077, EGFR_WT_INHIB_078, EGFR_WT_INHIB_079, EGFR_WT_INHIB_080, EGFR_WT_INHIB_081, EGFR_WT_INHIB_082, EGFR_WT_INHIB_083, EGFR_WT_INHIB_084, EGFR_WT_INHIB_085, EGFR_WT_INHIB_086, EGFR_WT_INHIB_087 | Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation. |
| S23 | [S23] Todsaporn D et al. Discovery of Novel EGFR Inhibitor Targeting Wild-Type and T790M/L858R Mutant. Molecules. 2023;28:3014. DOI: 10.3390/molecules28073014. | [S23] Primary medicinal-chemistry article; biochemical wild-type EGFR inhibition and a modeled Met793-compatible pose support alternate hinge chemotypes and the 2-aminopyrimidine hypothesis. | abstract/figure examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_007, EGFR_WT_INHIB_012, EGFR_WT_INHIB_018 | Pose is modeled and no exact C2-H-to-C2-NH2 matched pair was verified; mutant results were not used as wild-type evidence. |
| S24 | [S24] Wu CH et al. Design and Synthesis of Tetrahydropyridothieno[2,3-d]pyrimidine Scaffold Based EGFR Kinase Inhibitors: The Role of Side Chain Chirality and Michael Acceptor Group for Maximal Potency. J Med Chem. 2010;53:7316-7326. DOI: 10.1021/jm100607r. | [S24] Primary medicinal-chemistry article; EGFR enzyme SAR supports stereochemistry-sensitive side-chain preorganization and Michael-acceptor installation. | abstract/figure examined | EGFR_WT_INHIB_006, EGFR_WT_INHIB_008, EGFR_WT_INHIB_072, EGFR_WT_INHIB_074 | Exact wild-type construct/conditions and isolated transformations were not fully verified; used at family level. |
| S25 | [S25] Carmi C et al. Irreversible Inhibition of Epidermal Growth Factor Receptor Activity by 3-Aminopropanamides. J Med Chem. 2012;55:2251-2264. DOI: 10.1021/jm201507x.  [American Chemical Society Publications](https://pubs.acs.org/doi/10.1021/jm201507x?utm_source=chatgpt.com) | [S25] Primary medicinal-chemistry article; defines the 3-aminopropanamide irreversible-EGFR inhibitor family. | abstract/figure examined | EGFR_WT_INHIB_008, EGFR_WT_INHIB_081 | Available evidence is not an exact wild-type acrylamide-to-3-aminopropanamide biochemical matched edit; mechanism remains a hypothesis. |
| S26 | [S26] Huang Y, Rizzo RC. A Water-Based Mechanism of Specificity and Resistance for Lapatinib with ErbB Family Kinases. Biochemistry. 2012;51:2390-2406. DOI: 10.1021/bi2016553.  [PubMed](https://pubmed.ncbi.nlm.nih.gov/22352796/?utm_source=chatgpt.com) | [S26] Primary computational mechanistic article; molecular dynamics and free-energy analysis identify a defined lapatinib/ErbB binding-site water network relevant to preserving or reorganizing productive water-mediated polarity. | abstract/figure examined | EGFR_WT_INHIB_005, EGFR_WT_INHIB_064, EGFR_WT_INHIB_065 | Does not establish an energetically unfavorable water or a direct matched-edit potency gain. |
| S27 | [S27] Zhu SJ et al. Structural insights into drug development strategy targeting EGFR T790M/C797S. Oncotarget. 2018;9:13652-13665. DOI: 10.18632/oncotarget.24113. | [S27] Primary structural/SAR article; purine-like inhibitor structures support a conserved Leu718/Val726/Leu844 hydrophobic-clamp size preference, including isopropyl-to-cyclopentyl growth. | full-text examined | EGFR_WT_INHIB_002, EGFR_WT_INHIB_030 | Structures are mutant EGFR; only demonstrably conserved geometry is transferred, and mutant potency is not used as wild-type potency evidence. |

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
      "strategy_name": "Preserve Met793 hinge geometry during ATP-site core redesign",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "hinge_pharmacophore_redesign",
      "required_motif": [
        "ATP-site heteroaryl hinge-binding core"
      ],
      "edit_instruction": "Redesign the core so a binding-competent neutral donor or acceptor remains aligned with the Met793 backbone while the established pocket vectors are retained.",
      "property_liability_or_mechanism": [
        "Met793_hinge_recognition",
        "core_orientation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "a wild-type EGFR pose defines the hinge-facing edge and the principal exit vectors"
      ],
      "preserve_constraints": [
        "preserve the Met793-facing vector",
        "preserve hydrophobic-pocket and solvent-front attachment identities"
      ],
      "expected_directional_changes": [
        "satisfy_Met793_hinge_geometry",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss",
        "tautomer_shift"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "4-anilinoquinazoline hinge pharmacophore",
          "to": "vector-matched aza-heteroaryl hinge pharmacophore"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_002",
      "strategy_name": "Optimize the wild-type Thr790-adjacent hydrophobic vector",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "gatekeeper_pocket_vector_optimization",
      "required_motif": [
        "ATP-site substituent directed beside wild-type Thr790"
      ],
      "edit_instruction": "Change size, shape, or regiochemistry only along the structurally supported Thr790-adjacent hydrophobic vector.",
      "property_liability_or_mechanism": [
        "gatekeeper_adjacent_occupancy",
        "hydrophobic_shape_complementarity"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the selected substituent projects into a defined wild-type EGFR hydrophobic region"
      ],
      "preserve_constraints": [
        "preserve the Met793 hinge anchor",
        "preserve the pocket-facing attachment atom"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "steric_clash",
        "selectivity_loss",
        "solubility_loss"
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
      "strategy_name": "Tune validated quinazoline C6 and C7 peripheral exit vectors",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "peripheral_exit_vector_optimization",
      "required_motif": [
        "quinazoline-family core with an experimentally used C6 or C7 exit vector"
      ],
      "edit_instruction": "Install, replace, resize, or relocate one peripheral substituent only at the scaffold-specific C6 or C7 vector supported by wild-type EGFR chemistry or structure.",
      "property_liability_or_mechanism": [
        "peripheral_pocket_occupancy",
        "solvent_front_geometry"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the exact quinazoline position and direction are experimentally anchored"
      ],
      "preserve_constraints": [
        "preserve hinge nitrogens",
        "preserve the aniline-equivalent vector"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "7-H-4-anilinoquinazoline",
          "to": "7-methoxy-4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_004",
      "strategy_name": "Exploit a supported inactive-state wild-type EGFR back pocket",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "inactive_state_back_pocket_extension",
      "required_motif": [
        "ATP-site inhibitor with an aryl vector toward the alpha-C-adjacent back pocket"
      ],
      "edit_instruction": "Extend or contract the established back-pocket vector only when the core can support an inactive wild-type EGFR conformation.",
      "property_liability_or_mechanism": [
        "inactive_conformation_stabilization",
        "back_pocket_occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "an experimental wild-type inactive-state structure supports the same core orientation"
      ],
      "preserve_constraints": [
        "preserve hinge contacts",
        "preserve the back-pocket attachment vector"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "aniline para-alkoxy substituent",
          "to": "aniline para-benzyloxy substituent"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_005",
      "strategy_name": "Preserve productive direct and water-mediated polar networks",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "polar_interaction_network_design",
      "required_motif": [
        "ATP-site polar atom near a structurally resolved wild-type EGFR interaction network"
      ],
      "edit_instruction": "Retain, install, relocate, or delete one polar atom only when the resulting geometry preserves a productive direct or water-mediated network and avoids buried unsatisfied polarity.",
      "property_liability_or_mechanism": [
        "direct_hydrogen_bonding",
        "water_mediated_recognition"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "a wild-type or demonstrably transferable EGFR structure identifies the participating site"
      ],
      "preserve_constraints": [
        "preserve the principal hinge anchor",
        "preserve neighboring hydrophobic packing"
      ],
      "expected_directional_changes": [
        "increase_wild_type_binding_affinity",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "desolvation_penalty",
        "tautomer_shift",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "water-facing heteroaryl C-H",
          "to": "water-facing heteroaryl N"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_006",
      "strategy_name": "Preorganize the EGFR-bound conformation",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "conformational_preorganization",
      "required_motif": [
        "flexible linker or stereochemistry-sensitive side chain in a supported EGFR pose"
      ],
      "edit_instruction": "Use one cyclization, bond, length, or stereochemical edit that lowers strain in the supported bound geometry without changing the pharmacophore endpoints.",
      "property_liability_or_mechanism": [
        "ligand_strain",
        "conformational_entropy"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the productive bound conformation and both linker endpoints are defined"
      ],
      "preserve_constraints": [
        "preserve attachment identities",
        "preserve relative exit vectors and required stereochemistry"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "flexible acyclic linker",
          "to": "cyclic linker with matched endpoints"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_007",
      "strategy_name": "Scaffold-hop while preserving hinge and exit-vector geometry",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "whole_core_scaffold_hopping",
      "required_motif": [
        "ATP-site pharmacophore with mapped hinge and substituent vectors"
      ],
      "edit_instruction": "Replace the core only with a named scaffold that reproduces the hinge atom geometry and the principal pocket and solvent exit vectors.",
      "property_liability_or_mechanism": [
        "core_topology_optimization",
        "binding_mode_preservation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the replacement can be aligned to a supported wild-type EGFR pharmacophore"
      ],
      "preserve_constraints": [
        "preserve hinge atom geometry",
        "preserve substituent attachment identities and relative vectors"
      ],
      "expected_directional_changes": [
        "satisfy_Met793_hinge_geometry",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss",
        "novelty_loss"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "quinazoline hinge core",
          "to": "vector-matched imidazo[1,2-a]quinoxaline hinge core"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_008",
      "strategy_name": "Co-optimize reversible recognition and wild-type Cys797 covalency",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "Cys797_covalent_design",
      "required_motif": [
        "ATP-site inhibitor with a validated wild-type Cys797-facing exit vector"
      ],
      "edit_instruction": "Tune warhead class and spacer geometry only after retaining a competent reversible complex and a productive Cys797 attack trajectory.",
      "property_liability_or_mechanism": [
        "Cys797_covalent_engagement",
        "reversible_encounter_complex_quality"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "wild-type Cys797 engagement or a wild-type structure supports the trajectory"
      ],
      "preserve_constraints": [
        "preserve Met793 and pocket contacts",
        "preserve the Cys797-facing attachment vector"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "off_target_covalency",
        "selectivity_loss",
        "reactive_metabolite_risk"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Cys797-facing saturated amide",
          "to": "geometry-matched E-acrylamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_009",
      "strategy_name": "Tune solvent-front tails at validated EGFR exit vectors",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "solvent_front_tail_optimization",
      "required_motif": [
        "solvent-exposed tail attached at a validated EGFR exit vector"
      ],
      "edit_instruction": "Change one tail feature while holding the buried core, attachment atom, and exit direction fixed.",
      "property_liability_or_mechanism": [
        "solvent_front_conformational_fit",
        "peripheral_solvation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the edited atoms remain solvent exposed in a supported EGFR pose"
      ],
      "preserve_constraints": [
        "preserve the core attachment atom",
        "preserve the buried ATP-site pharmacophore"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss",
        "hERG_risk"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "linear solvent-front tail",
          "to": "singly branched solvent-front tail"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_010",
      "strategy_name": "Insert quinazoline N3 into a 4-anilinoquinoline core",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "ring_CH_to_N_insertion",
      "required_motif": [
        "4-anilinoquinoline retaining N1 and C3-H"
      ],
      "edit_instruction": "Replace C3-H with N to form 4-anilinoquinazoline while retaining N1 and the C4 anilino vector.",
      "property_liability_or_mechanism": [
        "ATP_site_polar_network_completion",
        "Met793_hinge_anchor_preservation"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the supported pose retains the N1-to-Met793 geometry and permits N3-associated polarity"
      ],
      "preserve_constraints": [
        "preserve ring fusion",
        "preserve C4 attachment and pocket vectors"
      ],
      "expected_directional_changes": [
        "satisfy_Met793_hinge_geometry",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "desolvation_penalty",
        "basicity_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "4-anilinoquinoline",
          "to": "4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_011",
      "strategy_name": "Relocate a hinge-core nitrogen toward Met793",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "ring_N_relocation",
      "required_motif": [
        "aza-hinge core with a ring N at a nonproductive position"
      ],
      "edit_instruction": "Move the ring N to the neighboring nonequivalent position that aligns with the Met793 backbone while retaining the external attachments.",
      "property_liability_or_mechanism": [
        "misaligned_hinge_acceptor"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the aza-regioisomer preserves the intended ATP-site orientation"
      ],
      "preserve_constraints": [
        "preserve ring size",
        "preserve external attachment identities and vectors"
      ],
      "expected_directional_changes": [
        "satisfy_Met793_hinge_geometry",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "tautomer_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "aza core with N one position from the hinge vector",
          "to": "aza regioisomer with N aligned to Met793"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_012",
      "strategy_name": "Install a C2 amino donor on a pyrimidine hinge core",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "exocyclic_donor_installation",
      "required_motif": [
        "pyrimidine hinge core bearing C2-H"
      ],
      "edit_instruction": "Replace C2-H with C2-NH2 when the donor can complement the existing ring acceptor at the Met793 hinge.",
      "property_liability_or_mechanism": [
        "single_contact_hinge_recognition"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the C2-NH2 vector faces the Met793 carbonyl without steric conflict"
      ],
      "preserve_constraints": [
        "preserve the ring acceptor",
        "preserve pocket and solvent exit vectors"
      ],
      "expected_directional_changes": [
        "satisfy_Met793_hinge_geometry",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss",
        "tautomer_shift"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-H pyrimidine hinge binder",
          "to": "2-aminopyrimidine hinge binder"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_013",
      "strategy_name": "Replace a 4-anilinoquinazoline core with pyrrolo[3,2-d]pyrimidine",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "whole_core_replacement",
      "required_motif": [
        "4-anilinoquinazoline-like ATP-site core with mapped hinge and exit vectors"
      ],
      "edit_instruction": "Replace the core with pyrrolo[3,2-d]pyrimidine while mapping the Met793-facing acceptor and both major substituent vectors onto the new scaffold.",
      "property_liability_or_mechanism": [
        "core_scaffold_optimization"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the new scaffold reproduces the supported wild-type hinge and pocket geometry"
      ],
      "preserve_constraints": [
        "preserve attachment identities",
        "preserve relative hinge-to-pocket and hinge-to-solvent vectors"
      ],
      "expected_directional_changes": [
        "satisfy_Met793_hinge_geometry",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "novelty_loss"
      ],
      "risk_level": "medium",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "4-anilinoquinazoline core",
          "to": "pyrrolo[3,2-d]pyrimidine core with matched vectors"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_014",
      "strategy_name": "Replace a 4-anilinoquinazoline core with a 4,6-disubstituted pyrimidine",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "whole_core_replacement",
      "required_motif": [
        "4-anilinoquinazoline pharmacophore with two defined exit vectors"
      ],
      "edit_instruction": "Replace the fused core with a 4,6-disubstituted pyrimidine arranged to reproduce the hinge acceptor and both substituent vectors.",
      "property_liability_or_mechanism": [
        "vector_preserving_scaffold_hop"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the pyrimidine substitution pattern can reproduce the wild-type EGFR pharmacophore"
      ],
      "preserve_constraints": [
        "preserve substituent attachment identities",
        "preserve the Met793-facing acceptor"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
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
      "strategy_id": "EGFR_WT_INHIB_015",
      "strategy_name": "Fuse thiophene onto a pyrimidine hinge core",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "core_ring_fusion",
      "required_motif": [
        "disubstituted pyrimidine hinge core with fixed substituent vectors"
      ],
      "edit_instruction": "Fuse a thiophene ring to form thieno[2,3-d]pyrimidine while retaining the hinge-facing nitrogens and substituent attachment identities.",
      "property_liability_or_mechanism": [
        "core_preorganization",
        "hydrophobic_surface_expansion"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the fused topology preserves the intended wild-type hinge geometry"
      ],
      "preserve_constraints": [
        "preserve both substituent vectors",
        "preserve hinge acceptor placement"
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
          "to": "vector-matched thieno[2,3-d]pyrimidine"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_016",
      "strategy_name": "Remove a nonproductive 3-pyridyl nitrogen from the anilino vector",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "ring_N_to_CH_replacement",
      "required_motif": [
        "4-(3-pyridylamino)quinazoline with no supported interaction at the pyridyl N"
      ],
      "edit_instruction": "Replace the pyridyl N with CH to give the corresponding 3-phenylamino substituent without moving the attachment atom.",
      "property_liability_or_mechanism": [
        "buried_unsatisfied_polarity",
        "hydrophobic_pocket_recognition"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the ring N is not required for a direct or water-mediated EGFR interaction"
      ],
      "preserve_constraints": [
        "preserve aryl attachment position",
        "preserve quinazoline hinge geometry"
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
      "strategy_id": "EGFR_WT_INHIB_017",
      "strategy_name": "Replace quinazoline with imidazo[1,2-a]quinoxaline",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "whole_core_replacement",
      "required_motif": [
        "quinazoline-like ATP-site pharmacophore with mapped hinge and exit vectors"
      ],
      "edit_instruction": "Replace the quinazoline core with imidazo[1,2-a]quinoxaline while aligning the hinge acceptor and principal substituent vectors.",
      "property_liability_or_mechanism": [
        "core_topology_change"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the imidazoquinoxaline can reproduce the supported wild-type EGFR hinge geometry"
      ],
      "preserve_constraints": [
        "preserve hinge acceptor",
        "preserve principal attachment vectors"
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode",
        "satisfy_Met793_hinge_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "quinazoline hinge core",
          "to": "imidazo[1,2-a]quinoxaline hinge core"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_018",
      "strategy_name": "Partially saturate a quinoline-like EGFR core",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "partial_core_saturation",
      "required_motif": [
        "aromatic quinoline-like EGFR-binding core with mapped substituent attachments"
      ],
      "edit_instruction": "Partially saturate the carbocyclic portion to a hexahydroquinoline-like topology while retaining the hinge-recognition motif and attachment identities.",
      "property_liability_or_mechanism": [
        "excess_planarity",
        "three_dimensional_fit"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the hinge-recognition edge remains intact after partial saturation"
      ],
      "preserve_constraints": [
        "preserve hinge atoms",
        "preserve substituent attachment identities"
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "stereochemical_complexity",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "aromatic quinoline-like core",
          "to": "hexahydroquinoline-like partially saturated core"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_019",
      "strategy_name": "Insert a distal ring nitrogen at the Thr854 water vector",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water_network_acceptor_installation",
      "required_motif": [
        "pyrrolo[3,2-d]pyrimidine-like core with a distal ring CH aligned to the Thr854-associated water network"
      ],
      "edit_instruction": "Replace the distal water-facing ring CH with N while retaining the separate Met793-anchoring N and all substituent vectors.",
      "property_liability_or_mechanism": [
        "missed_water_mediated_stabilization"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the wild-type structure places the new N at the observed water-mediated vector"
      ],
      "preserve_constraints": [
        "preserve the Met793-facing acceptor",
        "preserve core substitution geometry"
      ],
      "expected_directional_changes": [
        "increase_wild_type_binding_affinity",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "distal-CH pyrrolo[3,2-d]pyrimidine",
          "to": "distal-N pyrrolo[3,2-d]pyrimidine"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_020",
      "strategy_name": "Relocate an aniline chlorine from C5 to C3",
      "strategy_tier": "core",
      "evidence_basis": "binding_proxy",
      "primary_edit_type": "substituent_positional_relocation",
      "required_motif": [
        "2-fluoro-5-chloroaniline attached to a wild-type-binding ATP-site core"
      ],
      "edit_instruction": "Move chlorine from aniline C5 to C3 while retaining the 2-fluoro group, aryl attachment, core, and other substituents.",
      "property_liability_or_mechanism": [
        "hydrophobic_pocket_regiochemistry"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the aniline occupies the canonical wild-type hydrophobic-pocket vector"
      ],
      "preserve_constraints": [
        "preserve the 2-fluoro substituent",
        "preserve the aniline-to-core bond"
      ],
      "expected_directional_changes": [
        "increase_wild_type_binding_affinity",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-fluoro-5-chloroaniline",
          "to": "2-fluoro-3-chloroaniline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_021",
      "strategy_name": "Relocate a 3-chloro-4-fluoro pattern to 2-fluoro-3-chloro",
      "strategy_tier": "core",
      "evidence_basis": "binding_proxy",
      "primary_edit_type": "halogen_pattern_relocation",
      "required_motif": [
        "3-chloro-4-fluorophenylamino pocket group"
      ],
      "edit_instruction": "Move the halogens to the 2-fluoro-3-chloro pattern while retaining the aryl-core attachment.",
      "property_liability_or_mechanism": [
        "wild_type_hydrophobic_pocket_shape"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the same aniline vector occupies the wild-type Thr790-adjacent region"
      ],
      "preserve_constraints": [
        "preserve aryl attachment",
        "preserve hinge geometry"
      ],
      "expected_directional_changes": [
        "increase_wild_type_binding_affinity",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "series_specific_SAR",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "3-chloro-4-fluorophenylamino",
          "to": "2-fluoro-3-chlorophenylamino"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_022",
      "strategy_name": "Install a second chlorine on 2-fluoro-3-chloroaniline",
      "strategy_tier": "core",
      "evidence_basis": "binding_proxy",
      "primary_edit_type": "chlorine_installation",
      "required_motif": [
        "2-fluoro-3-chloroaniline bearing C4-H"
      ],
      "edit_instruction": "Replace aniline C4-H with chlorine while retaining the 2-fluoro, 3-chloro, and attachment pattern.",
      "property_liability_or_mechanism": [
        "underfilled_hydrophobic_surface"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the C4 vector remains buried in the wild-type hydrophobic pocket"
      ],
      "preserve_constraints": [
        "preserve the aniline attachment atom",
        "preserve the hinge core"
      ],
      "expected_directional_changes": [
        "increase_wild_type_binding_affinity",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "solubility_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-fluoro-3-chloroaniline",
          "to": "2-fluoro-3,4-dichloroaniline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_023",
      "strategy_name": "Install chlorine at an aniline C3 pocket vector",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "chlorine_installation",
      "required_motif": [
        "4-anilino EGFR inhibitor with an unsubstituted pocket-facing C3 position"
      ],
      "edit_instruction": "Replace aniline C3-H with chlorine at the existing Thr790-adjacent vector.",
      "property_liability_or_mechanism": [
        "gatekeeper_adjacent_hydrophobic_occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the C3 position points into the wild-type hydrophobic pocket rather than solvent"
      ],
      "preserve_constraints": [
        "preserve aryl attachment",
        "preserve hinge-core orientation"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "selectivity_loss"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "3-H aniline",
          "to": "3-chloroaniline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_024",
      "strategy_name": "Replace an aniline C3 chlorine with bromine",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "halogen_size_growth",
      "required_motif": [
        "4-anilino EGFR inhibitor bearing pocket-facing C3-Cl"
      ],
      "edit_instruction": "Replace C3-Cl with C3-Br without moving the aryl attachment or other substituents.",
      "property_liability_or_mechanism": [
        "hydrophobic_pocket_volume_matching"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "additional steric volume is tolerated at the C3 vector"
      ],
      "preserve_constraints": [
        "preserve aryl regiochemistry",
        "preserve the hinge core"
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
          "from": "3-chloroaniline",
          "to": "3-bromoaniline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_025",
      "strategy_name": "Delete a crowded pocket-facing aniline chlorine",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "dehalogenation",
      "required_motif": [
        "pocket-facing chloroaniline substituent at a structurally crowded wild-type EGFR site"
      ],
      "edit_instruction": "Replace the selected chlorine with hydrogen only when the wild-type pose shows steric overfill at that exact carbon.",
      "property_liability_or_mechanism": [
        "gatekeeper_adjacent_steric_clash"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the chlorine is crowded and does not provide a required hydrophobic contact"
      ],
      "preserve_constraints": [
        "preserve aryl attachment and remaining regiochemistry",
        "preserve hinge geometry"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "crowded pocket-facing chloroaniline",
          "to": "hydrogen at the same aromatic carbon"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_026",
      "strategy_name": "Replace a pocket-facing aniline chlorine with ethynyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "hydrophobe_class_replacement",
      "required_motif": [
        "chloroaniline substituent directed toward a narrow gatekeeper-adjacent channel"
      ],
      "edit_instruction": "Replace the selected chlorine with ethynyl at the same aromatic carbon.",
      "property_liability_or_mechanism": [
        "insufficient_axial_pocket_reach"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the wild-type pose shows channel depth beyond chlorine without an ethynyl clash"
      ],
      "preserve_constraints": [
        "preserve aromatic attachment position",
        "preserve hinge pharmacophore"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "steric_clash",
        "metabolic_instability",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "pocket-facing aniline chlorine",
          "to": "ethynyl at the same carbon"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_027",
      "strategy_name": "Install ethynyl at a gatekeeper-facing aryl carbon",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "ethynyl_installation",
      "required_motif": [
        "aryl C-H directed toward the wild-type Thr790-adjacent channel"
      ],
      "edit_instruction": "Replace the mapped aryl H with ethynyl while retaining the aryl-core vector.",
      "property_liability_or_mechanism": [
        "underoccupied_gatekeeper_channel"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the narrow ethynyl trajectory fits the supported wild-type pocket"
      ],
      "preserve_constraints": [
        "preserve aromatic attachment position",
        "preserve hinge pharmacophore"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "steric_clash",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "gatekeeper-facing aryl H",
          "to": "gatekeeper-facing aryl ethynyl"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_028",
      "strategy_name": "Contract a gatekeeper-facing ethynyl group to methyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "hydrophobe_contraction",
      "required_motif": [
        "ethynyl substituent directed toward the wild-type Thr790-adjacent region"
      ],
      "edit_instruction": "Replace ethynyl with methyl at the same attachment when the alkyne overextends the available space.",
      "property_liability_or_mechanism": [
        "gatekeeper_pocket_overfill"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the wild-type pose indicates that ethynyl exceeds available pocket volume"
      ],
      "preserve_constraints": [
        "preserve aromatic attachment position",
        "preserve hinge core"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "gatekeeper-facing ethynyl",
          "to": "methyl at the same attachment"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_029",
      "strategy_name": "Branch a pocket-facing ethyl group to isopropyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "hydrophobe_branching",
      "required_motif": [
        "small ethyl substituent directed into the wild-type Thr790-adjacent pocket"
      ],
      "edit_instruction": "Replace ethyl with isopropyl at the same carbon only when the pocket has lateral free volume.",
      "property_liability_or_mechanism": [
        "local_hydrophobic_shape_complementarity"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the existing ethyl vector is buried and the branch avoids Thr790 clash"
      ],
      "preserve_constraints": [
        "preserve attachment atom",
        "preserve hinge pharmacophore"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "steric_clash",
        "solubility_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "pocket-facing ethyl",
          "to": "pocket-facing isopropyl"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_030",
      "strategy_name": "Replace an N9 isopropyl hydrophobe with cyclopentyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "hydrophobe_replacement",
      "required_motif": [
        "purine-like ATP-site core bearing N9-isopropyl toward the Leu718-Val726-Leu844 clamp"
      ],
      "edit_instruction": "Replace N9-isopropyl with N9-cyclopentyl while retaining the hinge core and other vectors.",
      "property_liability_or_mechanism": [
        "underfilled_hydrophobic_clamp"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the N9 vector occupies the conserved hydrophobic clamp compatible with wild-type EGFR"
      ],
      "preserve_constraints": [
        "preserve N9 attachment",
        "preserve hinge and other substituent vectors"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "N9-isopropyl purine-like binder",
          "to": "N9-cyclopentyl analogue"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_031",
      "strategy_name": "Install a 3-fluorobenzyloxy inactive-pocket extension",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "benzyloxy_installation",
      "required_motif": [
        "aniline-like ring with a free para position on the lapatinib back-pocket vector"
      ],
      "edit_instruction": "Replace para-H with 3-fluorobenzyloxy along the supported inactive-state back-pocket direction.",
      "property_liability_or_mechanism": [
        "inactive_state_back_pocket_occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the core can bind the lapatinib-like inactive wild-type conformation"
      ],
      "preserve_constraints": [
        "preserve hinge anchor",
        "preserve aniline attachment geometry"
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
      "strategy_id": "EGFR_WT_INHIB_032",
      "strategy_name": "Grow a para alkoxy group to benzyloxy in the inactive back pocket",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "back_pocket_substituent_growth",
      "required_motif": [
        "aniline para-alkoxy substituent directed toward the inactive-state back pocket"
      ],
      "edit_instruction": "Replace the short para alkoxy group with benzyloxy at the same aromatic carbon.",
      "property_liability_or_mechanism": [
        "unused_inactive_state_back_pocket_volume"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the inhibitor supports an inactive wild-type EGFR pose with longitudinal free volume"
      ],
      "preserve_constraints": [
        "preserve aniline attachment",
        "preserve the para exit vector"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "metabolic_instability",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "para-methoxy aniline",
          "to": "para-benzyloxy aniline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_033",
      "strategy_name": "Contract a crowded back-pocket benzyloxy group to alkoxy",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "back_pocket_substituent_contraction",
      "required_motif": [
        "aniline benzyloxy substituent directed into the wild-type inactive back pocket"
      ],
      "edit_instruction": "Replace benzyloxy with a shorter alkoxy group at the same aromatic carbon when the distal phenyl is crowded.",
      "property_liability_or_mechanism": [
        "back_pocket_overfill",
        "conformational_penalty"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the structure indicates excess reach or steric crowding"
      ],
      "preserve_constraints": [
        "preserve attachment atom",
        "preserve the aniline vector"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "para-benzyloxy aniline",
          "to": "para-ethoxy aniline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_034",
      "strategy_name": "Install ortho hydroxyl on a 6-salicyl quinazoline substituent",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "hydrogen_bond_donor_installation",
      "required_motif": [
        "6-salicyl-4-anilinoquinazoline with ortho-H adjacent to the salicyl carbonyl"
      ],
      "edit_instruction": "Replace the salicyl ortho-H with OH while retaining the carbonyl and attachment geometry.",
      "property_liability_or_mechanism": [
        "salicyl_preorganization",
        "local_polar_stabilization"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the salicyl carbonyl and ortho position retain the examined 6-position geometry"
      ],
      "preserve_constraints": [
        "preserve quinazoline hinge motif",
        "preserve salicyl attachment and carbonyl"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "metabolic_instability",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "ortho-H salicyl carbonyl substituent",
          "to": "ortho-OH salicyl carbonyl substituent"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_035",
      "strategy_name": "Install para trifluoromethyl on the 6-salicyl aryl ring",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "trifluoromethyl_installation",
      "required_motif": [
        "6-salicyl-4-anilinoquinazoline with para-H on the salicyl ring"
      ],
      "edit_instruction": "Replace the salicyl para-H with CF3 while retaining the carbonyl, quinazoline attachment, and aniline motif.",
      "property_liability_or_mechanism": [
        "peripheral_hydrophobic_electronic_optimization"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the para vector corresponds to the potency-favored position in the examined human EGFR enzyme series"
      ],
      "preserve_constraints": [
        "preserve salicyl attachment",
        "preserve hinge and aniline pharmacophores"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "para-H 6-salicyl quinazoline",
          "to": "para-CF3 6-salicyl quinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_036",
      "strategy_name": "Replace salicyl aryl bromine with chlorine",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "halogen_replacement",
      "required_motif": [
        "bromo-substituted aryl position in a 6-salicyl-4-anilinoquinazoline series"
      ],
      "edit_instruction": "Replace Br with Cl at the identical aryl carbon without changing the substitution pattern.",
      "property_liability_or_mechanism": [
        "halogen_size_optimization"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the matched local series supports chlorine at that exact vector"
      ],
      "preserve_constraints": [
        "preserve aryl regiochemistry",
        "preserve quinazoline and salicyl attachments"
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
      "edit_size": "small",
      "example_edits": [
        {
          "from": "aryl-Br 6-salicyl quinazoline",
          "to": "aryl-Cl 6-salicyl quinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_037",
      "strategy_name": "Relocate salicyl trifluoromethyl from meta to para",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent_positional_relocation",
      "required_motif": [
        "meta-CF3 6-salicyl-4-anilinoquinazoline"
      ],
      "edit_instruction": "Move CF3 from the salicyl meta position to the para position while holding all other attachments fixed.",
      "property_liability_or_mechanism": [
        "peripheral_substituent_regiochemistry"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the salicyl ring retains the examined 6-position attachment geometry"
      ],
      "preserve_constraints": [
        "preserve all non-CF3 substituents",
        "preserve hinge pharmacophore"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "meta-CF3 6-salicyl quinazoline",
          "to": "para-CF3 6-salicyl quinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_038",
      "strategy_name": "Install methoxy at quinazoline C7",
      "strategy_tier": "core",
      "evidence_basis": "binding_proxy",
      "primary_edit_type": "C7_methoxy_installation",
      "required_motif": [
        "4-anilinoquinazoline bearing C7-H"
      ],
      "edit_instruction": "Replace C7-H with C7-OMe while retaining any validated C6 substituent and the C4 aniline.",
      "property_liability_or_mechanism": [
        "productive_peripheral_recognition"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the scaffold uses the examined wild-type-compatible C7 orientation"
      ],
      "preserve_constraints": [
        "preserve C6 identity when present",
        "preserve hinge nitrogens and C4 aniline"
      ],
      "expected_directional_changes": [
        "increase_wild_type_binding_affinity",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "metabolic_instability",
        "series_specific_SAR"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C7-H 4-anilinoquinazoline",
          "to": "C7-methoxy 4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_039",
      "strategy_name": "Install a matched C6 alkoxy group beside a C7 alkoxy group",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "C6_alkoxy_installation",
      "required_motif": [
        "4-anilinoquinazoline bearing C7 alkoxy and C6-H"
      ],
      "edit_instruction": "Install a matched short alkoxy group at C6 while retaining the C7 alkoxy group.",
      "property_liability_or_mechanism": [
        "adjacent_peripheral_vector_occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "both C6 and C7 directions are supported for the same quinazoline pose"
      ],
      "preserve_constraints": [
        "preserve C7 substituent",
        "preserve hinge and C4 aniline vectors"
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
      "edit_size": "small",
      "example_edits": [
        {
          "from": "6-H-7-methoxy quinazoline",
          "to": "6,7-dimethoxy quinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_040",
      "strategy_name": "Extend a C6 alkoxy group to a secondary-aminoalkoxy tail",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "side_chain_extension",
      "required_motif": [
        "4-anilinoquinazoline with a short C6 alkoxy substituent"
      ],
      "edit_instruction": "Extend the existing C6 O-linked chain to a secondary-aminoalkoxy tail while preserving the C6 oxygen attachment.",
      "property_liability_or_mechanism": [
        "solvent_side_exit_vector_use",
        "additional_polar_contact"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the C6 vector is solvent accessible and the terminal amine remains outside the buried core"
      ],
      "preserve_constraints": [
        "preserve C6-O attachment",
        "preserve quinazoline hinge geometry"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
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
          "to": "C6-secondary-aminoalkoxy quinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_041",
      "strategy_name": "Convert a quinazoline C6 amino group to an arylurea",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "arylurea_extension",
      "required_motif": [
        "4-anilinoquinazoline bearing C6-NH2"
      ],
      "edit_instruction": "Convert C6-NH2 to C6-NHCONHAr while leaving the hinge core and C4 aniline unchanged.",
      "property_liability_or_mechanism": [
        "front_pocket_extension",
        "additional_donor_acceptor_interactions"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the C6 vector can extend into the region sampled by 6-arylureido inhibitors"
      ],
      "preserve_constraints": [
        "preserve the C6-N attachment",
        "preserve the 4-anilinoquinazoline pharmacophore"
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
          "to": "6-arylureido-4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_042",
      "strategy_name": "Install phenyl at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "C6_aryl_installation",
      "required_motif": [
        "4-anilinoquinazoline bearing C6-H"
      ],
      "edit_instruction": "Replace C6-H with phenyl through a direct C-C attachment while keeping the hinge and C4 vectors fixed.",
      "property_liability_or_mechanism": [
        "peripheral_hydrophobic_pocket_occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "C6 is the validated exit position and the phenyl does not clash with the wild-type pose"
      ],
      "preserve_constraints": [
        "preserve C4 aniline",
        "preserve quinazoline N1 and N3 geometry"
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
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_043",
      "strategy_name": "Install thienyl at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "C6_heteroaryl_installation",
      "required_motif": [
        "4-anilinoquinazoline bearing C6-H"
      ],
      "edit_instruction": "Replace C6-H with thienyl through the same C-C exit vector.",
      "property_liability_or_mechanism": [
        "peripheral_aromatic_occupancy"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "C6 tolerates aromatic extension and sulfur remains compatible with the local pocket"
      ],
      "preserve_constraints": [
        "preserve C4 aniline",
        "preserve hinge geometry"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "lipophilicity_increase",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "6-H-4-anilinoquinazoline",
          "to": "6-thienyl-4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_044",
      "strategy_name": "Install pyridyl at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "C6_heteroaryl_installation",
      "required_motif": [
        "4-anilinoquinazoline bearing C6-H"
      ],
      "edit_instruction": "Replace C6-H with pyridyl through the same C-C exit vector.",
      "property_liability_or_mechanism": [
        "peripheral_aromatic_occupancy",
        "polarity_redistribution"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "C6 tolerates aromatic extension and the pyridyl N is not buried unsatisfied"
      ],
      "preserve_constraints": [
        "preserve C4 aniline",
        "preserve hinge geometry"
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
          "to": "6-pyridyl-4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_045",
      "strategy_name": "Install benzamide at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "C6_benzamide_installation",
      "required_motif": [
        "4-anilinoquinazoline bearing C6-H"
      ],
      "edit_instruction": "Replace C6-H with a directly attached C6-benzamide substituent while retaining the hinge and aniline vectors.",
      "property_liability_or_mechanism": [
        "unoccupied_C6_peripheral_region"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "C6 is a supported wild-type EGFR peripheral exit vector"
      ],
      "preserve_constraints": [
        "preserve quinazoline hinge geometry",
        "preserve C6 attachment identity"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "permeability_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "quinazoline C6-H",
          "to": "quinazoline C6-benzamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_046",
      "strategy_name": "Install 2-methoxyethoxy at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "C6_alkoxy_installation",
      "required_motif": [
        "quinazoline bearing C6-H"
      ],
      "edit_instruction": "Replace C6-H with C6-O-CH2-CH2-OCH3.",
      "property_liability_or_mechanism": [
        "unused_C6_solvent_front_vector"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "wild-type EGFR geometry places C6 toward a tolerated peripheral region"
      ],
      "preserve_constraints": [
        "preserve hinge and aniline vectors",
        "preserve C6 attachment position"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "quinazoline C6-H",
          "to": "quinazoline C6-(2-methoxyethoxy)"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_047",
      "strategy_name": "Install 2-methoxyethoxy at quinazoline C7",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "C7_alkoxy_installation",
      "required_motif": [
        "quinazoline bearing C7-H"
      ],
      "edit_instruction": "Replace C7-H with C7-O-CH2-CH2-OCH3.",
      "property_liability_or_mechanism": [
        "unused_C7_solvent_front_vector"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "wild-type EGFR geometry places C7 toward the solvent front"
      ],
      "preserve_constraints": [
        "preserve hinge and aniline vectors",
        "preserve C7 attachment position"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "quinazoline C7-H",
          "to": "quinazoline C7-(2-methoxyethoxy)"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_048",
      "strategy_name": "Annulate quinazoline C6 and C7 oxygen substituents into a dioxino ring",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "peripheral_ring_annulation",
      "required_motif": [
        "4-anilinoquinazoline with adjacent C6 and C7 O-linked substituents"
      ],
      "edit_instruction": "Bridge the C6 and C7 oxygen substituents with a short alkylene unit to form a fused dioxino or alkylenedioxy ring.",
      "property_liability_or_mechanism": [
        "peripheral_preorganization",
        "reduced_local_flexibility"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "both oxygen attachment positions match the validated dioxygenated edge"
      ],
      "preserve_constraints": [
        "preserve C6 and C7 oxygen attachments",
        "preserve hinge and C4 aniline vectors"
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
          "to": "6,7-dioxino-fused 4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_049",
      "strategy_name": "Annulate morpholin-3-one across the quinazoline C6 and C7 edge",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "core_annulation",
      "required_motif": [
        "4-anilinoquinazoline with an unannulated C6-C7 peripheral edge"
      ],
      "edit_instruction": "Fuse a morpholin-3-one ring across C6 and C7 while retaining the hinge nitrogens and C4 aniline attachment.",
      "property_liability_or_mechanism": [
        "peripheral_topology_change",
        "core_preorganization"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the fused ring does not occlude the Met793 hinge vector or aniline trajectory"
      ],
      "preserve_constraints": [
        "preserve quinazoline hinge atoms",
        "preserve C4 aniline attachment"
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "synthetic_complexity_increase",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "6,7-unannulated 4-anilinoquinazoline",
          "to": "6,7-morpholin-3-one-fused 4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_050",
      "strategy_name": "Extend a quinazoline C7 alkoxy tail by one ethylene unit",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "side_chain_homologation",
      "required_motif": [
        "quinazoline C7 alkoxy tail with a fixed core oxygen attachment"
      ],
      "edit_instruction": "Insert one -CH2CH2- unit distal to the C7 core oxygen.",
      "property_liability_or_mechanism": [
        "insufficient_solvent_front_reach"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the C7 vector is solvent facing and has longitudinal free volume"
      ],
      "preserve_constraints": [
        "preserve C7 core-O attachment",
        "preserve terminal functionality"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "entropy_penalty",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C7-O-CH2CH2-NR2",
          "to": "C7-O-CH2CH2-CH2CH2-NR2"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_051",
      "strategy_name": "Shorten a quinazoline C7 alkoxy tail by one ethylene unit",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "side_chain_dehomologation",
      "required_motif": [
        "quinazoline C7 alkoxy tail containing a removable -CH2CH2- unit"
      ],
      "edit_instruction": "Delete one -CH2CH2- unit distal to the C7 core oxygen.",
      "property_liability_or_mechanism": [
        "excess_solvent_front_reach",
        "tail_back_folding"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the supported pose indicates excess reach or back-folding"
      ],
      "preserve_constraints": [
        "preserve C7 core-O attachment",
        "preserve terminal functionality"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C7-O-CH2CH2-CH2CH2-NR2",
          "to": "C7-O-CH2CH2-NR2"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_052",
      "strategy_name": "Replace a solvent-front morpholine with piperazine",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "heterocycle_replacement",
      "required_motif": [
        "solvent-exposed morpholine tail at a validated EGFR exit vector"
      ],
      "edit_instruction": "Replace morpholine with piperazine at the same attachment atom.",
      "property_liability_or_mechanism": [
        "solvent_front_basicity",
        "tail_conformation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the heterocycle remains solvent exposed and no core contact is lost"
      ],
      "preserve_constraints": [
        "preserve tail attachment atom",
        "preserve linker length"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "hERG_risk",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core-attached morpholine",
          "to": "core-attached piperazine"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_053",
      "strategy_name": "Install a tertiary amine on a neutral solvent-front tail",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "basic_amine_installation",
      "required_motif": [
        "neutral solvent-exposed tail at a validated EGFR exit vector"
      ],
      "edit_instruction": "Replace the terminal neutral group with a tertiary aminoalkyl group while retaining the exit vector and approximate length.",
      "property_liability_or_mechanism": [
        "solvent_front_electrostatics",
        "tail_solvation"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the terminal group is fully solvent exposed"
      ],
      "preserve_constraints": [
        "preserve core attachment",
        "preserve buried pharmacophore"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "hERG_risk",
        "lysosomal_trapping",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-O-(CH2)3-CH3",
          "to": "Ar-O-(CH2)3-N(CH3)2"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_054",
      "strategy_name": "Remove a tertiary amine from a solvent-front tail",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "basic_amine_removal",
      "required_motif": [
        "solvent-exposed tertiary aminoalkyl tail"
      ],
      "edit_instruction": "Replace the terminal tertiary amine with a neutral carbon group while preserving chain length and the exit vector.",
      "property_liability_or_mechanism": [
        "excess_ionization",
        "unfavorable_solvent_front_electrostatics"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the basic center is not required for a specific EGFR interaction"
      ],
      "preserve_constraints": [
        "preserve core attachment",
        "preserve approximate chain length"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-(CH2)3-N(CH3)2",
          "to": "Ar-(CH2)3-CH(CH3)2"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_055",
      "strategy_name": "Replace a tertiary aminoalkyl terminus with morpholine",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "basic_amine_replacement",
      "required_motif": [
        "solvent-exposed tertiary aminoalkyl tail"
      ],
      "edit_instruction": "Replace the terminal dialkylamine with morpholine at the same tail vector.",
      "property_liability_or_mechanism": [
        "basicity_tuning",
        "tail_preorganization"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the terminus is solvent exposed and ring insertion does not clash"
      ],
      "preserve_constraints": [
        "preserve core attachment",
        "preserve exit vector"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "permeability_loss",
        "potency_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "terminal N,N-dimethylamino tail",
          "to": "terminal morpholine tail"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_056",
      "strategy_name": "Install terminal morpholine on a quinazoline C6 propoxy tail",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "terminal_heterocycle_installation",
      "required_motif": [
        "4-anilinoquinazoline with a C6 propoxy chain ending in H"
      ],
      "edit_instruction": "Attach morpholine through its ring nitrogen to the terminal carbon of the existing C6 propoxy chain.",
      "property_liability_or_mechanism": [
        "solvent_front_occupancy",
        "solvent_facing_basicity"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the C6 propoxy vector follows the gefitinib-like solvent-exposed trajectory"
      ],
      "preserve_constraints": [
        "preserve C6-O attachment",
        "preserve the three-carbon linker and hinge core"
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
      "strategy_id": "EGFR_WT_INHIB_057",
      "strategy_name": "Install amino at quinazoline C6",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "C6_amino_installation",
      "required_motif": [
        "4-anilinoquinazoline bearing C6-H"
      ],
      "edit_instruction": "Replace C6-H with C6-NH2 while retaining C7 substitution and the C4 aniline vector.",
      "property_liability_or_mechanism": [
        "polar_attachment_handle_at_C6"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the wild-type pose directs C6 toward the solvent-front Cys797 region"
      ],
      "preserve_constraints": [
        "preserve quinazoline hinge geometry",
        "preserve C6 regiochemistry"
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "4-anilino-6-H-quinazoline",
          "to": "4-anilino-6-aminoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_058",
      "strategy_name": "Replace quinazoline C6 alkoxy with amino",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "C6_substituent_class_replacement",
      "required_motif": [
        "4-anilinoquinazoline bearing C6-OR"
      ],
      "edit_instruction": "Replace C6-OR with C6-NH2 at the same ring carbon.",
      "property_liability_or_mechanism": [
        "C6_polarity_and_linker_optimization"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "C6 is a validated solvent-front vector and the ether oxygen is nonessential"
      ],
      "preserve_constraints": [
        "preserve C6 attachment position",
        "preserve hinge atoms and C4 aniline"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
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
          "from": "4-anilino-6-alkoxyquinazoline",
          "to": "4-anilino-6-aminoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_059",
      "strategy_name": "Relocate a quinazoline alkoxy group from C6 to C7",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "substituent_relocation",
      "required_motif": [
        "quinazoline bearing C6 alkoxy and C7-H"
      ],
      "edit_instruction": "Move the unchanged alkoxy group from C6 to C7.",
      "property_liability_or_mechanism": [
        "peripheral_exit_vector_geometry"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "a wild-type structure indicates that C7 better accommodates the same alkoxy group"
      ],
      "preserve_constraints": [
        "preserve alkoxy identity",
        "preserve hinge core and aniline attachment"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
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
          "from": "6-alkoxy-7-H quinazoline",
          "to": "6-H-7-alkoxy quinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_060",
      "strategy_name": "Relocate a quinazoline solvent tail from C6 to C7",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "exit_vector_relocation",
      "required_motif": [
        "quinazoline bearing a solvent-facing tail at C6 and C7-H"
      ],
      "edit_instruction": "Move the identical tail attachment from C6 to C7 while retaining tail constitution and attachment atom.",
      "property_liability_or_mechanism": [
        "exit_vector_strain",
        "solvent_front_accommodation"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "structural comparison identifies C7 as the lower-strain solvent exit"
      ],
      "preserve_constraints": [
        "preserve tail constitution",
        "preserve hinge geometry and aniline vector"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C6-attached quinazoline solvent tail",
          "to": "identical tail attached at C7"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_061",
      "strategy_name": "Branch a linear solvent-front tail",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "solvent_tail_branching",
      "required_motif": [
        "linear solvent-front side chain at a validated EGFR exit vector"
      ],
      "edit_instruction": "Replace one nonessential CH2 with CH(CH3) while retaining both tail endpoints.",
      "property_liability_or_mechanism": [
        "tail_flexibility",
        "conformational_bias"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the branch remains solvent exposed and does not redirect the tail toward the kinase core"
      ],
      "preserve_constraints": [
        "preserve core attachment",
        "preserve terminal group and created stereochemistry"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "solubility_change",
        "permeability_change",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core-CH2-CH2-CH2-NR2",
          "to": "core-CH2-CH(CH3)-CH2-NR2"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_062",
      "strategy_name": "Extend a quinazoline C6 alkoxy tail by one ethylene unit",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "side_chain_homologation",
      "required_motif": [
        "quinazoline C6 alkoxy tail with a fixed core oxygen attachment"
      ],
      "edit_instruction": "Insert one -CH2CH2- unit distal to the C6 core oxygen.",
      "property_liability_or_mechanism": [
        "insufficient_C6_solvent_front_reach"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the C6 vector is solvent facing and has longitudinal free volume"
      ],
      "preserve_constraints": [
        "preserve C6 core-O attachment",
        "preserve terminal group"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "entropy_penalty",
        "permeability_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C6-O-CH2CH2-NR2",
          "to": "C6-O-CH2CH2-CH2CH2-NR2"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_063",
      "strategy_name": "Shorten a quinazoline C6 alkoxy tail by one ethylene unit",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "side_chain_dehomologation",
      "required_motif": [
        "quinazoline C6 alkoxy tail containing a removable -CH2CH2- unit"
      ],
      "edit_instruction": "Delete one -CH2CH2- unit distal to the C6 core oxygen.",
      "property_liability_or_mechanism": [
        "excess_C6_tail_length",
        "tail_back_folding"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the wild-type pose indicates excess C6-tail reach"
      ],
      "preserve_constraints": [
        "preserve C6 core-O attachment",
        "preserve terminal group"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "C6-O-CH2CH2-CH2CH2-NR2",
          "to": "C6-O-CH2CH2-NR2"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_064",
      "strategy_name": "Delete a nonessential water-bridging ring nitrogen",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water_network_acceptor_deletion",
      "required_motif": [
        "water-facing ring N outside the principal Met793 hinge anchor"
      ],
      "edit_instruction": "Replace the selected water-facing ring N with CH while preserving the primary hinge acceptor.",
      "property_liability_or_mechanism": [
        "unfavorable_hydration",
        "desolvation_cost"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the N does not make a required direct interaction and removal of the water bridge is structurally plausible"
      ],
      "preserve_constraints": [
        "preserve primary hinge geometry",
        "preserve ring attachments"
      ],
      "expected_directional_changes": [
        "increase_wild_type_binding_affinity",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "solubility_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "secondary water-facing aza N",
          "to": "C-H at the same ring position"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_065",
      "strategy_name": "Relocate a water-bridging ring nitrogen to an adjacent aza position",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "water_network_acceptor_relocation",
      "required_motif": [
        "aza-hinge ring containing a nitrogen in a supported water bridge"
      ],
      "edit_instruction": "Move the water-facing N to the adjacent nonequivalent ring position while preserving the direct hinge-contacting atom.",
      "property_liability_or_mechanism": [
        "suboptimal_water_network_geometry"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the adjacent aza position retains compatible water geometry"
      ],
      "preserve_constraints": [
        "preserve Met793 hinge geometry",
        "preserve ring attachment vectors"
      ],
      "expected_directional_changes": [
        "increase_wild_type_binding_affinity",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "tautomer_shift"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "water-bridging aza core with N at position A",
          "to": "aza regioisomer with N at adjacent position B"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_066",
      "strategy_name": "Cyclize a flexible noncovalent linker",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "linker_cyclization",
      "required_motif": [
        "flexible acyclic noncovalent linker with ring-closable endpoints"
      ],
      "edit_instruction": "Replace the acyclic spacer with a small ring preserving both attachment identities.",
      "property_liability_or_mechanism": [
        "conformational_entropy",
        "bound_state_preorganization"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a low-energy ring conformer reproduces the supported wild-type EGFR vectors"
      ],
      "preserve_constraints": [
        "preserve linker endpoints",
        "preserve relative exit vectors"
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
          "from": "acyclic aminoalkyl spacer",
          "to": "pyrrolidine spacer with matched attachments"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_067",
      "strategy_name": "Shorten a noncovalent linker by one atom",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_shortening",
      "required_motif": [
        "flexible noncovalent linker with excess reach"
      ],
      "edit_instruction": "Delete one methylene-equivalent while retaining both linker attachment atoms.",
      "property_liability_or_mechanism": [
        "excess_linker_length",
        "conformational_entropy"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the supported pose shows overshoot or linker buckling"
      ],
      "preserve_constraints": [
        "preserve endpoint identities",
        "preserve core orientation"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "steric_clash"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core-(CH2)3-tail",
          "to": "core-(CH2)2-tail"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_068",
      "strategy_name": "Lengthen a noncovalent linker by one atom",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_lengthening",
      "required_motif": [
        "short noncovalent linker that under-reaches a supported EGFR region"
      ],
      "edit_instruction": "Insert one methylene-equivalent while retaining both linker endpoints.",
      "property_liability_or_mechanism": [
        "insufficient_linker_reach"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the supported pose shows a distance deficit"
      ],
      "preserve_constraints": [
        "preserve endpoint identities",
        "preserve exit vectors"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "entropy_penalty",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core-(CH2)2-tail",
          "to": "core-(CH2)3-tail"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_069",
      "strategy_name": "Replace a nonessential linker ether oxygen with methylene",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_atom_replacement",
      "required_motif": [
        "noncovalent linker containing an ether oxygen lacking a required EGFR contact"
      ],
      "edit_instruction": "Replace the selected linker O with CH2 at fixed endpoints.",
      "property_liability_or_mechanism": [
        "unnecessary_linker_polarity",
        "torsional_geometry"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the oxygen is not part of a required direct or water-mediated interaction"
      ],
      "preserve_constraints": [
        "preserve linker endpoints",
        "preserve total topology"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "metabolic_instability"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core-CH2-O-CH2-tail",
          "to": "core-CH2-CH2-CH2-tail"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_070",
      "strategy_name": "Replace a rotatable linker bond with an E-alkene",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "linker_bond_order_editing",
      "required_motif": [
        "linker single bond whose extended geometry matches the EGFR-bound pose"
      ],
      "edit_instruction": "Replace the selected rotatable C-C single bond with an E-alkene at the same endpoints.",
      "property_liability_or_mechanism": [
        "torsional_entropy",
        "bound_state_preorganization"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the required bound torsion is compatible with E-alkene geometry"
      ],
      "preserve_constraints": [
        "preserve linker endpoints",
        "preserve substitution pattern"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core-CH2-CH2-tail",
          "to": "core-CH=CH-tail with E geometry"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_071",
      "strategy_name": "Invert a Cys797-warhead pyrrolidine spacer from R to S",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "stereochemical_inversion",
      "required_motif": [
        "R-configured pyrrolidine spacer linking an ATP-site core to a Cys797 electrophile"
      ],
      "edit_instruction": "Invert only the pyrrolidine stereocenter from R to S without changing connectivity.",
      "property_liability_or_mechanism": [
        "bound_conformation_preorganization",
        "Cys797_attack_geometry"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the stereocenter controls the electrophile trajectory toward wild-type Cys797"
      ],
      "preserve_constraints": [
        "preserve all bonds and attachment atoms",
        "preserve warhead identity"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "increase_wild_type_binding_affinity"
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
      "strategy_id": "EGFR_WT_INHIB_072",
      "strategy_name": "Install an S stereocenter in a geometry-controlling side chain",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "stereocenter_installation",
      "required_motif": [
        "achiral side-chain carbon controlling an EGFR-facing substituent vector"
      ],
      "edit_instruction": "Replace the selected prochiral CH2 with S-CH(CH3) while retaining both side-chain endpoints.",
      "property_liability_or_mechanism": [
        "insufficient_conformational_bias"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the S configuration is compatible with the supported bound geometry"
      ],
      "preserve_constraints": [
        "preserve endpoints",
        "preserve pharmacophore vectors"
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
      "edit_size": "small",
      "example_edits": [
        {
          "from": "achiral CH2 spacer center",
          "to": "S-CH(CH3) spacer center"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_073",
      "strategy_name": "Contract a Cys797-warhead piperidine spacer to S-pyrrolidine",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "cyclic_spacer_ring_contraction",
      "required_motif": [
        "Cys797-directed electrophile attached through a piperidine spacer with mapped endpoints"
      ],
      "edit_instruction": "Replace piperidine with the S-configured pyrrolidine that preserves the corresponding core-side and warhead-side attachments.",
      "property_liability_or_mechanism": [
        "Cys797_reach_and_trajectory",
        "spacer_preorganization"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the S-pyrrolidine geometry aligns the electrophile toward wild-type Cys797"
      ],
      "preserve_constraints": [
        "preserve both attachment identities",
        "preserve electrophile orientation"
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
          "to": "S-pyrrolidine-linked acrylamide with matched attachments"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_074",
      "strategy_name": "Install an E-acrylamide at a validated Cys797-facing amide vector",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "electrophile_installation",
      "required_motif": [
        "Cys797-directed saturated amide on a wild-type-compatible ATP-site inhibitor"
      ],
      "edit_instruction": "Introduce the E-alpha,beta-unsaturation while retaining the amide attachment, linker, and core pose.",
      "property_liability_or_mechanism": [
        "missing_productive_Cys797_capture"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the beta carbon follows a productive wild-type Cys797 approach trajectory"
      ],
      "preserve_constraints": [
        "preserve reversible ATP-site contacts",
        "preserve amide attachment and linker geometry"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "off_target_covalency",
        "selectivity_loss",
        "reactive_metabolite_risk"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Cys797-facing saturated amide",
          "to": "geometry-matched E-acrylamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_075",
      "strategy_name": "Deactivate a Cys797 acrylamide to a saturated amide",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "warhead_deletion_by_saturation",
      "required_motif": [
        "Cys797-directed acrylamide on a scaffold with substantial reversible wild-type EGFR recognition"
      ],
      "edit_instruction": "Hydrogenate the acrylamide C=C bond to the corresponding saturated amide without moving the attachment point.",
      "property_liability_or_mechanism": [
        "covalent_warhead_strain",
        "unproductive_electrophile_geometry"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the reversible pharmacophore is competent but the electrophile impairs the productive pose"
      ],
      "preserve_constraints": [
        "preserve core pose",
        "preserve amide attachment and linker length"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "loss_of_residence_time"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Cys797-directed E-acrylamide",
          "to": "corresponding saturated amide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_076",
      "strategy_name": "Replace a Cys797-directed acrylamide with propiolamide",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "warhead_class_replacement",
      "required_motif": [
        "Cys797-directed acrylamide at a validated wild-type EGFR vector"
      ],
      "edit_instruction": "Replace the C=C unit with C-triple-C to give the corresponding propiolamide without changing the attachment.",
      "property_liability_or_mechanism": [
        "insufficient_covalent_capture"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "Cys797 is reachable and higher electrophile reactivity is deliberately being tested"
      ],
      "preserve_constraints": [
        "preserve amide attachment",
        "preserve core pose and trajectory"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement"
      ],
      "tradeoff_watchlist": [
        "off_target_covalency",
        "glutathione_reactivity",
        "SAR_masking_by_reactivity"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Cys797-directed acrylamide",
          "to": "corresponding propiolamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_077",
      "strategy_name": "Replace a Cys797-directed propiolamide with E-acrylamide",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "warhead_class_replacement",
      "required_motif": [
        "Cys797-directed propiolamide at a validated wild-type EGFR vector"
      ],
      "edit_instruction": "Replace the C-triple-C unit with an E-alpha,beta-unsaturated C=C unit while preserving the amide attachment.",
      "property_liability_or_mechanism": [
        "excess_intrinsic_electrophile_reactivity"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the bound geometry is favorable enough for the less-reactive acrylamide"
      ],
      "preserve_constraints": [
        "preserve amide attachment",
        "preserve core pose and trajectory"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "off_target_covalency"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Cys797-directed propiolamide",
          "to": "corresponding E-acrylamide"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_078",
      "strategy_name": "Replace a Cys797-directed acrylamide with vinylpyridine",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "warhead_class_replacement",
      "required_motif": [
        "wild-type-compatible Cys797-facing vector bearing acrylamide"
      ],
      "edit_instruction": "Replace the acrylamide with a vinylpyridine electrophile only after re-establishing the Cys797 trajectory for the new geometry.",
      "property_liability_or_mechanism": [
        "alternative_Cys797_covalent_chemistry"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the ATP-site pose provides a Cys797-facing exit vector compatible with vinylpyridine thiol addition"
      ],
      "preserve_constraints": [
        "preserve hinge and hydrophobic-pocket interactions",
        "preserve Cys797-facing trajectory"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Cys797-facing acrylamide",
          "to": "Cys797-facing vinylpyridine"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_079",
      "strategy_name": "Alpha-fluorinate a Cys797-directed acrylamide",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "warhead_alpha_fluorination",
      "required_motif": [
        "Cys797-directed acrylamide bearing alpha-H"
      ],
      "edit_instruction": "Replace the acrylamide alpha-H with fluorine while keeping the beta carbon and amide attachment unchanged.",
      "property_liability_or_mechanism": [
        "Michael_acceptor_reactivity_tuning"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the fluorinated alkene preserves the productive Cys797 approach geometry"
      ],
      "preserve_constraints": [
        "preserve alkene topology",
        "preserve warhead attachment vector"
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
      "strategy_id": "EGFR_WT_INHIB_080",
      "strategy_name": "Beta-fluorinate a Cys797-directed acrylamide",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "warhead_beta_fluorination",
      "required_motif": [
        "Cys797-directed acrylamide bearing beta-H"
      ],
      "edit_instruction": "Replace one acrylamide beta-H with fluorine while retaining the amide attachment and alkene topology.",
      "property_liability_or_mechanism": [
        "Michael_acceptor_reactivity_tuning"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the substituted beta carbon can still approach Cys797 without steric misalignment"
      ],
      "preserve_constraints": [
        "preserve alkene geometry",
        "preserve warhead attachment vector"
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
    },
    {
      "strategy_id": "EGFR_WT_INHIB_081",
      "strategy_name": "Replace a Cys797-directed acrylamide with 3-aminopropanamide",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "warhead_class_replacement",
      "required_motif": [
        "Cys797-directed acrylamide vector on a 4-anilinoquinazoline-like scaffold"
      ],
      "edit_instruction": "Replace the acrylamide with the matched 3-aminopropanamide cysteine-trap motif at the same core position.",
      "property_liability_or_mechanism": [
        "alternative_irreversible_Cys797_chemistry"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the scaffold and attachment geometry are compatible with the reported 3-aminopropanamide EGFR mechanism"
      ],
      "preserve_constraints": [
        "preserve ATP-site hinge anchor",
        "preserve warhead attachment point"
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
      "strategy_id": "EGFR_WT_INHIB_082",
      "strategy_name": "Replace a Cys797-directed acrylamide with acrylate",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "warhead_heteroatom_replacement",
      "required_motif": [
        "Cys797-directed E-acrylamide at a validated attachment vector"
      ],
      "edit_instruction": "Replace the amide-N linkage with the corresponding ester-O linkage while retaining the E-Michael acceptor.",
      "property_liability_or_mechanism": [
        "electrophile_electronics",
        "local_trajectory"
      ],
      "allowed_modification_scope": [
        "side_chain_only"
      ],
      "applicable_when": [
        "the Cys797 vector tolerates an ester linkage"
      ],
      "preserve_constraints": [
        "preserve core attachment",
        "preserve alkene geometry and Cys797 vector"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "hydrolytic_instability",
        "off_target_covalency",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Cys797-directed E-acrylamide",
          "to": "corresponding E-acrylate"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_083",
      "strategy_name": "Shorten a Cys797-directed warhead linker by one atom",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "covalent_linker_shortening",
      "required_motif": [
        "Cys797-directed electrophile connected through a flexible linker with excess reach"
      ],
      "edit_instruction": "Delete one methylene-equivalent while retaining both linker endpoints.",
      "property_liability_or_mechanism": [
        "electrophile_overshoot"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a supported pose indicates excess warhead reach"
      ],
      "preserve_constraints": [
        "preserve linker endpoints",
        "preserve electrophile class and ATP-site pharmacophore"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "off_target_covalency"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core-X-CH2-CH2-warhead",
          "to": "core-X-CH2-warhead"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_084",
      "strategy_name": "Lengthen a Cys797-directed warhead linker by one atom",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "covalent_linker_lengthening",
      "required_motif": [
        "Cys797-directed electrophile connected through a linker that under-reaches Cys797"
      ],
      "edit_instruction": "Insert one methylene-equivalent while retaining both linker endpoints.",
      "property_liability_or_mechanism": [
        "electrophile_under_reach"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a supported pose shows that the electrophile falls short of Cys797"
      ],
      "preserve_constraints": [
        "preserve linker endpoints",
        "preserve electrophile class and ATP-site pharmacophore"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "entropy_penalty",
        "potency_loss",
        "off_target_covalency"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core-X-CH2-warhead",
          "to": "core-X-CH2-CH2-warhead"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_085",
      "strategy_name": "Replace a Cys797-warhead linker ether oxygen with methylene",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "covalent_linker_atom_replacement",
      "required_motif": [
        "Cys797-directed electrophile linker containing a nonessential ether oxygen"
      ],
      "edit_instruction": "Replace the selected linker O with CH2 without changing the endpoints.",
      "property_liability_or_mechanism": [
        "linker_torsion",
        "unnecessary_polarity"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the ether oxygen does not make a required EGFR interaction"
      ],
      "preserve_constraints": [
        "preserve endpoints",
        "preserve electrophile class and hinge pharmacophore"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core-CH2-O-CH2-warhead",
          "to": "core-CH2-CH2-CH2-warhead"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_086",
      "strategy_name": "Branch a linear Cys797-directed warhead linker",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "covalent_linker_branching",
      "required_motif": [
        "linear Cys797-directed electrophile linker with a substitutable carbon"
      ],
      "edit_instruction": "Replace one linker CH2 with CH(CH3) while retaining both endpoints.",
      "property_liability_or_mechanism": [
        "torsional_bias_toward_Cys797"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a supported pose identifies a branch site that favors the productive trajectory"
      ],
      "preserve_constraints": [
        "preserve endpoints",
        "preserve electrophile class and created stereochemistry"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "steric_clash",
        "potency_loss",
        "stereochemical_complexity"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core-CH2-CH2-warhead",
          "to": "core-CH2-CH(CH3)-warhead"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_087",
      "strategy_name": "Cyclize a flexible Cys797-directed warhead linker",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "covalent_linker_cyclization",
      "required_motif": [
        "flexible Cys797-directed linker compatible with a small-ring replacement"
      ],
      "edit_instruction": "Replace the acyclic spacer with a small cyclic spacer retaining the core-side and warhead-side attachment identities.",
      "property_liability_or_mechanism": [
        "electrophile_reach_and_orientation"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "a low-energy ring conformer places the electrophile on the wild-type Cys797 trajectory"
      ],
      "preserve_constraints": [
        "preserve attachment atoms",
        "preserve electrophile class and required stereochemistry"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "preserve_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase",
        "stereochemical_complexity"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "acyclic aminoalkyl warhead spacer",
          "to": "pyrrolidine-based warhead spacer with matched attachments"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_088",
      "strategy_name": "Propose a wild-type EGFR activity edit using model-internal knowledge",
      "strategy_tier": "special_case",
      "evidence_basis": "model_internal_knowledge",
      "primary_edit_type": "model_selected_single_transformation",
      "required_motif": [
        "any_valid_small_molecule"
      ],
      "edit_instruction": "Inspect the input molecule and use internal medicinal-chemistry knowledge to propose one chemically valid source-to-target transformation that may improve biochemical wild-type EGFR inhibitory activity. The proposal may use structure-based, ligand-based, physicochemical, empirical, or general medicinal-chemistry reasoning. Do not require a predefined structural motif, known activity-limiting feature, or established binding mode. When detailed mechanistic information is unavailable, choose a conservative local edit and state the wild-type-EGFR-activity-improvement hypothesis.",
      "property_liability_or_mechanism": [
        "model_generated_wild_type_EGFR_activity_improvement_hypothesis"
      ],
      "allowed_modification_scope": [
        "any local region that can be modified while respecting explicitly supplied structural and pharmacophore constraints"
      ],
      "applicable_when": [
        "always eligible as an open-ended additional proposal for the target-property optimization task"
      ],
      "preserve_constraints": [
        "preserve essential hinge or pocket interactions, attachment identities, stereochemistry, and scaffold integrity unless the proposed transformation explicitly requires otherwise"
      ],
      "expected_directional_changes": [
        "hypothesize_improved_wild_type_EGFR_biochemical_inhibitory_activity"
      ],
      "tradeoff_watchlist": [
        "kinase_selectivity_loss",
        "solubility_loss",
        "permeability_loss",
        "excessive_lipophilicity",
        "unintended_covalent_reactivity",
        "unsupported_model_assumption"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": []
    }
  ]
}
```
