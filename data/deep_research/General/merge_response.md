## 1. Compact merge and strategy audit

merge_inputs: target_property=general_medicinal_chemistry_transformation; runs_received=3/3; run00_strategy_count=15; run01_strategy_count=21; run02_strategy_count=21.

input_validation: all_json_parsed=yes; same_target_property=yes; same_library_name=yes; same_source_prompt=yes. The authoritative target and principle-level objective are stated in the shared prompt, and the three parsed roots match.

operation_union: input_operation_occurrences=92; unique_normalized_operations=44; conflicting_input_dispositions=7; targeted_verifications_performed=7

strategy_construction: final_strategy_count=21; retained_as_strategy_operations=21; represented_as_implementation_operations=14; grouped_final_strategies=9; singleton_final_strategies=12

merge_disposition: excluded_too_narrow_or_series_specific=0; excluded_too_vague=4; excluded_out_of_scope=3; excluded_evidence_unverified=2

run_coverage: final_strategies_represented_in_all_three_runs=20; final_strategies_represented_in_two_runs=1; final_strategies_represented_in_one_run=0

evidence_reconciliation: unique_sources_after_deduplication=56; evidence_labels_changed=15; evidence_labels_downgraded=2; evidence_scope_conflicts_resolved=7

sources: sources_included=56; sources_used_directly=54; full_text_examined=19

source_reconciliation: evidence_table_rows=56; supported_strategy_id_union_count=21; final_strategy_count=21; unsupported_final_strategy_ids=[]; unknown_supported_strategy_ids=[]

evidence_coverage: grouped_strategies_with_full_text_scope_support=9/9; mapped_operations_with_qualifying_evidence=35/35; unsupported_mapped_operation_ids=[]; contradictory_source_support_rows=[]

source_exclusion_audit: blocked_sources=0; overlaps_detected=0; blocked_sources_used=0

final_validation: duplicate_final_strategy_signatures=[]; unresolved_merge_conflicts=[]; json_parse=pass; final_expansion_new_strategies=0

merge_limitations: Source-access depth varied and several abstract-only records retain incomplete bibliographic metadata; unsupported breadth was narrowed or excluded rather than inferred.

| merge_id | normalized_operation | observed_in_runs | input_operation_ids | input_strategy_ids | input_dispositions | merge_disposition | final_ref | rationale |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MERGE-OP-001 | Ring-size<br>expansion<br>or<br>contractio<br>n with<br>retained<br>attachmen<br>t mapping | run00, run01, run02 | run00:GMCT-SEED-01.01; run01:GMCT-SEED-01.01; run02:GMCT-SEED-01.01 | run00:GMCT_001; run01:GMCT_001; run02:GMCT_001 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_001 | One ring-<br>member-<br>count axis<br>with<br>common<br>attachment<br>-<br>preservatio<br>n logic and<br>pooled<br>medicinal-<br>chemistry<br>support. |
| MERGE-OP-002 | Single-<br>atom ring<br>insertion<br>or deletion<br>used<br>primarily<br>to change<br>ring size | run01, run02 | run01:GMCT-SEED-04.03; run02:GMCT-DISC-002 | run01:none; run02:none | run01:merged_into; run02:merged_into | represented_as_implementation_of | GMCT_001 | A bounded<br>graph-edit<br>implement<br>ation of<br>ring-size<br>editing, not<br>an<br>independe<br>nt design<br>decision. |
| MERGE-OP-003 | Local<br>nonmacro<br>cyclic ring<br>closure by<br>formation<br>of one<br>intramolec<br>ular bond | run00, run01, run02 | run00:GMCT-SEED-02.01; run01:GMCT-SEED-02.01; run02:GMCT-SEED-02.02 | run00:GMCT_002; run01:GMCT_002; run02:GMCT_003 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_002 | Creates<br>local<br>cyclicity<br>while<br>retaining<br>endpoint<br>identity;<br>distinct<br>from<br>annulation<br>and<br>macrocycli<br>zation. |
| MERGE-OP-004 | Local<br>nonmacro<br>cyclic ring<br>opening<br>by<br>cleavage<br>of one<br>ring-<br>defining<br>bond | run00, run01, run02 | run00:GMCT-SEED-02.02; run01:GMCT-SEED-02.01; run02:GMCT-SEED-02.02 | run00:none; run01:GMCT_002; run02:GMCT_003 | run00:excluded_evidence_unverified; run01:retained_as_strategy; run02:retained_as_strategy | represented_as_implementation_of | GMCT_002 | Reverse<br>movement<br>on the<br>same<br>local-<br>cyclicity<br>axis;<br>pooled<br>full-text<br>evidence<br>rescues<br>the run00<br>exclusion. |
| MERGE-OP-005 | Ring-<br>junction<br>topology<br>editing by<br>fusion,<br>annulation,<br>deannulati<br>on,<br>bridging,<br>or spiro<br>organizati<br>on | run00, run01, run02 | run00:GMCT-SEED-02.03; run01:GMCT-SEED-02.02; run02:GMCT-SEED-02.01 | run00:none; run01:GMCT_003; run02:GMCT_002 | run00:excluded_evidence_unverified; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_003 | Changes<br>ring-<br>junction<br>topology<br>and shape<br>beyond<br>ordinary<br>one-bond<br>local<br>cyclization;<br>pooled<br>review<br>evidence<br>supports<br>retention. |
| MERGE-OP-006 | Macrocycli<br>zation of a<br>tetherable<br>small-<br>molecule<br>framework | run01, run02 | run01:GMCT-SEED-02.03; run02:GMCT-DISC-009 | run01:GMCT_021; run02:GMCT_021 | run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_021 | Macrocycl<br>e size,<br>closure-<br>site<br>coupling,<br>conformati<br>onal<br>complexity,<br>and<br>implement<br>ation risk<br>justify a<br>separate<br>special-<br>case<br>strategy. |
| MERGE-OP-007 | Ring<br>saturation,<br>partial<br>saturation,<br>or<br>aromatizat<br>ion at<br>retained<br>ring size | run00, run01, run02 | run00:GMCT-SEED-03.01; run01:GMCT-SEED-03.01; run02:GMCT-SEED-03.01 | run00:GMCT_003; run01:GMCT_004; run02:GMCT_004 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_004 | Manipulate<br>s one<br>saturation/<br>aromaticity<br>axis while<br>preserving<br>ring<br>membershi<br>p and<br>principal<br>attachment<br>s. |
| MERGE-OP-008 | Ring<br>carbon-to-<br>heteroato<br>m<br>substitutio<br>n and aza-<br>type<br>scanning<br>at fixed<br>topology | run00, run01, run02 | run00:GMCT-SEED-04.01; run01:GMCT-SEED-04.01; run02:GMCT-DISC-003; run02:GMCT-SEED-04.01 | run00:GMCT_004; run01:GMCT_005; run02:none; run02:GMCT_005 | run00:retained_as_strategy; run01:retained_as_strategy; run02:merged_into; run02:retained_as_strategy | retained_as_strategy | GMCT_005 | Directly<br>edits ring-<br>atom<br>identity<br>without<br>changing<br>ring size or<br>external<br>attachment<br>topology. |
| MERGE-OP-009 | Ring<br>heteroato<br>m-to-<br>heteroato<br>m identity<br>exchange<br>at fixed<br>topology | run00, run01, run02 | run00:GMCT-SEED-04.01; run01:GMCT-SEED-04.02; run02:GMCT-SEED-04.01 | run00:GMCT_004; run01:GMCT_005; run02:GMCT_005 | run00:retained_as_strategy; run01:represented_as_implementation_of; run02:retained_as_strategy | represented_as_implementation_of | GMCT_005 | A bounded<br>variant of<br>the same<br>ring-atom<br>identity<br>decision<br>with<br>shared<br>constraints<br>and failure<br>modes. |
| MERGE-OP-010 | Linker<br>homologat<br>ion or<br>shortening<br>at<br>preserved<br>endpoints | run00, run01, run02 | run00:GMCT-SEED-05.01; run01:GMCT-SEED-05.01; run02:GMCT-SEED-05.01 | run00:GMCT_005; run01:GMCT_006; run02:GMCT_006 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_006 | Varies path<br>length<br>while<br>retaining<br>endpoint<br>fragments<br>and<br>attachment<br>atoms. |
| MERGE-OP-011 | Linker<br>atom or<br>compact<br>functional-<br>unit<br>compositio<br>n<br>replaceme<br>nt at<br>preserved<br>endpoints | run00, run01, run02 | run00:GMCT-SEED-05.02; run01:GMCT-SEED-05.02; run02:GMCT-SEED-05.02 | run00:GMCT_006; run01:GMCT_007; run02:GMCT_007 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_007 | Changes<br>linker<br>compositio<br>n rather<br>than length<br>or<br>attachment<br>geometry. |
| MERGE-OP-012 | Linker<br>bond-<br>order,<br>hybridizati<br>on, or<br>geometric<br>-state<br>editing | run00, run01, run02 | run00:GMCT-SEED-05.03; run01:GMCT-SEED-05.03; run02:GMCT-SEED-05.03 | run00:GMCT_007; run01:GMCT_008; run02:GMCT_008 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_008 | Edits a<br>defined<br>linker<br>geometry<br>at retained<br>endpoints;<br>separated<br>from<br>generic<br>rigidificatio<br>n to<br>preserve<br>one<br>primary<br>decision<br>axis. |
| MERGE-OP-013 | Linker<br>rigidificati<br>on or<br>flexibilizati<br>on by<br>adding or<br>removing a<br>local<br>constraint | run00, run01, run02 | run00:GMCT-SEED-05.03; run01:GMCT-SEED-05.03; run02:GMCT-SEED-05.04 | run00:GMCT_007; run01:GMCT_008; run02:GMCT_009 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | represented_as_implementation_of | GMCT_017 | The<br>primary<br>decision is<br>conformati<br>onal-<br>ensemble<br>control;<br>linker<br>location is<br>a bounded<br>implement<br>ation<br>context. |
| MERGE-OP-014 | Fixed-site<br>substituen<br>t steric-<br>occupancy<br>editing by<br>addition,<br>deletion,<br>size,<br>shape, or<br>branching<br>changes | run00, run01, run02 | run00:GMCT-SEED-06.01; run01:GMCT-SEED-06.01; run02:GMCT-SEED-06.01; run02:GMCT-SEED-06.02 | run00:GMCT_008; run01:GMCT_009; run02:GMCT_010; run02:GMCT_011 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_009 | All<br>directions<br>vary local<br>occupancy<br>at one<br>retained<br>attachment<br>site with<br>common<br>enumeratio<br>n and<br>preservatio<br>n logic. |
| MERGE-OP-015 | Magic-<br>methyl or<br>local<br>methyl<br>scan at a<br>retained<br>site | run01 | run01:GMCT-DISC-001 | run01:none | run01:merged_into | represented_as_implementation_of | GMCT_009 | A methyl-<br>specific<br>implement<br>ation of<br>fixed-site<br>steric-<br>occupancy<br>editing, not<br>a separate<br>principle. |
| MERGE-OP-016 | Substituen<br>t<br>repositioni<br>ng and<br>positional<br>analogue<br>scanning,<br>including<br>halogen<br>walking | run00, run01, run02 | run00:GMCT-SEED-06.02; run01:GMCT-SEED-06.02; run02:GMCT-DISC-006; run02:GMCT-SEED-06.03 | run00:none; run01:GMCT_010; run02:none; run02:GMCT_012 | run00:excluded_evidence_unverified; run01:retained_as_strategy; run02:merged_into; run02:retained_as_strategy | retained_as_strategy | GMCT_010 | Moves a<br>retained<br>group to<br>change its<br>exit vector;<br>pooled<br>evidence<br>rescues<br>the run00<br>exclusion<br>and<br>separates<br>this from<br>fixed-site<br>occupancy. |
| MERGE-OP-017 | Local<br>functional-<br>group or<br>oxidation-<br>state<br>interconve<br>rsion on a<br>retained<br>skeleton | run00, run01, run02 | run00:GMCT-SEED-07.01; run01:GMCT-SEED-07.01; run02:GMCT-SEED-07.01 | run00:GMCT_009; run01:GMCT_011; run02:GMCT_013 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_011 | Changes<br>chemical<br>function<br>without<br>presuming<br>function<br>preservatio<br>n, unlike<br>bioisosteri<br>c<br>replaceme<br>nt. |
| MERGE-OP-018 | Late-stage<br>functional-<br>group<br>swap on<br>an<br>otherwise<br>preserved<br>molecular<br>skeleton | run01 | run01:GMCT-SEED-07.02 | run01:none | run01:merged_into | represented_as_implementation_of | GMCT_011 | Late-stage<br>timing is<br>an<br>implement<br>ation<br>context for<br>the same<br>local<br>functional-<br>group<br>identity<br>edit. |
| MERGE-OP-019 | General<br>local<br>function-<br>or<br>geometry-<br>preserving<br>bioisosteri<br>c<br>replaceme<br>nt | run00, run02 | run00:GMCT-SEED-08.01; run02:GMCT-SEED-08.01 | run00:GMCT_010; run02:GMCT_014 | run00:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_012 | Defines<br>the<br>coherent<br>principle of<br>replacing a<br>bounded<br>motif while<br>preserving<br>its<br>essential<br>role or<br>vectors. |
| MERGE-OP-020 | Carboxylic<br>-acid<br>bioisosteri<br>c<br>replaceme<br>nt | run01 | run01:GMCT-SEED-08.01 | run01:GMCT_012 | run01:retained_as_strategy | represented_as_implementation_of | GMCT_012 | A motif-<br>bounded<br>implement<br>ation of<br>local<br>bioisosteri<br>c<br>replaceme<br>nt with<br>acid-<br>specific<br>ionization<br>trade-offs. |
| MERGE-OP-021 | Amide or<br>peptide-<br>bond<br>bioisosteri<br>c<br>replaceme<br>nt | run01 | run01:GMCT-SEED-08.02 | run01:GMCT_012 | run01:represented_as_implementation_of | represented_as_implementation_of | GMCT_012 | A motif-<br>bounded<br>implement<br>ation<br>governed<br>by the<br>same role-<br>preservatio<br>n decision<br>process. |
| MERGE-OP-022 | Aromatic-<br>ring<br>bioisosteri<br>c<br>replaceme<br>nt with<br>preserved<br>attachmen<br>t geometry | run01 | run01:GMCT-SEED-08.03 | run01:GMCT_012 | run01:represented_as_implementation_of | represented_as_implementation_of | GMCT_012 | A vector-<br>preserving<br>ring-<br>surrogate<br>implement<br>ation of the<br>broader<br>local<br>bioisostere<br>principle. |
| MERGE-OP-023 | Heterocycl<br>e or<br>functional-<br>group<br>bioisosteri<br>c<br>replaceme<br>nt | run01 | run01:GMCT-SEED-08.04 | run01:GMCT_012 | run01:represented_as_implementation_of | represented_as_implementation_of | GMCT_012 | A bounded<br>motif<br>family<br>within the<br>same<br>function-<br>preserving<br>replaceme<br>nt<br>decision. |
| MERGE-OP-024 | Hydrogen-<br>to-fluorine<br>micro-<br>bioisosteri<br>c or<br>electronic<br>substitutio<br>n | run01 | run01:GMCT-DISC-002 | run01:GMCT_012 | run01:represented_as_implementation_of | represented_as_implementation_of | GMCT_012 | A local<br>atom-level<br>implement<br>ation with<br>explicit<br>electronic<br>and<br>conformati<br>onal trade-<br>offs. |
| MERGE-OP-025 | Saturated<br>C(sp3)-<br>rich three-<br>dimension<br>al<br>bioisostere<br>s of<br>aromatic<br>rings | run01 | run01:GMCT-DISC-004 | run01:none | run01:merged_into | represented_as_implementation_of | GMCT_012 | A shape-<br>and<br>vector-<br>matched<br>aromatic-<br>ring<br>surrogate<br>family<br>supported<br>by<br>dedicated<br>full-text<br>review<br>evidence. |
| MERGE-OP-026 | Carbon-<br>to-silicon<br>or silicon-<br>to-carbon<br>bioisosteri<br>c<br>replaceme<br>nt | run02 | run02:GMCT-DISC-005 | run02:none | run02:merged_into | excluded_evidence_unverified | No explicit<br>operation-<br>level<br>support | The pooled<br>evidence<br>rows<br>recognize<br>broad<br>bioisosteri<br>sm but do<br>not<br>explicitly<br>verify this<br>atom pair<br>at the<br>required<br>granularity. |
| MERGE-OP-027 | Site-<br>selective<br>hydrogen-<br>to-<br>deuterium<br>isotopic<br>substitutio<br>n | run00, run01, run02 | run00:GMCT-DISC-002; run01:GMCT-DISC-003; run02:GMCT-DISC-004 | run00:none; run01:GMCT_020; run02:none | run00:excluded_evidence_unverified; run01:retained_as_strategy; run02:merged_into | retained_as_strategy | GMCT_020 | Distinct<br>kinetic-<br>isotope<br>rationale<br>and failure<br>modes<br>justify a<br>standalone<br>special<br>case;<br>pooled<br>review<br>evidence<br>rescues<br>the run00<br>exclusion. |
| MERGE-OP-028 | Intermolec<br>ular<br>hydrogen-<br>bond<br>donor or<br>acceptor<br>pattern<br>editing | run00, run01, run02 | run00:GMCT-SEED-09.01; run01:GMCT-SEED-09.01; run02:GMCT-SEED-09.01 | run00:GMCT_011; run01:GMCT_013; run02:GMCT_015 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_013 | Directly<br>edits<br>accessible<br>donor/acce<br>ptor<br>behavior<br>and<br>remains<br>separate<br>from pKa<br>and<br>intramolec<br>ular H-<br>bond<br>design. |
| MERGE-OP-029 | N-<br>methylatio<br>n or<br>analogous<br>donor<br>masking | run02 | run02:GMCT-DISC-007 | run02:none | run02:merged_into | represented_as_implementation_of | GMCT_013 | A donor-<br>deletion<br>implement<br>ation of<br>accessible<br>hydrogen-<br>bond<br>pattern<br>editing. |
| MERGE-OP-030 | Generic<br>local-<br>polarity<br>editing<br>without a<br>specified<br>structural<br>operation | run00, run01, run02 | run00:GMCT-SEED-09.02; run01:GMCT-SEED-09.04; run02:GMCT-SEED-09.02 | run00:none; run01:none; run02:none | run00:excluded_too_vague; run01:excluded_too_vague; run02:excluded_too_vague | excluded_too_vague | Polarity is<br>an<br>outcome,<br>not one<br>edit axis | Multiple<br>independe<br>nt atom,<br>functional-<br>group,<br>ionization,<br>and<br>conformati<br>onal<br>operations<br>can<br>change<br>polarity. |
| MERGE-OP-031 | Ionization-<br>state and<br>pKa<br>editing<br>around an<br>ionizable<br>center | run00, run01, run02 | run00:GMCT-SEED-09.03; run01:GMCT-SEED-09.02; run02:GMCT-SEED-09.03 | run00:GMCT_012; run01:GMCT_014; run02:GMCT_016 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_014 | A distinct<br>protonatio<br>n-<br>equilibrium<br>design axis<br>with<br>specific<br>applicabilit<br>y and<br>trade-offs. |
| MERGE-OP-032 | Intramolec<br>ular-<br>hydrogen-<br>bond<br>creation,<br>strengthen<br>ing,<br>weakening<br>, or<br>disruption | run00, run01, run02 | run00:GMCT-DISC-001; run01:GMCT-SEED-09.03; run02:GMCT-DISC-001 | run00:GMCT_015; run01:GMCT_015; run02:GMCT_020 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_015 | Requires<br>internal<br>donor-<br>acceptor<br>geometry<br>and has<br>distinct<br>exposed-<br>polarity<br>and<br>conformati<br>onal failure<br>modes. |
| MERGE-OP-033 | Molecular<br>chameleon<br>icity or<br>dynamic<br>polarity as<br>a<br>standalone<br>edit | run01, run02 | run01:GMCT-DISC-008; run02:GMCT-DISC-010 | run01:none; run02:none | run01:excluded_too_vague; run02:excluded_too_vague | excluded_too_vague | Descriptor<br>or<br>phenotype<br>, not one<br>covalent<br>edit | Actionable<br>mechanism<br>s are<br>already<br>represente<br>d by IMHB<br>and<br>conformati<br>onal-<br>ensemble<br>strategies. |
| MERGE-OP-034 | Configurat<br>ional<br>stereoche<br>mistry<br>editing at<br>fixed<br>constitutio<br>n | run00, run01, run02 | run00:GMCT-SEED-10.01; run01:GMCT-SEED-10.01; run02:GMCT-SEED-10.01 | run00:GMCT_013; run01:GMCT_016; run02:none | run00:retained_as_strategy; run01:retained_as_strategy; run02:excluded_evidence_unverified | retained_as_strategy | GMCT_016 | Pooled<br>structural<br>and review<br>evidence<br>supports<br>controlled<br>stereoche<br>mical-state<br>compariso<br>ns despite<br>the run02<br>evidence<br>exclusion. |
| MERGE-OP-035 | Conformat<br>ional-<br>ensemble<br>restriction,<br>biasing, or<br>controlled<br>relaxation | run00, run01, run02 | run00:GMCT-SEED-10.02; run01:GMCT-SEED-10.02; run02:GMCT-SEED-10.02 | run00:none; run01:GMCT_017; run02:GMCT_017 | run00:excluded_too_vague; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_017 | Retained<br>only when<br>one<br>identifiable<br>degree of<br>freedom is<br>targeted;<br>distinct<br>topology<br>and<br>stereoche<br>mical edits<br>remain<br>separate. |
| MERGE-OP-036 | Stereoelec<br>tronic<br>conformati<br>onal<br>biasing<br>used as a<br>torsional<br>constraint | run02 | run02:GMCT-DISC-008 | run02:none | run02:merged_into | excluded_evidence_unverified | Full-text<br>grouped-<br>scope<br>support<br>not<br>establishe<br>d | The<br>accessible<br>evidence is<br>bounded<br>and<br>insufficient<br>to add this<br>as a<br>separately<br>mapped<br>implement<br>ation under<br>the<br>grouped<br>conformati<br>onal<br>strategy. |
| MERGE-OP-037 | Scaffold<br>hopping or<br>core-<br>topology<br>replaceme<br>nt with<br>pharmaco<br>phore<br>remapping | run00, run01, run02 | run00:GMCT-SEED-11.01; run01:GMCT-SEED-11.01; run02:GMCT-SEED-11.01 | run00:GMCT_014; run01:GMCT_018; run02:GMCT_018 | run00:retained_as_strategy; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_018 | A large<br>core-<br>replaceme<br>nt decision<br>distinct<br>from local<br>bioisosteri<br>c editing. |
| MERGE-OP-038 | Directional<br>molecular<br>simplificati<br>on by<br>pruning<br>nonessenti<br>al<br>structural<br>complexity | run00, run01, run02 | run00:GMCT-SEED-12.01; run01:GMCT-SEED-12.01; run02:GMCT-SEED-12.01 | run00:none; run01:GMCT_019; run02:GMCT_019 | run00:excluded_evidence_unverified; run01:retained_as_strategy; run02:retained_as_strategy | retained_as_strategy | GMCT_019 | Full-text<br>review<br>evidence<br>supports<br>the broad<br>pruning<br>principle<br>and<br>resolves<br>the run00<br>evidence<br>exclusion. |
| MERGE-OP-039 | Ring or<br>core<br>truncation<br>undertake<br>n<br>specificall<br>y as<br>structural<br>simplificati<br>on | run01 | run01:GMCT-SEED-12.02 | run01:none | run01:merged_into | represented_as_implementation_of | GMCT_019 | A bounded<br>pruning<br>implement<br>ation with<br>the same<br>minimum-<br>pharmacop<br>hore<br>decision<br>logic. |
| MERGE-OP-040 | Molecular<br>skeletal<br>editing as<br>an<br>umbrella<br>for atom<br>insertion,<br>deletion,<br>and<br>substitutio<br>n | run00, run01 | run00:GMCT-DISC-003; run01:GMCT-DISC-005 | run00:none; run01:none | run00:excluded_too_vague; run01:excluded_too_vague | excluded_too_vague | Umbrella<br>spans<br>independe<br>nt edit<br>axes | Ring-size<br>and atom-<br>identity<br>edits<br>require<br>separate<br>instruction<br>s,<br>constraints<br>, and<br>evidence. |
| MERGE-OP-041 | Late-stage<br>modificati<br>on as a<br>general<br>optimizati<br>on<br>technique | run01 | run01:GMCT-DISC-006 | run01:none | run01:excluded_too_vague | excluded_too_vague | Technique,<br>not one<br>transforma<br>tion<br>principle | Late-stage<br>timing can<br>instantiate<br>many<br>unrelated<br>covalent<br>edits. |
| MERGE-OP-042 | Matched<br>molecular<br>pair or<br>series<br>analysis as<br>an<br>optimizati<br>on<br>operation | run01 | run01:GMCT-DISC-007 | run01:none | run01:excluded_out_of_scope | excluded_out_of_scope | Cheminfor<br>matics<br>method | It analyzes<br>transforma<br>tions but is<br>not itself a<br>molecular<br>transforma<br>tion. |
| MERGE-OP-043 | Delivery-<br>only<br>prodrug<br>masking<br>that<br>regenerate<br>s the<br>unchange<br>d parent | run02 | run02:GMCT-DISC-011 | run02:none | run02:excluded_out_of_scope | excluded_out_of_scope | Delivery-<br>only<br>prodrug<br>operation | Explicitly<br>excluded<br>because it<br>does not<br>retain a<br>covalent<br>lead-<br>optimizatio<br>n edit in<br>the active<br>parent. |
| MERGE-OP-044 | Salt,<br>polymorph<br>, crystal-<br>form, or<br>particle-<br>size<br>optimizati<br>on without<br>covalent<br>editing | run02 | run02:GMCT-DISC-012 | run02:none | run02:excluded_out_of_scope | excluded_out_of_scope | No<br>covalent<br>molecular<br>transforma<br>tion | Explicitly<br>excluded<br>formulation<br>or solid-<br>state<br>optimizatio<br>n. |

## 2. Compact merged evidence

| source_id | citation | evidence_and_supported_principle | review_depth | supported_strategy_ids | limitation |
| --- | --- | --- | --- | --- | --- |
| S01 | Cuozzo A, et al.<br>SwissBioisostere<br>2021: updated<br>structural,<br>bioactivity and<br>physicochemical<br>data delivered by<br>a reshaped web<br>interface.<br>Nucleic Acids<br>Res.<br>2022;50(D1):D13<br>82-D1390. DOI:<br>10.1093/nar/gkab<br>1047. URL:<br>https://academic.<br>oup.com/nar/arti<br>cle/50/D1/D1382/<br>6426059. | [S01] Full text constructs<br>ChEMBL matched<br>molecular pairs and<br>separates one-<br>attachment side chains,<br>two-attachment linkers,<br>and three-attachment<br>scaffolds. The<br>replacement space<br>supports bounded ring-<br>atom variants, linker<br>length/composition/geom<br>etry changes, local<br>bioisosteric<br>replacements, and<br>scaffold alternatives.<br>run_00 | full-text examined | GMCT_005, GMCT_006, GMCT_007, GMCT_008, GMCT_012, GMCT_018 | Supports<br>enumeration and<br>precedent for<br>replacement<br>families, not a<br>universal<br>favorable<br>property direction<br>for any specific<br>replacement. |
| S02 | Takeuchi K,<br>Kunimoto R,<br>Bajorath J.<br>Global<br>Assessment of<br>Substituents on<br>the Basis of<br>Analogue Series.<br>J Med Chem.<br>2020;63(23):150<br>13-15020. DOI:<br>10.1021/acs.jmed<br>chem.0c01607.<br>URL:<br>https://pubmed.n<br>cbi.nlm.nih.gov/3<br>3253557/. | [S02] Analogue-series<br>analysis supports<br>systematic fixed-site<br>substituent addition,<br>deletion, size, shape, and<br>branching exploration as<br>one recurrent local-<br>occupancy decision axis.<br>run_00 | abstract/figur e examined | GMCT_009 | Substituent<br>effects remain<br>position-,<br>scaffold-, and<br>endpoint-<br>dependent. |
| S03 | Liu DH, et al.<br>Late-Stage<br>Saturation of<br>Drug Molecules.<br>J Am Chem Soc.<br>2024;146(17):118<br>66-11875. DOI:<br>10.1021/jacs.4c0<br>0807. URL:<br>https://pubmed.n<br>cbi.nlm.nih.gov/3<br>8621677/. | [S03] Matched-pair<br>analysis and direct late-<br>stage arene saturation<br>support aromatic-to-<br>saturated ring-state<br>editing and its direct<br>effects on Fsp3, shape,<br>and, for heteroarenes,<br>hydrogen bonding or<br>run_00<br>ionization.<br>PubMed | abstract/figur e examined | GMCT_004 | Does not<br>establish a<br>universally<br>favorable<br>direction for<br>potency,<br>solubility, or<br>stability. |
| S04 | Over B, et al.<br>Impact of<br>Stereospecific<br>Intramolecular<br>Hydrogen<br>Bonding on Cell<br>Permeability and<br>Physicochemical<br>Properties. J<br>Med Chem.<br>2014;57(6):2746<br>-2754. DOI:<br>10.1021/jm50005<br>9t. URL:<br>https://www.broa<br>dinstitute.org/pu<br>blications/broad1<br>29086. | [S04] Experimental<br>stereoisomer profiling<br>with NMR supports<br>configurational<br>stereochemistry editing,<br>ionization/pKa<br>consequences, and<br>geometry-dependent<br>intramolecular hydrogen<br>run_00<br>bonding. | abstract/figur e examined | GMCT_014, GMCT_015, GMCT_016 | One chemical<br>system; used for<br>structural and<br>mechanistic<br>support rather<br>than broad<br>quantitative<br>generalization. |
| S05 | Abraham MH, et<br>al. An NMR<br>method for<br>quantitative<br>assessment of<br>intramolecular<br>hydrogen<br>bonding;<br>application to<br>physicochemical,<br>environmental,<br>and biochemical<br>properties. J Org<br>Chem. 2014.<br>DOI:<br>10.1021/jo50208<br>0p. Volume,<br>issue, and pages:<br>needs<br>verification. | [S05] NMR<br>measurements across<br>OH- and NH-containing<br>compounds support<br>intramolecular-hydrogen-<br>bond propensity as an<br>experimentally<br>measurable editable<br>feature distinct from<br>nominal HBD/HBA<br>run_00<br>counts. | abstract/figur e examined | GMCT_015 | Mechanistic<br>physicochemical<br>evidence, not a<br>hit-to-lead<br>analogue<br>campaign or<br>universal<br>optimization<br>benefit. |
| S06 | Schuetz DA, et<br>al. A structure-<br>kinetic<br>relationship<br>study using<br>matched<br>molecular pair<br>analysis. RSC<br>Med Chem.<br>2020;11:1285 ff.<br>URL:<br>https://pubs.rsc.<br>org/md/article/11/<br>11/1285/689931/<br>A-structure-<br>kinetic-<br>relationship-<br>study-using. DOI<br>and complete<br>pagination:<br>needs<br>verification. | [S06] Matched molecular<br>pair analysis supports<br>localized functional-<br>group changes and<br>accessible<br>donor/acceptor pattern<br>changes as interpretable<br>molecular edits.<br>run_00 | abstract/figur e examined | GMCT_011, GMCT_013 | The measured<br>endpoint is<br>binding kinetics;<br>it does not<br>establish a<br>universal potency<br>or permeability<br>direction. |
| S07 | Dubois MAJ, et<br>al. Investigating<br>3,3-<br>diaryloxetanes as<br>potential<br>bioisosteres<br>through matched<br>molecular pair<br>analysis. RSC<br>Med Chem.<br>2021;12:2045 ff.<br>URL:<br>https://pubs.rsc.<br>org/md/article/12<br>/12/2045/731910/<br>Investigating-3-<br>3-<br>diaryloxetanes-<br>as-potential. DOI<br>and complete<br>pagination:<br>needs<br>verification. | [S07] Controlled 3,3-<br>diaryloxetane matched<br>pairs provide bounded<br>primary evidence for<br>function- and geometry-<br>seeking bioisosteric motif<br>replacement.<br>run_00 | abstract/figur e examined | GMCT_012 | Specific to the<br>diaryloxetane<br>replacement<br>family. |
| S08 | Bergner A, et al.<br>Hit Expansion<br>Approaches<br>Using Multiple<br>Similarity<br>Methods and<br>Cheminformatics<br>Analysis. 2013.<br>Journal, volume,<br>pages, DOI, and<br>stable URL:<br>needs<br>verification. | [S08] The medicinal-<br>chemistry-oriented hit-<br>expansion rule set<br>explicitly recognizes<br>expansion and<br>contraction of ring<br>assemblies while<br>retaining substituent<br>run_00<br>context. | abstract/figur e examined | GMCT_001 | Computational<br>design-operation<br>precedent; no<br>universal<br>biological or<br>ADME outcome. |
| S09 | Jurczyk J, et al.<br>Photomediated<br>ring contraction<br>of saturated<br>heterocycles.<br>Science. 2021.<br>DOI:<br>10.1126/science.<br>abi7183. URL:<br>https://www.scie<br>nce.org/doi/10.11<br>26/science.abi71<br>83. | [S09] Direct<br>experimental contraction<br>of saturated heterocycles<br>supports feasibility of<br>ring-member-count<br>reduction on drug-<br>relevant cyclic<br>frameworks.<br>run_00 | abstract/figur e examined | GMCT_001 | Primarily<br>synthetic-access<br>evidence rather<br>than medicinal-<br>property direction<br>evidence. |
| S10 | Ueno R, et al.<br>Pyrrolidine<br>synthesis via ring<br>contraction of<br>pyridines. Nat<br>Commun. 2025.<br>DOI:<br>10.1038/s41467-<br>025-57527-w.<br>URL:<br>https://www.natu<br>re.com/articles/s<br>41467-025-<br>57527-w. | [S10] Direct pyridine-to-<br>pyrrolidine editing<br>supplies an additional<br>experimentally<br>demonstrated ring-<br>contraction<br>implementation.<br>run_00 | abstract/figur e examined | GMCT_001 | Simultaneously<br>changes<br>saturation and<br>ring size, so it<br>does not isolate a<br>property effect of<br>size alone. |
| S11 | Engelhardt H, et<br>al. Start<br>Selective and<br>Rigidify: The<br>Discovery Path<br>toward a Next<br>Generation of<br>EGFR Tyrosine<br>Kinase Inhibitors.<br>J Med Chem.<br>2019;62(22):102<br>72-10293. DOI:<br>10.1021/acs.jmed<br>chem.9b01169.<br>PMID: 31689114.<br>URL:<br>https://pubmed.n<br>cbi.nlm.nih.gov/3<br>1689114/. | [S11] A medicinal-<br>chemistry optimization<br>series uses<br>macrocyclization for<br>conformational<br>organization, supporting<br>macrocyclization as a<br>lead-optimization<br>run_00<br>operation.<br>PubMed | abstract/figur e examined | GMCT_021 | Series-specific<br>and does not<br>support ordinary<br>local ring opening<br>or a universal<br>macrocycle<br>benefit. |
| S12 | Dalke A, Hert J,<br>Kramer C.<br>mmpdb: An<br>Open-Source<br>Matched<br>Molecular Pair<br>Platform for<br>Large<br>Multiproperty<br>Data Sets. J<br>Chem Inf Model.<br>2018;58(5):902<br>ff. URL:<br>https://pubs.acs.<br>org/jcisd8/article<br>/58/5/902/86373<br>8/mmpdb-An-<br>Open-Source-<br>Matched-<br>Molecular-Pair.<br>DOI and<br>complete<br>pagination:<br>needs<br>verification. | [S12] Establishes a<br>computational framework<br>for compiling matched<br>molecular<br>transformations from<br>compound-property<br>run_00<br>data. | abstract/figur e examined | none | Methodological<br>background only;<br>it does not<br>directly support a<br>particular final<br>strategy. |
| S13 | Wirth M, Zoete V,<br>Michielin O,<br>Sauer WHB.<br>SwissBioisostere:<br>a database of<br>molecular<br>replacements for<br>ligand design.<br>Nucleic Acids<br>Res.<br>2013;41:D1137-<br>D1143. URL:<br>https://pubmed.n<br>cbi.nlm.nih.gov/2<br>3161688/. DOI:<br>needs<br>verification. | [S13] The original<br>SwissBioisostere<br>database supplies data-<br>driven precedent for local<br>bioisosteric replacement<br>and pharmacophore-<br>aware scaffold<br>replacement.<br>run_00 | abstract/figur e examined | GMCT_012, GMCT_018 | Replacement<br>occurrence does<br>not guarantee<br>retained activity<br>or favorable<br>properties. |
| S14 | Zhang F, Sasmal<br>HS, Rana D,<br>Glorius F.<br>Switchable and<br>Chemoselective<br>Arene<br>Hydrogenation<br>for Late-Stage<br>Saturation. J Am<br>Chem Soc.<br>2024;146:18682<br>ff. DOI:<br>10.1021/jacs.4c0<br>5883. URL:<br>https://pubmed.n<br>cbi.nlm.nih.gov/3<br>8934861/. | [S14] Selective late-<br>stage hydrogenation<br>supports controlled<br>aromatic-to-saturated<br>ring editing and the<br>direct increase in sp3<br>run_00<br>character. | abstract/figur e examined | GMCT_004 | Primarily<br>feasibility<br>evidence;<br>property<br>improvement is<br>not assumed. |
| S15 | Alberga D, et al.<br>A Reinforcement<br>Learning-Guided<br>Genetic<br>Algorithm …<br>(ALCHIMIA). J<br>Chem Inf Model.<br>2026. DOI:<br>10.1021/acs.jcim.<br>6c00397. URL:<br>https://pubs.acs.<br>org/doi/10.1021/a<br>cs.jcim.6c00397. | [S15] The abstract<br>reports a vocabulary of<br>medicinal-chemistry-<br>inspired transformation<br>operations and serves as<br>a taxonomy check.<br>run_00 | abstract/figur e examined | none | Accessible<br>material does not<br>enumerate<br>operations at<br>sufficient<br>granularity to<br>support a final<br>card. |
| S16 | Meanwell NA.<br>The Influence of<br>Bioisosteres in<br>Drug Design.<br>2014. PMCID:<br>PMC7416817.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC7416817/.<br>Journal, volume,<br>pages, and DOI:<br>needs<br>verification. | [S16] Full-text review<br>explicitly treats atom,<br>functional-group, ring,<br>and higher-order<br>bioisosteres, including H-<br>to-F, and explains<br>associated hydrogen-<br>bond and pKa effects. It<br>supports the complete<br>local-bioisostere<br>principle and bounded H-<br>bond/pKa mechanisms.<br>run_01<br>run_02 | full-text examined | GMCT_012, GMCT_013, GMCT_014 | Nominal<br>isosterism is<br>context-<br>dependent;<br>activity and<br>ADME<br>preservation<br>cannot be<br>assumed. |
| S17 | Kumari S,<br>Carmona AV,<br>Tiwari AK,<br>Trippier PC.<br>Amide Bond<br>Bioisosteres:<br>Strategies,<br>Synthesis, and<br>Successes.<br>2020. PMCID:<br>PMC7666045.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC7666045<br>/. Journal,<br>volume, pages,<br>and DOI: needs<br>verification. | [S17] Full-text review<br>supports amide and<br>peptide-bond surrogate<br>families as bounded<br>implementations of local<br>bioisosteric replacement.<br>run_01 | full-text examined | GMCT_012 | Surrogates differ<br>materially in<br>geometry,<br>hydrogen<br>bonding, polarity,<br>stability, and<br>electronics. |
| S18 | Tsien et al.<br>Three-<br>dimensional<br>saturated<br>C(sp3)-rich<br>bioisosteres for<br>aromatic rings.<br>PMCID:<br>PMC11823177.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC11823177<br>/. Complete<br>bibliography:<br>needs<br>verification. | [S18] Full-text review of<br>saturated C(sp3)-rich<br>aromatic-ring surrogates<br>supports arene<br>bioisosterism, associated<br>saturation/shape<br>changes, and<br>conformational-ensemble<br>consequences.<br>run_01 | full-text examined | GMCT_004, GMCT_012, GMCT_017 | Direct<br>hydrogenation of<br>a retained ring<br>can behave<br>differently from<br>replacing it with a<br>new surrogate. |
| S19 | Lassalas P, et al.<br>Structure<br>Property<br>Relationships of<br>Carboxylic Acid<br>Isosteres. J Med<br>Chem. 2016.<br>PMCID:<br>PMC4833640.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC4833640<br>/. Volume, pages,<br>and DOI: needs<br>verification. | [S19] Systematic<br>experimental comparison<br>of carboxylic acids and<br>acid isosteres supports<br>acid-surrogate<br>replacement and its<br>coupling to acidity and<br>ionization design.<br>run_01 | full-text examined | GMCT_012, GMCT_014 | Acidic-motif<br>results should not<br>be generalized<br>quantitatively to<br>unrelated<br>bioisosteres. |
| S20 | Bauer MR, et al.<br>Put a ring on it:<br>application of<br>small aliphatic<br>rings in<br>medicinal<br>chemistry. RSC<br>Med Chem.<br>2021. PMCID:<br>PMC8083977.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC8083977/<br>. Volume, pages,<br>and DOI: needs<br>verification. | [S20] Full-text review of<br>small aliphatic rings<br>covers ring-size<br>variation, local<br>cyclization,<br>fused/bridged/spiro<br>organization, linker<br>constraints, and<br>conformational<br>preorganization.<br>run_01<br>run_02 | full-text examined | GMCT_001, GMCT_002, GMCT_003, GMCT_017 | Small-ring<br>examples do not<br>cover every<br>macrocyclic<br>regime and do<br>not make rigidity<br>or Fsp3<br>universally<br>favorable. |
| S21 | Jurczyk J, Woo<br>J, Kim SF,<br>Dherange BD,<br>Sarpong R, Levin<br>MD. Single-atom<br>logic for<br>heterocycle<br>editing. Nat<br>Synth.<br>2022;1(5):352-<br>364. DOI:<br>10.1038/s44160-<br>022-00052-1.<br>PMCID:<br>PMC9355079.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC9355079/<br>. | [S21] Full text classifies<br>heterocycle skeletal<br>editing by atom insertion,<br>deletion, and<br>substitution, supporting<br>ring-size<br>implementations and<br>both carbon/heteroatom<br>and<br>heteroatom/heteroatom<br>ring-atom editing.<br>run_01<br>PubMed Central (… | full-text examined | GMCT_001, GMCT_005 | Emphasis is<br>synthetic<br>enablement;<br>medicinal<br>outcomes remain<br>series- and<br>target-<br>dependent. |
| S22 | Leach AR, et al.<br>Matched<br>Molecular Pairs<br>as a Guide in the<br>Optimization of<br>Pharmaceutical<br>Properties; A<br>Study of<br>Aqueous<br>Solubility, Plasma<br>Protein Binding<br>and Oral<br>Exposure. J Med<br>Chem. 2006.<br>DOI:<br>10.1021/jm06052<br>33. | [S22] Matched-pair<br>pharmaceutical data<br>support short linker<br>homologation, linker<br>composition<br>replacement, and small<br>fixed-site substituent<br>edits as enumerable<br>medicinal-chemistry<br>run_01<br>operations. | abstract/figur e examined | GMCT_006, GMCT_007, GMCT_009 | Dataset trends do<br>not prescribe the<br>direction of any<br>individual<br>property<br>response. |
| S23 | OʼBoyle NM, et<br>al. Using<br>Matched<br>Molecular Series<br>as a Predictive<br>Tool to Optimize<br>Biological<br>Activity. PMCID:<br>PMC3968889.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC3968889<br>/. Complete<br>bibliography:<br>needs<br>verification. | [S23] Full-text matched-<br>series analysis supports<br>systematic small linker-<br>length and fixed-site<br>substituent-occupancy<br>enumeration around a<br>retained molecular<br>run_01<br>context. | full-text examined | GMCT_006, GMCT_009 | Transfer depends<br>on local context<br>and sufficient<br>analogue history. |
| S24 | Pinheiro PDSM,<br>Franco LS, Fraga<br>CAM. The Magic<br>Methyl and Its<br>Tricks in Drug<br>Discovery and<br>Development.<br>Pharmaceuticals<br>(Basel).<br>2023;16(8):1157.<br>DOI:<br>10.3390/ph16081<br>157. PMCID:<br>PMC10457765.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC1045776<br>5/. | [S24] Full text reviews<br>site-dependent methyl<br>addition as a fixed-site<br>occupancy edit that can<br>also reveal exit-<br>vector/position effects<br>and conformational bias.<br>run_01<br>PubMed Central (… | full-text examined | GMCT_009, GMCT_010, GMCT_017 | Large “magic<br>methyl” effects<br>are exceptional<br>and highly<br>context-<br>dependent. |
| S25 | Caron G, et al.<br>Intramolecular<br>hydrogen<br>bonding: An<br>opportunity for<br>improved design<br>in medicinal<br>chemistry. Med<br>Res Rev. 2019.<br>DOI:<br>10.1002/med.215<br>62. URL:<br>https://onlinelibra<br>ry.wiley.com/doi/1<br>0.1002/med.2156<br>2. | [S25] Full-text review<br>distinguishes deliberate<br>IMHB creation/disruption<br>from simple HBD/HBA<br>counts and supports<br>geometry-dependent<br>editing of accessible<br>hydrogen-bond patterns<br>and internal H bonds.<br>run_01<br>run_02 | full-text examined | GMCT_013, GMCT_015 | IMHB formation<br>depends on<br>geometry,<br>solvent,<br>protonation, and<br>competition with<br>external<br>interactions. |
| S26 | Manallack DT.<br>The pKa<br>Distribution of<br>Drugs:<br>Application to<br>Drug Discovery.<br>PMCID:<br>PMC2754920.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC2754920/<br>. Complete<br>bibliography:<br>needs<br>verification. | [S26] Full-text analysis<br>establishes pKa and<br>charge-state distribution<br>as a distinct molecular-<br>design variable<br>connected to pH-<br>dependent<br>physicochemical<br>run_01<br>behavior. | full-text examined | GMCT_014 | Does not<br>prescribe an<br>optimal pKa for a<br>particular target<br>or series. |
| S27 | Wang S, et al.<br>Structural<br>simplification: an<br>efficient strategy<br>in lead<br>optimization.<br>PMCID:<br>PMC6804494.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC6804494<br>/. Complete<br>bibliography:<br>needs<br>verification. | [S27] Full-text review<br>supports directional<br>molecular simplification,<br>including ring<br>deletion/opening and<br>core truncation while<br>retaining essential<br>pharmacophoric<br>run_01<br>elements. | full-text examined | GMCT_002, GMCT_019 | Pruning can<br>remove<br>productive<br>contacts or<br>conformational<br>control; favorable<br>outcomes are not<br>automatic. |
| S28 | Abdelraheem<br>EMM, et al.<br>Macrocycles:<br>MCR synthesis<br>and applications<br>in drug<br>discovery.<br>PMCID:<br>PMC6280654.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC6280654<br>/. Complete<br>bibliography:<br>needs<br>verification. | [S28] Full-text review<br>supports<br>macrocyclization as a<br>distinct large topology<br>edit used in drug<br>run_01<br>discovery. | full-text examined | GMCT_021 | Substantial<br>synthetic<br>emphasis;<br>successful<br>closure does not<br>ensure favorable<br>permeability,<br>potency, or<br>conformation. |
| S29 | Olanders G,<br>Alogheli H,<br>Brandt P, Karlén<br>A.<br>Conformational<br>analysis of<br>macrocycles:<br>comparing<br>general and<br>specialized<br>methods. J<br>Comput Aided<br>Mol Des.<br>2020;34(3):231-<br>252. DOI:<br>10.1007/s10822-<br>020-00277-2.<br>PMCID:<br>PMC7036058.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC7036058<br>/. | [S29] Full-text<br>conformational analysis<br>supports deliberate<br>conformational-ensemble<br>editing and the special<br>conformational<br>complexity of<br>macrocycles.<br>run_01<br>PubMed Central (… | full-text examined | GMCT_017, GMCT_021 | Does not<br>establish a<br>universal<br>biological<br>advantage for<br>macrocyclization<br>or rigidification. |
| S30 | Toenjes ST,<br>Gustafson JL.<br>Atropisomerism<br>in medicinal<br>chemistry:<br>challenges and<br>opportunities.<br>Future Med<br>Chem.<br>2018;10:409-<br>422. DOI:<br>10.4155/fmc-<br>2017-0152. URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC5967358<br>/. | [S30] Full-text review of<br>atropisomerism supports<br>explicit control and<br>enumeration of<br>configurationally stable<br>stereochemical states.<br>run_01 | full-text examined | GMCT_016 | Examples center<br>on axial<br>stereochemistry;<br>quantitative<br>effects do not<br>transfer<br>automatically to<br>other stereogenic<br>elements. |
| S31 | Gillis EP, et al.<br>Applications of<br>Fluorine in<br>Medicinal<br>Chemistry. J Med<br>Chem.<br>2015;58:8315-<br>8359. DOI:<br>10.1021/acs.jmed<br>chem.5b00258. | [S31] Review evidence<br>supports H-to-F as a<br>bounded bioisosteric<br>implementation and<br>documents fluorine-<br>driven changes in<br>electronics and acid/base<br>run_01<br>behavior. | abstract/figur e examined | GMCT_012, GMCT_014 | Fluorination<br>changes several<br>variables<br>simultaneously<br>and has no<br>universal ADME<br>or potency<br>direction. |
| S32 | Di Martino RMC,<br>Maxwell BD,<br>Pirali T.<br>Deuterium in<br>drug discovery:<br>progress,<br>opportunities<br>and challenges.<br>Nat Rev Drug<br>Discov.<br>2023;22:562-<br>584. DOI:<br>10.1038/s41573-<br>023-00703-8.<br>URL:<br>https://www.natu<br>re.com/articles/s<br>41573-023-<br>00703-8. | [S32] Review supports<br>site-selective H-to-D<br>substitution as a distinct<br>isotope-editing axis<br>based on kinetic isotope<br>effects at mechanistically<br>relevant C-H cleavage<br>run_01<br>sites. | abstract/figur e examined | GMCT_020 | Benefit requires<br>the labeled<br>cleavage to be<br>kinetically<br>relevant;<br>metabolic<br>switching can<br>negate it. |
| S33 | Ertl P, et al. Ring<br>replacement<br>recommender:<br>Ring<br>modifications for<br>improving<br>biological<br>activity. Eur J<br>Med Chem.<br>2022; article<br>114483. DOI:<br>10.1016/j.ejmech.<br>2022.114483. | [S33] Ring-replacement<br>analysis supports<br>bounded exploration of<br>ring size, junction<br>topology, saturation,<br>ring-atom identity, and<br>substitution position.<br>run_01 | abstract/figur e examined | GMCT_001, GMCT_003, GMCT_004, GMCT_005, GMCT_010 | Empirical<br>recommendations<br>are ring-focused<br>and do not imply<br>causal<br>improvement for<br>a particular<br>target. |
| S34 | Huo T, et al.<br>Late-stage<br>modification of<br>bioactive<br>compounds.<br>2023. PMCID:<br>PMC10935128.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC1093512<br>8/. Journal,<br>volume, pages,<br>and DOI: needs<br>verification. | [S34] Full-text review of<br>late-stage diversification<br>supports local functional-<br>group interconversion<br>and small substituent<br>diversification on an<br>otherwise preserved<br>run_01<br>skeleton. | full-text examined | GMCT_009, GMCT_011 | Late-stage<br>modification is an<br>enablement<br>umbrella; only the<br>bounded edit<br>families are<br>credited. |
| S35 | Berlin CB, et al.<br>Quantification of<br>Hydrogen Bond<br>Donating<br>Ability... 2024.<br>PMCID:<br>PMC11305090.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC1130509<br>0/. Complete title<br>and bibliography:<br>needs<br>verification. | [S35] Full-text treatment<br>of graded hydrogen-<br>bond donating ability<br>supports addition,<br>deletion, masking, or<br>attenuation of donor<br>behavior as an explicit<br>run_01<br>edit. | full-text examined | GMCT_013 | Relationships<br>vary with<br>chemical<br>environment and<br>endpoint. |
| S36 | Rafi SB, et al.<br>Predicting and<br>Improving the<br>Membrane<br>Permeability of<br>Peptidic Small<br>Molecules. J<br>Med Chem.<br>2012;55:3163-<br>3169. PMCID:<br>PMC3325374.<br>URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC3325374/<br>. | [S36] Full-text<br>experimental design work<br>supports donor/acceptor<br>pattern editing and<br>positioned donor-<br>acceptor pairs used to<br>create IMHBs that<br>change exposed polarity.<br>run_01 | full-text examined | GMCT_013, GMCT_015 | Bounded<br>peptidic-small-<br>molecule context;<br>permeability<br>results are not<br>universal. |
| S37 | Brown N, Jacoby<br>E. On scaffolds<br>and hopping in<br>medicinal<br>chemistry. Mini<br>Rev Med Chem.<br>2006;6:1217-<br>1229. DOI:<br>10.2174/1389557<br>06778742768. | [S37] Review explicitly<br>recognizes scaffold<br>hopping as replacement<br>of a central framework<br>while seeking to retain<br>pharmacophoric<br>relationships.<br>run_01 | abstract/figur e examined | GMCT_018 | Scaffold<br>definitions are<br>representation-<br>dependent and<br>activity<br>preservation is<br>not guaranteed. |
| S38 | Lovering F,<br>Bikker J,<br>Humblet C.<br>Escape from<br>Flatland:<br>Increasing<br>Saturation as an<br>Approach to<br>Improving<br>Clinical Success.<br>J Med Chem.<br>2009;52:6752-<br>6756. DOI:<br>10.1021/jm90124<br>1e. | [S38] Large-set analysis<br>supports saturation/Fsp3<br>and three-dimensionality<br>as meaningful ring-state<br>and conformational<br>design variables.<br>run_01<br>run_02 | abstract/figur e examined | GMCT_004, GMCT_017 | Observational<br>association is not<br>proof that<br>saturating an<br>individual<br>molecule will<br>improve<br>development<br>outcomes. |
| S39 | Sheridan RP. The<br>most common<br>chemical<br>replacements in<br>drug-like<br>compounds. J<br>Chem Inf<br>Comput Sci.<br>2002. Volume,<br>pages, DOI, and<br>stable URL:<br>needs<br>verification. | [S39] Cheminformatics<br>extraction of common<br>replacements supports<br>reusable linker-length,<br>linker-composition, and<br>functional-group-<br>interconversion families.<br>run_01 | abstract/figur e examined | GMCT_006, GMCT_007, GMCT_011 | Replacement<br>frequency is not<br>evidence of<br>favorable<br>property<br>direction. |
| S40 | Manallack DT,<br>Prankerd RJ,<br>Yuriev E, Oprea<br>TI, Chalmers DK.<br>The significance<br>of acid/base<br>properties in<br>drug discovery.<br>Chem Soc Rev.<br>2013;42:485-<br>496. DOI:<br>10.1039/C2CS35<br>348B. URL:<br>https://pmc.ncbi.<br>nlm.nih.gov/articl<br>es/PMC3641858/<br>. | [S40] Full-text review<br>supports<br>structural/electronic<br>tuning of acid/base<br>behavior as an<br>independent ionization<br>and pKa design axis.<br>run_01 | full-text examined | GMCT_014 | Optimal ionization<br>depends on<br>target,<br>compartment,<br>route, and<br>exposure<br>objective. |
| S41 | Aldeghi M, et al.<br>Two- and three-<br>dimensional<br>rings in drugs.<br>Chem Biol Drug<br>Des.<br>2014;83:450-<br>461. DOI:<br>10.1111/cbdd.122<br>60. | [S41] Comparative<br>analysis of planar and<br>three-dimensional rings<br>supports ring-junction<br>shape diversity,<br>saturation-associated<br>dimensionality, and ring-<br>based conformational<br>organization.<br>run_01 | abstract/figur e examined | GMCT_003, GMCT_004, GMCT_017 | Descriptive<br>occurrence in<br>drugs does not<br>establish<br>directional<br>benefit. |
| S42 | Clarke AK,<br>Unsworth WP. A<br>happy medium:<br>the synthesis of<br>medicinally<br>important<br>medium-sized<br>rings via ring<br>expansion. Chem<br>Sci.<br>2020;11:2876-<br>2881. DOI:<br>10.1039/D0SC00<br>568A. URL:<br>https://doi.org/10<br>.1039/D0SC0056<br>8A. | [S42] Review of<br>medicinally relevant ring<br>expansion supports the<br>expansion direction of<br>ring-size editing.<br>run_02 | abstract/figur e examined | GMCT_001 | Primarily<br>synthetic-access<br>precedent; no<br>general<br>optimization<br>outcome. |
| S43 | Tang et al.<br>Harnessing the<br>cyclization<br>strategy for new<br>drug discovery.<br>2022. Journal,<br>volume, pages,<br>DOI, and stable<br>URL: needs<br>verification. | [S43] Review recognizes<br>ordinary cyclization,<br>annulation, and<br>macrocyclization as<br>distinct bounded<br>implementations of cyclic<br>topology design.<br>run_02 | abstract/figur e examined | GMCT_002, GMCT_003, GMCT_021 | Cyclization is<br>heterogeneous<br>and does not<br>imply that every<br>closure improves<br>affinity or<br>disposition. |
| S44 | Ertl P. Ring<br>systems in<br>medicinal<br>chemistry: A<br>cheminformatics<br>analysis. 2025.<br>Journal, volume,<br>pages, DOI, and<br>stable URL:<br>needs<br>verification. | [S44] Cheminformatics<br>analysis supports ring-<br>junction/topology<br>exploration and ring-<br>atom/heteroatom identity<br>as meaningful ring-<br>design variables.<br>run_02 | abstract/figur e examined | GMCT_003, GMCT_005 | Does not predict<br>the activity<br>direction of a<br>specific topology<br>or atom edit. |
| S45 | Sun H, Tawa G,<br>Wallqvist A.<br>Classification of<br>scaffold-hopping<br>approaches.<br>Drug Discov<br>Today.<br>2012;17:310-<br>324. DOI:<br>10.1016/j.drudis.2<br>011.10.024. URL:<br>https://doi.org/10<br>.1016/j.drudis.201<br>1.10.024. | [S45] Scaffold-hopping<br>classification recognizes<br>ring opening/closure,<br>heterocycle replacement,<br>and larger topology<br>changes as medicinal-<br>chemistry operations.<br>run_02 | abstract/figur e examined | GMCT_002, GMCT_005, GMCT_018 | Classification<br>precedent does<br>not guarantee<br>preservation of<br>binding mode or<br>activity. |
| S46 | Wu et al.<br>Applications of<br>‘linkersʼ in<br>fragment-based<br>drug design.<br>Bioorg Chem.<br>2022;127:105921<br>. DOI:<br>10.1016/j.bioorg.<br>2022.105921.<br>URL:<br>https://doi.org/10<br>.1016/j.bioorg.20<br>22.105921. | [S46] Linker review<br>distinguishes length,<br>composition, bond<br>geometry, and<br>conformational<br>organization, supporting<br>these as separate linker<br>or ensemble-editing<br>run_02<br>decisions. | abstract/figur e examined | GMCT_006, GMCT_007, GMCT_008, GMCT_017 | Fragment-based<br>focus; no<br>universal property<br>consequences<br>across all small-<br>molecule<br>programs. |
| S47 | Hajduk PJ, Sauer<br>DR. Statistical<br>analysis of the<br>effects of<br>common<br>chemical<br>substituents on<br>ligand potency. J<br>Med Chem.<br>2008;51:553-<br>564. DOI:<br>10.1021/jm07083<br>8y. URL:<br>https://doi.org/10<br>.1021/jm070838y<br>. | [S47] Statistical analysis<br>of common substituent<br>changes supports fixed-<br>site size/shape/branching<br>and addition/deletion<br>run_02<br>scans. | abstract/figur e examined | GMCT_009 | Aggregate effects<br>are strongly<br>context-<br>dependent. |
| S48 | Schönherr H,<br>Cernak T.<br>Profound Methyl<br>Effects in Drug<br>Discovery and a<br>Call for New C-H<br>Methylation<br>Reactions.<br>Angew Chem Int<br>Ed.<br>2013;52:12256-<br>12267. DOI:<br>10.1002/anie.201<br>303207. URL:<br>https://doi.org/10<br>.1002/anie.20130<br>3207. | [S48] Review of H-to-<br>methyl substitution<br>supplies a concrete<br>fixed-site substituent-<br>occupancy<br>implementation.<br>run_02 | abstract/figur e examined | GMCT_009 | Methyl effects are<br>unusually site-<br>and series-<br>dependent. |
| S49 | Pennington LD,<br>Aquila BM, Choi<br>Y, Valiulin RA,<br>Muegge I.<br>Positional<br>Analogue<br>Scanning: An<br>Effective<br>Strategy for<br>Multiparameter<br>Optimization in<br>Drug Design. J<br>Med Chem.<br>2020;63:8956-<br>8976. DOI:<br>10.1021/acs.jmed<br>chem.9b02092.<br>URL:<br>https://doi.org/10<br>.1021/acs.jmedch<br>em.9b02092. | [S49] Perspective<br>explicitly recognizes<br>positional analogue<br>scanning as systematic<br>relocation of retained<br>substituents or atom<br>edits around a scaffold.<br>run_02 | abstract/figur e examined | GMCT_010 | Positional walks<br>can show<br>discontinuous,<br>series-specific<br>SAR. |
| S50 | Griffen E, Leach<br>AG, Robb GR,<br>Warner DJ.<br>Matched<br>Molecular Pairs<br>as a Medicinal<br>Chemistry Tool. J<br>Med Chem.<br>2011;54:7739-<br>7750. DOI:<br>10.1021/jm20045<br>2d. URL:<br>https://doi.org/10<br>.1021/jm200452d<br>. | [S50] Matched-<br>molecular-pair review<br>supports local functional-<br>group changes and<br>donor/acceptor-changing<br>edits as interpretable<br>medicinal-chemistry<br>run_02<br>operations. | abstract/figur e examined | GMCT_011, GMCT_013 | MMP effects<br>depend on<br>chemical context<br>and do not set a<br>universal property<br>direction. |
| S51 | Manallack DT.<br>The acid-base<br>profile of a<br>contemporary<br>set of drugs:<br>implications for<br>drug discovery.<br>SAR QSAR<br>Environ Res.<br>2009;20:611-<br>655. DOI:<br>10.1080/106293<br>60903438313.<br>URL:<br>https://doi.org/10<br>.1080/10629360<br>903438313. | [S51] Acid/base profile<br>analysis provides<br>mechanistic support for<br>deliberate structural<br>tuning of ionization.<br>run_02 | abstract/figur e examined | GMCT_014 | Supports<br>importance and<br>mechanism rather<br>than a statistically<br>general outcome<br>for any one edit. |
| S52 | de Sena M.<br>Pinheiro P,<br>Rodrigues DA, do<br>Couto Maia R,<br>Thota S, Fraga<br>CAM. The Use of<br>Conformational<br>Restriction in<br>Medicinal<br>Chemistry. Curr<br>Top Med Chem.<br>2019;19:1712-<br>1733. DOI:<br>10.2174/1568026<br>6196661907122<br>05025. URL:<br>https://doi.org/10<br>.2174/156802661<br>9666190712205<br>025. | [S52] Medicinal-<br>chemistry review<br>explicitly supports<br>conformational<br>restriction and<br>preorganization around<br>identified flexible<br>degrees of freedom.<br>run_02 | abstract/figur e examined | GMCT_017 | Benefit requires<br>overlap with<br>productive<br>conformations. |
| S53 | Kuhn B, Mohr P,<br>Stahl M.<br>Intramolecular<br>Hydrogen<br>Bonding in<br>Medicinal<br>Chemistry. J Med<br>Chem.<br>2010;53:2601-<br>2611. DOI:<br>10.1021/jm10008<br>7s. URL:<br>https://doi.org/10<br>.1021/jm100087s. | [S53] Independent<br>review precedent<br>supports analysis and<br>deliberate engineering of<br>intramolecular hydrogen<br>bonds as determinants of<br>conformation and<br>effective polarity.<br>run_02 | abstract/figur e examined | GMCT_015 | Formation and<br>benefit require<br>validation in the<br>relevant<br>environment. |
| S54 | Morizzo et al.<br>Scouting human<br>A3 adenosine<br>receptor<br>antagonist<br>binding… 2007.<br>URL:<br>https://pubmed.n<br>cbi.nlm.nih.gov/1<br>8047262/.<br>Complete title,<br>journal, volume,<br>pages, and DOI:<br>needs<br>verification. | [S54] A primary<br>medicinal-chemistry<br>series explicitly applies<br>molecular simplification<br>to shorten and simplify a<br>lead while retaining or<br>improving activity.<br>run_02 | abstract/figur e examined | GMCT_019 | One target and<br>series do not<br>establish broad<br>property benefits. |
| S55 | Ritchie TJ,<br>Macdonald SJF,<br>et al. The impact<br>of aromatic ring<br>count on<br>compound<br>developability:<br>further insights<br>by examining<br>carbo- and<br>hetero-aromatic<br>and -aliphatic<br>ring types. Drug<br>Discov Today.<br>2011. URL:<br>https://pubmed.n<br>cbi.nlm.nih.gov/2<br>1129497/.<br>Volume, pages,<br>and DOI: needs<br>verification. | [S55] Compound-level<br>analysis reinforces<br>aromatic versus aliphatic<br>ring character as a<br>meaningful<br>saturation/design<br>run_02<br>variable. | abstract/figur e examined | GMCT_004 | Not a matched<br>transformation<br>and cannot<br>establish the<br>outcome of<br>editing a specific<br>ring. |
| S56 | Langdon SR, Ertl<br>P, Brown N.<br>Bioisosteric<br>Replacement and<br>Scaffold Hopping<br>in Lead<br>Generation and<br>Optimization.<br>Mol Inform. 2010.<br>DOI:<br>10.1002/minf.201<br>000019. URL:<br>https://doi.org/10<br>.1002/minf.20100<br>0019. | [S56] Review<br>distinguishes local<br>bioisosteric replacement<br>from larger scaffold<br>hopping and supports<br>both as separate lead-<br>optimization decisions.<br>run_02 | abstract/figur e examined | GMCT_012, GMCT_018 | Nominal<br>pharmacophore<br>preservation does<br>not guarantee the<br>same binding<br>mode or activity. |

## 3. Final machine-readable JSON strategy library

```json
{
  "target_property": "general_medicinal_chemistry_transformation",
  "library_name":
"general_medicinal_chemistry_transformation_strategy_library",
  "library_version": "draft_v0.4",
  "description": "Compact literature-curated molecular transformation principles used in small-molecule medicinal chemistry during hit-to-lead and lead optimization.",
  "strategies": [
    {
      "strategy_id": "GMCT_001",
      "strategy_name": "Ring-size editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "ring_size",
      "required_motif": [
        "An existing nonmacrocyclic carbocycle or heterocycle whose member count can change while its principal attachment map remains interpretable."
      ],
      "edit_instruction": "Expand or contract the ring by a small number of atoms while retaining attachment identities, substitution order, and the intended pharmacophoric role of the cyclic element.",
      "property_liability_or_mechanism": [
        "Useful when ring strain, pocket occupancy, substituent spacing, or ring conformational preference is a plausible optimization variable; downstream activity and ADME effects are context-dependent."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core",
        "side_chain"
      ],
      "applicable_when": [
        "Adjacent ring sizes are chemically accessible and the original ring perimeter is not known to be indispensable.",
        "Key substituents can be remapped without introducing an unrelated atom-identity or saturation edit."
      ],
      "preserve_constraints": [
        "attachment identities",
        "substituent ordering around the ring",
        "essential pharmacophoric groups",
        "stereochemistry outside the edited ring"
      ],
      "expected_directional_changes": [
        "alter_ring_size",
        "alter_ring_strain",
        "alter_exit_vector_spacing",
        "alter_molecular_shape",
        "alter_conformational_ensemble"
      ],
      "tradeoff_watchlist": [
        "loss of pocket complementarity",
        "new stereochemical or conformational complexity",
        "ring strain",
        "synthetic accessibility"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "1,3-disubstituted cyclopentane",
          "to": "corresponding 1,3-disubstituted cyclohexane with the same substituent identities"
        }
      ],
      "enumeration_variants": [
        "one-atom ring expansion",
        "one-atom ring contraction",
        "bounded adjacent-ring-size scan"
      ]
    },
    {
      "strategy_id": "GMCT_002",
      "strategy_name": "Local ring closure and opening",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "local_cyclicity",
      "required_motif": [
        "A nonmacrocyclic open segment with two connectable atoms, or a small/medium ring containing one nonessential ring-defining bond whose cleavage preserves the pharmacophore path."
      ],
      "edit_instruction": "Interconvert an open segment and its nonmacrocyclic cyclic counterpart by forming or cleaving one ring-defining bond while retaining endpoint identities, atom order, and key pharmacophoric groups.",
      "property_liability_or_mechanism": [
        "Useful for testing whether local flexibility, cyclic presentation, or conformational preorganization is important; the preferred direction is series-dependent."
      ],
      "allowed_modification_scope": [
        "linker",
        "side_chain",
        "ring_system"
      ],
      "applicable_when": [
        "A low-strain closure geometry or interpretable opening path exists.",
        "The edit does not create a macrocycle or independently reorganize ring-junction topology."
      ],
      "preserve_constraints": [
        "endpoint atom identities",
        "pharmacophore connectivity",
        "required formal charge",
        "essential substituent vectors"
      ],
      "expected_directional_changes": [
        "alter_local_cyclicity",
        "alter_rotatable_bond_count",
        "alter_conformational_ensemble",
        "alter_molecular_shape"
      ],
      "tradeoff_watchlist": [
        "ring strain",
        "conformational overconstraint",
        "loss of productive flexibility",
        "increased synthetic complexity"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "flexible three-carbon segment connecting two retained substituent vectors",
          "to": "cyclobutane-constrained analogue presenting the same two substituent vectors"
        }
      ],
      "enumeration_variants": [
        "five- to seven-membered local closure",
        "reverse opening of one nonessential ring bond"
      ]
    },
    {
      "strategy_id": "GMCT_003",
      "strategy_name": "Ring-junction topology editing",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "ring_junction_topology",
      "required_motif": [
        "A ring-containing core with a bounded region from which one additional or removable ring relationship can be defined while key target-facing groups remain mappable."
      ],
      "edit_instruction": "Reconfigure the ring-junction topology through one bounded annulation or deannulation that changes the organization among monocyclic, fused, bridged, and spiro arrangements while preserving the intended pharmacophore map.",
      "property_liability_or_mechanism": [
        "Useful when three-dimensional shape, rigidity, junction stereochemistry, or exit-vector organization requires exploration."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "The project can tolerate a topology change larger than ordinary local cyclization.",
        "Essential substituents can be mapped onto the new junction without redefining the whole pharmacophore."
      ],
      "preserve_constraints": [
        "essential target-interacting groups",
        "approximate pharmacophore-vector relationships",
        "unmodified stereochemical requirements"
      ],
      "expected_directional_changes": [
        "alter_ring_junction_topology",
        "alter_molecular_shape",
        "alter_rigidity",
        "alter_three_dimensionality",
        "alter_exit_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "large shape displacement",
        "new junction stereochemistry",
        "loss of conformational adaptability",
        "synthetic complexity"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "monocyclic cyclohexyl core bearing two adjacent outward vectors",
          "to": "fused bicyclic decalin-like core retaining analogous outward vectors"
        }
      ],
      "enumeration_variants": [
        "fused junction",
        "bridged junction",
        "spiro junction",
        "bounded deannulation"
      ]
    },
    {
      "strategy_id": "GMCT_004",
      "strategy_name": "Ring saturation and aromaticity editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "ring_saturation_state",
      "required_motif": [
        "An aromatic, partially saturated, or saturated ring whose member count and principal substitution pattern can be retained across a saturation-state change."
      ],
      "edit_instruction": "Change the ring saturation or aromaticity state while holding ring size, atom identities, and principal attachment positions as constant as chemically possible.",
      "property_liability_or_mechanism": [
        "Useful for testing requirements for aromatic electronics, planarity, Fsp3, and three-dimensional shape; heteroarene saturation can additionally change hydrogen bonding and ionization."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core",
        "side_chain"
      ],
      "applicable_when": [
        "The target interaction does not demonstrably require the original pi system or saturated-ring conformation.",
        "Comparable analogues can be prepared without additional major substitutions."
      ],
      "preserve_constraints": [
        "ring member count",
        "ring atom identities when chemically possible",
        "principal attachment positions",
        "essential substituent identities"
      ],
      "expected_directional_changes": [
        "alter_saturation_state",
        "alter_aromaticity",
        "alter_Fsp3",
        "alter_planarity",
        "alter_molecular_shape"
      ],
      "tradeoff_watchlist": [
        "loss of aromatic interactions",
        "new stereocenters",
        "changed pKa for aza rings",
        "changed conformational and metabolic behavior"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "1,4-disubstituted phenyl ring",
          "to": "corresponding 1,4-disubstituted cyclohexyl ring"
        }
      ],
      "enumeration_variants": [
        "partial saturation",
        "full saturation",
        "reverse aromatization"
      ]
    },
    {
      "strategy_id": "GMCT_005",
      "strategy_name": "Ring-atom identity editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "ring_atom_identity",
      "required_motif": [
        "A carbocycle or heterocycle containing at least one ring position whose atom identity can change without altering ring size, connectivity, or external substitution topology."
      ],
      "edit_instruction": "Exchange one ring carbon or heteroatom for another chemically valid ring atom while retaining ring size, connectivity, substitution positions, and principal exit vectors.",
      "property_liability_or_mechanism": [
        "Useful for probing local electronics, hydrogen-bond acceptance, dipole, polarity, basicity, tautomerism, and heteroatom-specific interactions."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "The alternative valence and aromaticity pattern is chemically viable.",
        "The external attachment topology and essential exocyclic pharmacophore can be preserved."
      ],
      "preserve_constraints": [
        "ring size",
        "ring connectivity",
        "external substituent map",
        "principal exit vectors",
        "essential exocyclic groups"
      ],
      "expected_directional_changes": [
        "alter_ring_atom_identity",
        "alter_hydrogen_bond_pattern",
        "alter_local_electronics",
        "alter_local_polarity",
        "alter_ionization_propensity"
      ],
      "tradeoff_watchlist": [
        "unexpected pKa or tautomer shifts",
        "loss or creation of target-facing hydrogen bonds",
        "changed metal coordination",
        "changed oxidative metabolism"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "phenyl ring",
          "to": "pyridyl ring by CH-to-N substitution at one nonattachment position"
        },
        {
          "from": "morpholine ring oxygen",
          "to": "corresponding ring nitrogen at the same position with matched substitution topology"
        }
      ],
      "enumeration_variants": [
        "single aza scan",
        "bounded multi-aza scan",
        "N/O/S exchange within a valence-compatible heterocycle family"
      ]
    },
    {
      "strategy_id": "GMCT_006",
      "strategy_name": "Linker-length editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "linker_length",
      "required_motif": [
        "Two retained molecular regions connected by a linker whose path length can change without redefining either endpoint region."
      ],
      "edit_instruction": "Lengthen or shorten the linker by a small number of atoms while preserving both endpoint identities, endpoint attachment atoms, and linker functional class as far as possible.",
      "property_liability_or_mechanism": [
        "Useful for scanning inter-pharmacophore distance, reach, and linker entropy; downstream activity and ADME effects are context-dependent."
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "Both endpoint fragments are worth retaining and their optimal separation remains uncertain.",
        "A homologous series can isolate path-length effects."
      ],
      "preserve_constraints": [
        "endpoint fragment identities",
        "endpoint attachment atoms",
        "essential terminal pharmacophores",
        "linker composition when length is the intended variable"
      ],
      "expected_directional_changes": [
        "modulate_linker_length",
        "alter_pharmacophore_spacing",
        "alter_rotatable_bond_count",
        "alter_conformational_reach"
      ],
      "tradeoff_watchlist": [
        "entropic cost from longer linkers",
        "steric compression from shorter linkers",
        "changed metabolic flexibility",
        "loss of binding geometry"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "pharmacophore-A-CH2-CH2-pharmacophore-B",
          "to": "pharmacophore-A-CH2-CH2-CH2-pharmacophore-B"
        }
      ],
      "enumeration_variants": [
        "one-atom homologation",
        "one-atom shortening",
        "bounded two-atom length scan"
      ]
    },
    {
      "strategy_id": "GMCT_007",
      "strategy_name": "Linker-composition editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "linker_composition",
      "required_motif": [
        "Two retained fragments joined by a linker whose internal atom or compact functional-unit identity can change without changing the intended endpoints."
      ],
      "edit_instruction": "Replace one or more atoms or compact functional units within the linker while maintaining endpoint identities and approximately retaining linker span.",
      "property_liability_or_mechanism": [
        "Useful for altering local polarity, hydrogen bonding, electronics, chemical stability, and metabolic susceptibility without primarily changing endpoint spacing."
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "Alternative linker compositions can preserve required endpoint connectivity and approximate span.",
        "The linker itself is not an indispensable recognition motif in its current chemical form."
      ],
      "preserve_constraints": [
        "endpoint identities",
        "endpoint attachment positions",
        "approximate linker length",
        "essential pharmacophores outside the linker"
      ],
      "expected_directional_changes": [
        "alter_linker_composition",
        "alter_local_polarity",
        "alter_hydrogen_bond_pattern",
        "alter_linker_electronics"
      ],
      "tradeoff_watchlist": [
        "new ionization or tautomerism",
        "hydrolysis or oxidation liabilities",
        "changed torsional preferences",
        "unexpected solvation changes"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A-CH2-CH2-B",
          "to": "A-CH2-O-B"
        }
      ],
      "enumeration_variants": [
        "carbon-to-oxygen replacement",
        "carbon-to-nitrogen replacement",
        "methylene/ether/thioether exchange at similar span"
      ]
    },
    {
      "strategy_id": "GMCT_008",
      "strategy_name": "Linker bond-geometry editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "linker_bond_geometry",
      "required_motif": [
        "A linker containing a bond or short atom sequence whose bond order, hybridization, or geometric configuration can change while the connected fragments remain fixed."
      ],
      "edit_instruction": "Change the defined linker bond geometry through bond-order or hybridization editing while retaining endpoint fragment identities, attachment atoms, and linker atom count where feasible.",
      "property_liability_or_mechanism": [
        "Useful when relative vector direction, endpoint separation, or a defined E/Z geometry is the primary design question."
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A chemically stable alternative geometry is accessible and can be compared without a separate linker-length or endpoint change."
      ],
      "preserve_constraints": [
        "endpoint identities",
        "endpoint attachment atoms",
        "linker atom count where feasible",
        "required alkene geometry when introduced"
      ],
      "expected_directional_changes": [
        "alter_linker_geometry",
        "alter_attachment_vectors",
        "alter_interfragment_distance",
        "alter_local_rotational_freedom"
      ],
      "tradeoff_watchlist": [
        "overconstraint",
        "E/Z or photoisomerization liabilities",
        "changed reactivity",
        "loss of adaptable binding"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A-CH2-CH2-B",
          "to": "A-CH=CH-B with defined alkene geometry"
        },
        {
          "from": "A-CH2-CH2-B",
          "to": "A-C≡C-B"
        }
      ],
      "enumeration_variants": [
        "alkane-to-alkene",
        "alkene E/Z enumeration",
        "alkane-to-alkyne at retained endpoints"
      ]
    },
    {
      "strategy_id": "GMCT_009",
      "strategy_name": "Fixed-site substituent steric-occupancy editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "substituent_steric_occupancy",
      "required_motif": [
        "A defined noncore attachment site at which substituent presence, size, shape, or branching can vary without moving the attachment point or changing the core."
      ],
      "edit_instruction": "Vary local substituent occupancy and steric envelope at one fixed attachment site through a bounded series spanning unsubstituted, homologated, and branched states while keeping the scaffold and site constant.",
      "property_liability_or_mechanism": [
        "Useful for probing local pocket volume, steric clashes, hydrophobic contact, conformational bias, and shielding of metabolic soft spots; outcomes are series-specific."
      ],
      "allowed_modification_scope": [
        "non_core_substituent",
        "side_chain"
      ],
      "applicable_when": [
        "The site is not an invariant pharmacophoric atom and a focused local series can isolate occupancy effects."
      ],
      "preserve_constraints": [
        "scaffold identity",
        "attachment position",
        "other substituent identities and positions",
        "unrelated pharmacophoric groups"
      ],
      "expected_directional_changes": [
        "alter_local_steric_occupancy",
        "alter_substituent_volume",
        "alter_substituent_shape",
        "alter_branching",
        "alter_heavy_atom_count"
      ],
      "tradeoff_watchlist": [
        "steric clash",
        "unproductive lipophilicity increase",
        "new metabolic pathways",
        "loss of ligand efficiency"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "aryl-H",
          "to": "aryl-CH3 at the same position"
        },
        {
          "from": "n-propyl substituent",
          "to": "isopropyl substituent at the same attachment atom"
        }
      ],
      "enumeration_variants": [
        "substituent addition or deletion",
        "short homologation series",
        "linear-to-branched scan",
        "small cycloalkyl steric probes"
      ]
    },
    {
      "strategy_id": "GMCT_010",
      "strategy_name": "Substituent-position and exit-vector editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "attachment_position",
      "required_motif": [
        "A retained core with at least two chemically valid attachment positions for the same substituent or atom-type edit."
      ],
      "edit_instruction": "Move the same substituent or atom-type edit among allowed positions on the retained core while keeping its identity, the core, and all unrelated groups fixed.",
      "property_liability_or_mechanism": [
        "Useful when exit-vector orientation, pocket trajectory, local steric relationship, or intramolecular distance is uncertain."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "non_core_substituent"
      ],
      "applicable_when": [
        "Positional isomers are chemically accessible and the retained substituent remains worth testing.",
        "The primary question is location rather than substituent identity or size."
      ],
      "preserve_constraints": [
        "substituent identity",
        "core identity",
        "other attachment positions",
        "formal charge",
        "stereochemistry unless directly coupled"
      ],
      "expected_directional_changes": [
        "alter_attachment_position",
        "alter_exit_vector_orientation",
        "alter_intramolecular_distance_relationships",
        "alter_local_electronic_environment"
      ],
      "tradeoff_watchlist": [
        "loss of an essential vector",
        "steric clash",
        "regioisomer-specific electronics",
        "route or regioselectivity burden"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "2-fluorophenyl analogue",
          "to": "3-fluorophenyl analogue with all other groups unchanged"
        }
      ],
      "enumeration_variants": [
        "ortho/meta/para substituent walk",
        "heteroaryl positional scan",
        "halogen walk",
        "ring-nitrogen positional scan"
      ]
    },
    {
      "strategy_id": "GMCT_011",
      "strategy_name": "Functional-group interconversion",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "functional_group_identity",
      "required_motif": [
        "A localized functional group whose chemical class or oxidation state can change while the surrounding skeletal connectivity remains substantially intact."
      ],
      "edit_instruction": "Interconvert the local functional group at the same structural position while preserving the surrounding skeleton and unrelated pharmacophoric elements, without presuming functional equivalence.",
      "property_liability_or_mechanism": [
        "Useful for probing reactivity, oxidation state, hydrogen bonding, polarity, ionization, chemical stability, and metabolic handling."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "linker",
        "non_core_substituent",
        "scaffold_core"
      ],
      "applicable_when": [
        "The local group is editable without requiring a scaffold redesign.",
        "Changing chemical function is the intended experiment rather than preservation of the original role."
      ],
      "preserve_constraints": [
        "attachment position",
        "surrounding skeletal connectivity",
        "unrelated pharmacophoric groups"
      ],
      "expected_directional_changes": [
        "alter_functional_group_identity",
        "alter_oxidation_state",
        "alter_hydrogen_bond_pattern",
        "alter_local_polarity",
        "alter_local_electronics"
      ],
      "tradeoff_watchlist": [
        "loss of a required interaction",
        "new chemical reactivity",
        "changed pKa",
        "hydrolytic or oxidative instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "secondary alcohol on a retained carbon skeleton",
          "to": "ketone at the same carbon skeleton"
        },
        {
          "from": "methyl ester",
          "to": "N-methyl amide at the same acyl attachment"
        }
      ],
      "enumeration_variants": [
        "alcohol/carbonyl oxidation-state series",
        "ester/amide local series",
        "nitrile/amide interconversion where connectivity is retained"
      ]
    },
    {
      "strategy_id": "GMCT_012",
      "strategy_name": "Local bioisosteric replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "bioisosteric_motif_identity",
      "required_motif": [
        "A bounded atom, functional group, linker, heterocycle, or compact ring motif with an identifiable interaction, spacing, electronic, or shape role that can be approximated by a nonidentical surrogate."
      ],
      "edit_instruction": "Replace the bounded motif with a chemically distinct surrogate selected to preserve its essential functional role and attachment geometry while deliberately allowing secondary physicochemical features to change.",
      "property_liability_or_mechanism": [
        "Useful for seeking retained recognition while changing local electronics, polarity, ionization, shape, stability, metabolism, or intellectual-property space; success is context-dependent."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "linker",
        "side_chain",
        "non_core_substituent"
      ],
      "applicable_when": [
        "The role of the source motif is understood well enough to state what must be preserved.",
        "A credible surrogate can reproduce the required interaction or vector relationship."
      ],
      "preserve_constraints": [
        "essential pharmacophoric role",
        "required attachment count",
        "principal attachment vectors",
        "critical charge state when indispensable"
      ],
      "expected_directional_changes": [
        "alter_bioisosteric_motif_identity",
        "preserve_approximate_functional_role",
        "alter_local_electronics",
        "alter_local_polarity",
        "alter_molecular_shape"
      ],
      "tradeoff_watchlist": [
        "false bioisosterism",
        "changed tautomerism or pKa",
        "geometric mismatch",
        "unexpected solvation or lipophilicity change",
        "synthetic complexity"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "carboxylic acid",
          "to": "tetrazole at the corresponding attachment vector"
        },
        {
          "from": "amide linkage",
          "to": "appropriately substituted triazole surrogate preserving the two vectors"
        },
        {
          "from": "para-disubstituted phenyl spacer",
          "to": "vector-matched saturated bicyclic arene surrogate"
        },
        {
          "from": "selected C-H site",
          "to": "C-F at the same site"
        }
      ],
      "enumeration_variants": [
        "acid bioisostere series",
        "amide bioisostere series",
        "aromatic-ring surrogate series",
        "heterocycle or functional-group isosteres",
        "hydrogen-to-fluorine micro-bioisostere"
      ]
    },
    {
      "strategy_id": "GMCT_013",
      "strategy_name": "Hydrogen-bond donor/acceptor pattern editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "accessible_hydrogen_bond_pattern",
      "required_motif": [
        "A localized donor or acceptor whose accessible intermolecular hydrogen-bond behavior can change without making pKa tuning or intramolecular hydrogen bonding the primary design question."
      ],
      "edit_instruction": "Add, remove, mask, or attenuate a defined exposed hydrogen-bond donor or acceptor while retaining the surrounding scaffold and intended ionization class as far as practical.",
      "property_liability_or_mechanism": [
        "Useful for testing target hydrogen bonds, water networks, desolvation cost, exposed polarity, and permeability-sensitive polar contacts; downstream effects are not intrinsically directional."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "linker",
        "ring_system",
        "non_core_substituent"
      ],
      "applicable_when": [
        "A specific donor or acceptor is uncertain, nonproductive, or missing.",
        "The edit can isolate accessible hydrogen bonding with tolerable collateral changes."
      ],
      "preserve_constraints": [
        "scaffold connectivity",
        "attachment position",
        "formal ionization class where feasible",
        "unrelated pharmacophoric interactions"
      ],
      "expected_directional_changes": [
        "alter_hydrogen_bond_pattern",
        "alter_HBD_count_or_strength",
        "alter_HBA_count_or_strength",
        "alter_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "loss of target or water-network interaction",
        "unintended pKa shift",
        "changed tautomerism",
        "coupled steric change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "secondary amide -CONH-",
          "to": "N-methyl amide -CON(CH3)- removing the amide donor while retaining the carbonyl acceptor"
        }
      ],
      "enumeration_variants": [
        "donor deletion or masking",
        "acceptor deletion",
        "donor or acceptor attenuation",
        "bounded donor or acceptor introduction"
      ]
    },
    {
      "strategy_id": "GMCT_014",
      "strategy_name": "Ionization and pKa editing",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_rationale",
      "primary_edit_type": "ionization_propensity",
      "required_motif": [
        "An ionizable center, latent ionizable center, or electronically coupled neighborhood whose acid/base equilibrium can be shifted by a bounded structural edit."
      ],
      "edit_instruction": "Modify the ionizable center or its local electronic environment to shift pKa or practical ionization while preserving the intended pharmacophore geometry and tracking microspecies explicitly.",
      "property_liability_or_mechanism": [
        "Useful when charge-state distribution is implicated in solubility, permeability, binding, distribution, clearance, hERG, or related liabilities; responses can oppose one another."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "ring_system",
        "linker",
        "non_core_substituent"
      ],
      "applicable_when": [
        "The relevant ionizable center and desired direction of pKa change are chemically interpretable.",
        "The edit can remain local without destroying an indispensable ionic interaction."
      ],
      "preserve_constraints": [
        "essential binding geometry",
        "required formal charge when indispensable",
        "unrelated pharmacophoric groups"
      ],
      "expected_directional_changes": [
        "shift_pKa",
        "alter_ionization_state_distribution",
        "alter_charge_fraction_at_fixed_pH",
        "alter_local_electronics"
      ],
      "tradeoff_watchlist": [
        "solubility-permeability tradeoff",
        "loss of ionic target interaction",
        "changed off-target ion-channel binding",
        "changed clearance"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperidine basic center",
          "to": "morpholine analogue retaining the same two principal carbon attachment vectors"
        }
      ],
      "enumeration_variants": [
        "basicity increase or decrease",
        "acidity shift",
        "heteroatom substitution near an ionizable center",
        "localized electronic substituent scan"
      ]
    },
    {
      "strategy_id": "GMCT_015",
      "strategy_name": "Intramolecular hydrogen-bond engineering",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "intramolecular_hydrogen_bond_propensity",
      "required_motif": [
        "A donor-acceptor pair whose relative geometry and local chemistry can be tuned to form, strengthen, weaken, or disrupt an intramolecular hydrogen bond."
      ],
      "edit_instruction": "Change the relative placement or donor/acceptor strength of one internal pair to modulate a defined intramolecular hydrogen bond while preserving the external target-facing pharmacophore.",
      "property_liability_or_mechanism": [
        "Useful for testing conformational preorganization and dynamic masking of exposed polarity; effects on pKa, solubility, permeability, and potency are strongly context-dependent."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "linker",
        "side_chain"
      ],
      "applicable_when": [
        "A low-strain internal donor-acceptor geometry is plausible in a relevant environment.",
        "The internally paired groups are not both required to remain externally available for target binding."
      ],
      "preserve_constraints": [
        "external target-facing pharmacophore",
        "essential formal charge",
        "required intermolecular hydrogen bonds",
        "connectivity outside the IMHB-forming region"
      ],
      "expected_directional_changes": [
        "alter_intramolecular_hydrogen_bond_propensity",
        "alter_exposed_polarity",
        "alter_conformer_population",
        "alter_effective_solvent_hydrogen_bonding"
      ],
      "tradeoff_watchlist": [
        "IMHB absent in the relevant solvent or protonation state",
        "masking a required target interaction",
        "reduced aqueous solvation",
        "alternative conformers"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "para-hydroxybenzamide arrangement lacking a local OH...O=C closure",
          "to": "ortho-hydroxybenzamide arrangement capable of an intramolecular OH...O=C hydrogen bond"
        }
      ],
      "enumeration_variants": [
        "create IMHB",
        "disrupt IMHB",
        "donor or acceptor strength tuning at fixed geometry",
        "positional control analogue"
      ]
    },
    {
      "strategy_id": "GMCT_016",
      "strategy_name": "Configurational stereochemistry editing",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "stereochemical_configuration",
      "required_motif": [
        "One or more configurationally stable stereogenic elements whose molecular constitution can be held fixed or nearly fixed."
      ],
      "edit_instruction": "Invert or enumerate the configuration of the defined stereogenic element while retaining atom connectivity, attached-group identities, and all unrelated stereochemical states.",
      "property_liability_or_mechanism": [
        "Useful for testing three-dimensional target complementarity, selectivity, conformer populations, and stereochemistry-dependent physicochemical behavior."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "side_chain"
      ],
      "applicable_when": [
        "Alternative stereochemical states are isolable or configurationally stable on the relevant timescale.",
        "A controlled stereoisomer comparison can isolate configuration as the principal variable."
      ],
      "preserve_constraints": [
        "constitutional connectivity",
        "substituent identities",
        "formal charge",
        "unrelated stereogenic elements"
      ],
      "expected_directional_changes": [
        "alter_stereochemical_configuration",
        "alter_three_dimensional_presentation",
        "alter_relative_substituent_orientation",
        "alter_conformer_population"
      ],
      "tradeoff_watchlist": [
        "stereochemical instability",
        "synthetic or separation burden",
        "different metabolism or off-target profiles",
        "large activity cliffs"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "(R)-configured analogue at one tetrahedral stereocenter",
          "to": "corresponding (S)-configured analogue with identical constitution"
        },
        {
          "from": "cis-1,3-disubstituted ring",
          "to": "trans-1,3-disubstituted ring with the same substituents"
        }
      ],
      "enumeration_variants": [
        "R/S inversion",
        "cis/trans ring stereochemistry",
        "stable axial or atropisomeric inversion",
        "bounded multi-stereocenter enumeration"
      ]
    },
    {
      "strategy_id": "GMCT_017",
      "strategy_name": "Conformational-ensemble editing",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "conformational_ensemble",
      "required_motif": [
        "A molecule containing one identifiable flexible torsion, linker segment, or ring-conformational degree of freedom whose population can be deliberately narrowed, biased, or relaxed."
      ],
      "edit_instruction": "Introduce, remove, or reposition one local conformational constraint to shift the population of a defined degree of freedom while preserving pharmacophoric atoms and avoiding a simultaneous scaffold-topology or configurational-stereochemistry change.",
      "property_liability_or_mechanism": [
        "Useful when binding requires a selected geometry, unproductive flexibility is large, or conformation controls exposed polarity; greater rigidity is not intrinsically favorable."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "linker",
        "side_chain"
      ],
      "applicable_when": [
        "A meaningful flexible degree of freedom and a plausible preferred or disfavored geometry have been identified.",
        "A bounded edit can shift that ensemble without redefining the pharmacophore."
      ],
      "preserve_constraints": [
        "essential pharmacophore identities",
        "key attachment relationships",
        "stereochemistry outside the edited region",
        "scaffold topology unless it is only a local constraint implementation"
      ],
      "expected_directional_changes": [
        "alter_conformational_ensemble",
        "alter_effective_rotational_freedom",
        "alter_rigidity",
        "alter_molecular_shape"
      ],
      "tradeoff_watchlist": [
        "preorganization into the wrong geometry",
        "loss of adaptive binding",
        "new stereochemical or synthetic complexity",
        "changed crystal packing or solubility"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "flexible A-CH2-CH2-CH2-B linker",
          "to": "small-ring-constrained analogue preserving A and B endpoints"
        },
        {
          "from": "freely rotating biaryl system",
          "to": "ortho-substituted biaryl analogue with a deliberately biased torsional ensemble"
        }
      ],
      "enumeration_variants": [
        "local ring constraint",
        "linker rigidification or reverse flexibilization",
        "torsional biasing",
        "controlled conformational relaxation"
      ]
    },
    {
      "strategy_id": "GMCT_018",
      "strategy_name": "Scaffold hopping and core-topology replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "scaffold_core_topology",
      "required_motif": [
        "A defined central scaffold carrying a pharmacophore whose essential interaction features and principal vectors can be abstracted independently of the original core."
      ],
      "edit_instruction": "Replace the central scaffold with a chemically or topologically distinct framework that approximately reproduces the essential pharmacophore geometry and principal attachment vectors.",
      "property_liability_or_mechanism": [
        "Useful when local edits cannot remove core-specific liabilities, or when new chemotypes, shapes, or intellectual-property space are required while attempting to retain recognition."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "Essential interaction features are known well enough to remap onto another core.",
        "A large edit is justified by limitations of the incumbent scaffold or the need for chemotype diversity."
      ],
      "preserve_constraints": [
        "essential pharmacophoric features",
        "approximate three-dimensional feature geometry",
        "required substituent vectors",
        "indispensable charge or metal-binding motif"
      ],
      "expected_directional_changes": [
        "alter_scaffold_identity",
        "alter_core_topology",
        "alter_molecular_shape",
        "alter_exit_vector_geometry",
        "preserve_pharmacophore_geometry_approximately"
      ],
      "tradeoff_watchlist": [
        "loss of binding mode",
        "new selectivity profile",
        "large ADME shift",
        "substantial synthetic redevelopment"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "flat bicyclic core presenting three defined pharmacophore vectors",
          "to": "topologically distinct heterobicyclic core chosen to reproduce those three vectors"
        }
      ],
      "enumeration_variants": [
        "topology-based core hop",
        "shape/pharmacophore-matched core hop",
        "heterocycle scaffold hop"
      ]
    },
    {
      "strategy_id": "GMCT_019",
      "strategy_name": "Molecular simplification",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "structural_simplification",
      "required_motif": [
        "A lead containing atoms, rings, substituents, or stereochemical complexity that may not be required for the minimum functional pharmacophore."
      ],
      "edit_instruction": "Remove or collapse one nonessential structural element at a time to reduce molecular complexity while retaining the smallest experimentally defensible pharmacophore and its key spatial relationships.",
      "property_liability_or_mechanism": [
        "Useful when molecular size, lipophilic burden, synthetic complexity, or poorly justified structural features have accumulated; biological and ADME consequences remain case-specific."
      ],
      "allowed_modification_scope": [
        "whole_molecule_when_pharmacophore_allows",
        "scaffold_core",
        "ring_system",
        "side_chain",
        "non_core_substituent"
      ],
      "applicable_when": [
        "SAR, structural evidence, or explicit uncertainty suggests that a defined element may be nonessential.",
        "A simpler analogue can retain validated interaction features."
      ],
      "preserve_constraints": [
        "validated pharmacophoric groups",
        "essential attachment vectors",
        "required stereochemistry",
        "known target-binding interactions"
      ],
      "expected_directional_changes": [
        "reduce_molecular_complexity",
        "reduce_heavy_atom_or_ring_count",
        "reduce_stereochemical_or_substituent_complexity",
        "reduce_synthetic_complexity"
      ],
      "tradeoff_watchlist": [
        "loss of potency or selectivity",
        "loss of conformational organization",
        "exposure of metabolic sites",
        "removal of a silent but important interaction"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "fused bicyclic appendage bearing one validated target-facing substituent",
          "to": "single monocyclic ring retaining that substituent and its approximate vector"
        }
      ],
      "enumeration_variants": [
        "substituent pruning",
        "ring deletion or opening",
        "core truncation",
        "removal of redundant stereochemical complexity"
      ]
    },
    {
      "strategy_id": "GMCT_020",
      "strategy_name": "Site-selective hydrogen-to-deuterium substitution",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "isotopic_substitution",
      "required_motif": [
        "A nonexchangeable C-H bond at a site where bond cleavage plausibly contributes to a kinetically important metabolic or chemical step."
      ],
      "edit_instruction": "Replace selected hydrogen atoms with deuterium at a mechanistically justified site while preserving molecular constitution, stereochemistry, and pharmacophore.",
      "property_liability_or_mechanism": [
        "Useful when a primary kinetic isotope effect could slow a relevant C-H cleavage step that contributes materially to clearance or formation of an undesired product."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "non_core_substituent",
        "scaffold_core"
      ],
      "applicable_when": [
        "The pathway and likely bond-cleavage step are sufficiently characterized.",
        "The selected site is nonexchangeable and labeling does not alter an essential proton-transfer role."
      ],
      "preserve_constraints": [
        "constitutional structure",
        "stereochemistry",
        "pharmacophoric atom identities",
        "label placement at the intended site"
      ],
      "expected_directional_changes": [
        "increase_deuterium_content_at_selected_C_H_sites",
        "alter_C_H_bond_cleavage_kinetics"
      ],
      "tradeoff_watchlist": [
        "metabolic switching",
        "no effect when C-H cleavage is not rate-limiting",
        "isotopic exchange",
        "manufacturing and analytical complexity"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "metabolically oxidized -CH3 group",
          "to": "corresponding -CD3 group"
        }
      ],
      "enumeration_variants": [
        "methyl-to-trideuteriomethyl substitution",
        "site-selective methylene deuteration"
      ]
    },
    {
      "strategy_id": "GMCT_021",
      "strategy_name": "Macrocyclization",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "macrocycle_formation",
      "required_motif": [
        "A molecule containing two tetherable sites separated by a path long enough to form a medicinally relevant macrocycle without deleting indispensable pharmacophoric elements."
      ],
      "edit_instruction": "Connect the predefined sites to form a macrocycle while preserving pharmacophore ordering and treating closure position, ring size, and tether composition as coupled conformational variables.",
      "property_liability_or_mechanism": [
        "Useful when extended binding surfaces or multiple features require preorganized presentation; macrocyclization can reorganize conformational populations and exposed polarity in ways not captured by ordinary local closure."
      ],
      "allowed_modification_scope": [
        "whole_molecule_when_pharmacophore_allows",
        "linker",
        "scaffold_core"
      ],
      "applicable_when": [
        "Two synthetically and geometrically plausible closure sites exist.",
        "The expected bound geometry is compatible with a macrocyclic path and the project can tolerate substantial conformational and permeability uncertainty."
      ],
      "preserve_constraints": [
        "essential target-facing groups",
        "required stereochemistry",
        "pharmacophore ordering along the molecular framework"
      ],
      "expected_directional_changes": [
        "increase_cyclicity",
        "reduce_terminal_freedom",
        "alter_conformational_ensemble",
        "alter_molecular_shape",
        "alter_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "difficult conformational sampling",
        "poor permeability or solubility",
        "macrocyclization difficulty",
        "incorrect preorganization",
        "molecular-weight and complexity burden"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "linear bifunctional molecule with two tetherable termini",
          "to": "12- to 16-membered macrocyclic analogue formed by connecting those termini"
        }
      ],
      "enumeration_variants": [
        "closure-site scan",
        "neighboring macrocycle-size scan",
        "tether-composition scan within the same topology"
      ]
    }
  ]
}
```
