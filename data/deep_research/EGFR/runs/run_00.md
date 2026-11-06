## 1. Compact research and operation audit

search_scope: three-pass English-language search covering WT EGFR ATP-site structures/SAR, Met793 hinge recognition, Thr790-adjacent hydrophobes, 6/7 peripheral editing, Cys797 covalency, water networks, conformation/preorganization, scaffold/ring/linker/stereochemical edits, allosteric gap audit, and primary/review structural medicinal-chemistry sources.  
sources: sources_included=10; sources_used_directly=10; full_primary_results_examined=4.  
operations: seed_parents_accounted=21/21; regression_anchors_accounted=0/0; prompt_seed_children_audited=96; discovered_operations_audited=14; explicit_seed_alternatives_registered=yes; resolved_no_atomic_child_directives=[none]; all_prompt_seed_targeted_searches_completed=yes.  
retained: higher_level_ids=[EGFR_WT_INHIB_001,EGFR_WT_INHIB_002,EGFR_WT_INHIB_003,EGFR_WT_INHIB_004,EGFR_WT_INHIB_005,EGFR_WT_INHIB_006]; retained_higher_level=6; concrete_retained=18; concrete_retained_by_evidence_basis={direct_wild_type_EGFR_inhibition:0,binding_proxy:4,covalent_engagement_proxy:2,structural_rationale:3,medicinal_chemistry_heuristic:5,mechanistic_hypothesis:4}.  
disposition: concrete_candidates_examined=110; exact_operational_duplicates_merged=10; excluded_chemically_invalid=0; excluded_mechanistically_indefensible=13; excluded_evidence_unverified=62; excluded_out_of_scope=7.  
higher_level_without_concrete: 0.  
final_expansion_new_operations: 0.  
candidate_equation: 110 = 18 + 10 + 0 + 13 + 62 + 7.  
source_reconciliation: sources_included=10; sources_used_directly=10; evidence-table row count=10; supported_strategy_id union count=24; frozen_strategy_id count=24; unsupported_frozen_strategy_ids=[]; unknown_supported_strategy_ids=[].  
source_exclusion_audit: blocked_sources=7; overlaps_detected=0; blocked_sources_used=0.  
untracked_screening: discovery/search-result identification and early exclusion counts were not prospectively tracked; search_limitations: many seed edits lack an accessible exact WT catalytic matched pair, several retained exploratory cards rely on WT structure/binding proxies or bounded-family evidence, mutant-derived geometry is explicitly downgraded, and no standalone WT-compatible allosteric or reversible-covalent operation met retention requirements.

| operation_id | atomic_operation | disposition | final_ref |
| ------------ | ---------------- | ----------- | --------- |
| EGFR-SEED-01.01 | 4-anilinoquinazoline hinge core -> pyrrolo[3,2-d]pyrimidine hinge core preserving a Met793-directed ring-N acceptor and matched exit vectors; whole-core replacement | retained_strategy_id | EGFR_WT_INHIB_007 |
| EGFR-SEED-01.02 | quinazoline-like one-contact hinge core -> 2-aminopyrimidine-like two-contact hinge motif; add an exocyclic Met793-directed donor | retained_strategy_id | EGFR_WT_INHIB_008 |
| EGFR-SEED-01.03 | 2-aminopyrimidine Met793 donor/acceptor hinge motif -> donor-deleted pyrimidine hinge motif; remove a Met793-directed donor | excluded_mechanistically_indefensible | removes a supported hinge contact without compensating interaction |
| EGFR-SEED-01.04 | quinazoline N1 hinge acceptor geometry -> ring-N-relocated aza-heteroaryl hinge geometry; reposition the Met793-directed acceptor | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.01 | 4-anilinoquinazoline hinge-ring CH -> aza-4-anilinoquinazoline ring N at the analogous site; CH-to-N insertion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.02 | aza-4-anilinoquinazoline hinge-ring N -> 4-anilinoquinazoline CH at the analogous site; N-to-CH deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.03 | quinazoline ring N at one hinge-facing position -> regioisomeric aza-ring N at a nonequivalent hinge-facing position; ring-N relocation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-02.04 | pyrimidine hinge core lacking C2 amino -> 2-aminopyrimidine hinge core; exocyclic donor installation | exact_duplicate_of | EGFR_WT_INHIB_008 |
| EGFR-SEED-02.05 | 2-aminopyrimidine hinge core -> 2-unsubstituted pyrimidine hinge core; exocyclic donor deletion | excluded_mechanistically_indefensible | removes a supported Met793-directed donor |
| EGFR-SEED-02.06 | 2-aminopyrimidine exocyclic NH2 -> N-acetylamino pyrimidine; donor masking | excluded_mechanistically_indefensible | masks a supported hinge donor and changes hinge electronics |
| EGFR-SEED-03.01 | quinazoline hinge core -> aza-quinazoline core with one additional ring N near the hinge vector; ring-heteroatom edit to alter protonation/tautomerism | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-03.02 | 2-aminopyrimidine exocyclic NH2 -> N-methylamino pyrimidine; exocyclic-donor electronic edit to alter tautomer/protonation balance | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-03.03 | pyrimidinone exocyclic C=O acceptor -> thiopyrimidinone C=S analogue; exocyclic-acceptor electronic edit to alter tautomer/protonation balance | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-03.04 | hinge-binding aza-heteroaryl H -> fluoro-substituted aza-heteroaryl at a noncontacting adjacent carbon; local electronic substitution to shift hinge basicity | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.01 | unsubstituted aniline pocket face -> 3-chloroaniline pocket face; hydrophobic substituent installation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying exact or bounded WT-improvement support |
| EGFR-SEED-04.02 | 3-chloro-4-fluoroaniline pocket face -> 4-fluoroaniline pocket face; hydrophobic substituent deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.03 | 2-fluoro-5-chloroaniline -> 2-fluoro-3-chloroaniline at the same 4-anilinoquinazoline attachment; chlorine positional relocation | retained_strategy_id | EGFR_WT_INHIB_009 |
| EGFR-SEED-04.04 | 3-ethyl aniline pocket substituent -> 3-isopropyl aniline pocket substituent; hydrophobic growth | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.05 | 3-isopropyl aniline pocket substituent -> 3-ethyl aniline pocket substituent; hydrophobic contraction | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.06 | 3-ethyl aniline pocket substituent -> 3-isopropyl aniline pocket substituent; branching | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-04.07 | 2-fluoro-3-chloroaniline -> 2-fluoro-3,4-dichloroaniline at the same 4-anilinoquinazoline attachment; H-to-Cl halogenation | retained_strategy_id | EGFR_WT_INHIB_010 |
| EGFR-SEED-04.08 | 2-fluoro-3,4-dichloroaniline -> 2-fluoro-3-chloroaniline at the same attachment; dehalogenation | excluded_mechanistically_indefensible | reverse of the supported WT-binding potency-favoring chlorination in the examined series |
| EGFR-SEED-04.09 | 3-chloro-4-fluorophenyl aniline ring -> 3-chloropyridin-4-yl amino ring with the same attachment atom; phenyl-to-pyridyl replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-05.01 | 7-H 4-anilinoquinazoline -> 7-methoxy 4-anilinoquinazoline; H-to-alkoxy installation | retained_strategy_id | EGFR_WT_INHIB_011 |
| EGFR-SEED-05.02 | 7-H 4-anilinoquinazoline -> 7-amino 4-anilinoquinazoline; H-to-amino installation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-05.03 | 7-methoxy 4-anilinoquinazoline -> 7-amino 4-anilinoquinazoline; alkoxy-to-amino replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-05.04 | 7-methoxy-4-anilinoquinazoline -> 6-alkoxy-side-chain-7-methoxy-4-anilinoquinazoline; mono-to-matched 6,7-disubstitution | retained_strategy_id | EGFR_WT_INHIB_012 |
| EGFR-SEED-05.05 | 7-methoxy 4-anilinoquinazoline -> 7-H 4-anilinoquinazoline; peripheral substituent deletion | excluded_mechanistically_indefensible | examined WT binding series reported potency loss after 7-methoxy removal |
| EGFR-SEED-05.06 | 6-(2-hydroxyethoxy)-7-methoxy-4-anilinoquinazoline -> 6-(3-hydroxypropoxy)-7-methoxy analogue; solvent-vector side-chain extension | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying direct-binding rationale for WT inhibition gain |
| EGFR-SEED-05.07 | 6-(3-hydroxypropoxy)-7-methoxy-4-anilinoquinazoline -> 6-(2-hydroxyethoxy)-7-methoxy analogue; solvent-vector side-chain contraction | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying direct-binding rationale for WT inhibition gain |
| EGFR-SEED-06.01 | phenyl pocket ring -> pyridyl pocket ring preserving both attachment vectors; phenyl-to-heteroaryl replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.02 | phenyl pocket ring -> cyclohexenyl ring preserving both attachment vectors; phenyl-to-partially-saturated-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.03 | phenyl pocket ring -> naphthyl fused-ring system preserving the attachment vector; phenyl-to-fused-ring replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-06.04 | phenyl pocket ring -> bicyclo[1.1.1]pentyl phenyl-bioisostere preserving two vectors; phenyl-to-bicyclic replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying EGFR WT support |
| EGFR-SEED-06.05 | phenyl pocket ring -> spiro[3.3]heptyl ring system preserving the attachment vector; phenyl-to-spiro replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying EGFR WT support |
| EGFR-SEED-07.01 | Thr790-adjacent methyl substituent -> ethyl substituent at the same aryl carbon; gatekeeper-pocket growth | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-07.02 | Thr790-adjacent ethyl substituent -> methyl substituent at the same aryl carbon; gatekeeper-pocket contraction | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-07.03 | Thr790-adjacent ethyl substituent -> isopropyl substituent at the same aryl carbon; gatekeeper-pocket branching | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying support |
| EGFR-SEED-07.04 | 2-fluoro-3-chloroaniline -> 2-fluoro-3,4-dichloroaniline at the same 4-anilinoquinazoline attachment; Thr790-pocket H-to-Cl halogenation | exact_duplicate_of | EGFR_WT_INHIB_010 |
| EGFR-SEED-07.05 | 2-fluoro-3,4-dichloroaniline -> 2-fluoro-3-chloroaniline at the same attachment; Thr790-pocket dehalogenation | excluded_mechanistically_indefensible | reverse of supported WT-binding potency-favoring chlorination |
| EGFR-SEED-07.06 | 2-fluoro-5-chloroaniline -> 2-fluoro-3-chloroaniline at the same attachment; gatekeeper-facing chlorine vector repositioning | exact_duplicate_of | EGFR_WT_INHIB_009 |
| EGFR-SEED-08.01 | matched nonreactive acetamide on a WT-compatible Cys797-facing spacer -> acrylamide at the same attachment; Cys797-directed electrophile installation | retained_strategy_id | EGFR_WT_INHIB_014 |
| EGFR-SEED-08.02 | Cys797-directed acrylamide -> hydrogen/non-electrophilic terminus on the same spacer; electrophile deletion | excluded_mechanistically_indefensible | removes experimentally supported WT Cys797 covalent engagement and is not a WT-potency-improvement edit |
| EGFR-SEED-08.03 | Cys797-directed acrylamide -> Cys797-directed vinylpyridine at a geometry-compatible attachment; electrophile-class replacement | retained_strategy_id | EGFR_WT_INHIB_016 |
| EGFR-SEED-08.04 | matched nonreactive acetamide -> acrylamide on the same WT-compatible spacer; reversible-to-irreversible conversion | exact_duplicate_of | EGFR_WT_INHIB_014 |
| EGFR-SEED-08.05 | Cys797-directed acrylamide -> cyanoacrylamide reversible-covalent warhead at the same attachment; irreversible-to-reversible covalent conversion | excluded_out_of_scope | searched support was mutant-selective; no independently supported WT-compatible reversible-covalent improvement |
| EGFR-SEED-09.01 | acrylamide -> alpha-methylacrylamide at the same Cys797-facing attachment; alpha-substitution reactivity tuning | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-09.02 | acrylamide -> beta-methylacrylamide at the same Cys797-facing attachment; beta-substitution reactivity tuning | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-09.03 | acrylamide -> vinyl sulfonamide at the same Cys797-facing attachment; electron-withdrawing-group editing | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-09.04 | acrylamide carbonyl -> thioacrylamide thiocarbonyl at the same attachment; O-to-S warhead heteroatom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-09.05 | Cys797-directed acrylamide -> propiolamide at the same cyclic-spacer attachment; warhead-class replacement to a more intrinsically reactive electrophile | retained_strategy_id | EGFR_WT_INHIB_015 |
| EGFR-SEED-10.01 | two-carbon Cys797-warhead linker -> one-carbon linker preserving both attachment atoms; linker shortening | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-10.02 | two-carbon Cys797-warhead linker -> three-carbon linker preserving both attachment atoms; linker lengthening | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-10.03 | Cys797-warhead -CH2- linker atom -> -O- at the corresponding linker position; linker atom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-10.04 | Cys797-warhead -CH2-CH2- linker -> -CH2-CH(CH3)- linker preserving endpoints; linker branching | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-10.05 | acyclic Cys797-warhead aminoalkyl spacer -> conformationally restricted pyrrolidine spacer with corresponding endpoints; linker rigidification | excluded_evidence_unverified | exact+family+mechanism searched; available WT evidence confounds ring topology with stereochemistry |
| EGFR-SEED-10.06 | warhead attached at one spacer nitrogen vector -> warhead attached at the alternative ring-carbon vector on the same cyclic spacer; attachment-vector relocation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-11.01 | Cys797-directed acrylamide -> matched acetamide while preserving the noncovalent ATP-site scaffold and spacer; remove warhead to recover reversible binding | excluded_mechanistically_indefensible | useful mechanistic control but experimentally sacrifices the covalent WT-potency contribution |
| EGFR-SEED-12.01 | EAI045-like quinazolinone allosteric core -> fused quinazolinone allosteric core preserving allosteric vectors; scaffold replacement | excluded_out_of_scope | available allosteric evidence is mutant-selective and lacks supported standalone WT allosteric recognition |
| EGFR-SEED-12.02 | EAI045-like allosteric aryl methyl -> ethyl at the same pocket vector; allosteric substituent growth | excluded_out_of_scope | available allosteric evidence is mutant-selective and lacks supported WT allosteric pose |
| EGFR-SEED-12.03 | EAI045-like allosteric aryl ethyl -> methyl at the same pocket vector; allosteric substituent contraction | excluded_out_of_scope | available allosteric evidence is mutant-selective and lacks supported WT allosteric pose |
| EGFR-SEED-12.04 | EAI045-like allosteric phenyl H -> hydroxyl at a modeled polar vector; allosteric polar-interaction edit | excluded_out_of_scope | available allosteric evidence is mutant-selective and lacks supported WT allosteric pose |
| EGFR-SEED-12.05 | flexible EAI045-like allosteric biaryl linkage -> conformationally restricted fused biaryl analogue; allosteric conformational restriction | excluded_out_of_scope | available allosteric evidence is mutant-selective and lacks supported WT allosteric pose |
| EGFR-SEED-13.01 | solvent-front 2-hydroxyethoxy tail -> 3-hydroxypropoxy tail at the same core oxygen; extension | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying direct WT-inhibition mechanism |
| EGFR-SEED-13.02 | solvent-front 3-hydroxypropoxy tail -> 2-hydroxyethoxy tail at the same core oxygen; shortening | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying direct WT-inhibition mechanism |
| EGFR-SEED-13.03 | solvent-front n-propoxy tail -> isopropoxy tail at the same core oxygen; branching | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying direct WT-inhibition mechanism |
| EGFR-SEED-13.04 | solvent-front propoxy tail -> 2-hydroxyethoxy tail at the same core oxygen; polarity editing | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying direct WT-inhibition mechanism |
| EGFR-SEED-13.05 | solvent-front hydroxyethyl ether -> 2-(dimethylamino)ethyl ether at the same core oxygen; basic-amine installation | excluded_evidence_unverified | exact+family+mechanism searched; support was tolerance/property tuning rather than WT biochemical-inhibition gain |
| EGFR-SEED-13.06 | solvent-front 2-(dimethylamino)ethyl ether -> ethoxy ether at the same core oxygen; basic-amine removal | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying direct WT-inhibition mechanism |
| EGFR-SEED-13.07 | solvent-front morpholine tail -> piperazine tail at the same attachment atom; basic-amine replacement | excluded_evidence_unverified | exact+family+mechanism searched; support was tracer/tolerance context rather than WT biochemical-inhibition gain |
| EGFR-SEED-14.01 | 6-salicyl quinazoline ortho-H adjacent to the salicyl carbonyl -> ortho-OH; hydrogen-bond donor installation | retained_strategy_id | EGFR_WT_INHIB_019 |
| EGFR-SEED-14.02 | pyridyl acceptor N at meta vector -> regioisomeric pyridyl N at para vector while retaining attachments; hydrogen-bond acceptor repositioning | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-14.03 | hinge-facing exocyclic NH donor -> H at the same core carbon; hydrogen-bond donor deletion | excluded_mechanistically_indefensible | removes a supported hinge interaction without compensating evidence |
| EGFR-SEED-14.04 | phenolic OH donor -> O-methyl ether at the same site; hydrogen-bond donor masking | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT-improvement support |
| EGFR-SEED-14.05 | phenolic OH at a defined polar vector -> primary sulfonamide at the same aryl carbon; donor/acceptor bioisosteric replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-15.01 | buried aryl-ether oxygen lacking a satisfied contact -> methylene at the same two attachments; buried heteroatom deletion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying EGFR WT structural evidence for an unsatisfied buried ether |
| EGFR-SEED-15.02 | buried aryl-ether oxygen lacking a satisfied contact -> sulfur at the same two attachments; buried heteroatom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying EGFR WT structural evidence for the proposed site |
| EGFR-SEED-16.01 | TAK-285-like pyrrolo[3,2-d]pyrimidine distal ring CH at the Thr854-water vector -> ring N at that vector; polar-atom installation to support the water network | retained_strategy_id | EGFR_WT_INHIB_018 |
| EGFR-SEED-16.02 | TAK-285-like distal ring N at one water-facing position -> regioisomeric ring N at an adjacent water-facing position; water-network acceptor repositioning | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying exact or bounded WT support |
| EGFR-SEED-16.03 | water-facing pyridine N -> nitrile-bearing phenyl at the corresponding vector; water-network acceptor replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-16.04 | TAK-285-like water-facing ring N -> CH at the same position; water-network acceptor deletion | excluded_mechanistically_indefensible | removes an experimentally observed WT water-mediated interaction without compensating evidence |
| EGFR-SEED-17.01 | pocket-facing aryl H adjacent to a crystallographic pocket water -> methyl at the same aryl carbon; hydrophobe installation to displace water | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying EGFR WT structural/thermodynamic evidence for unfavorable-water displacement |
| EGFR-SEED-17.02 | pocket-facing methyl adjacent to a crystallographic pocket water -> isopropyl at the same aryl carbon; hydrophobe growth to displace water | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying EGFR WT structural/thermodynamic evidence for unfavorable-water displacement |
| EGFR-SEED-18.01 | three-atom ATP-site side-chain linker -> two-atom linker preserving both attachment identities; linker shortening | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-18.02 | two-atom ATP-site side-chain linker -> three-atom linker preserving both attachment identities; linker lengthening | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-18.03 | ATP-site side-chain -CH2- linker atom -> -O- at the corresponding position; linker atom replacement | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support |
| EGFR-SEED-18.04 | -CH2-NH- linker between quinazoline and salicyl ring -> -CO-NH- linker preserving endpoints; bond-order/electronic linker edit | excluded_mechanistically_indefensible | examined WT enzyme series reported no material potency advantage for this change |
| EGFR-SEED-18.05 | acyclic solvent-front aminoalkyl side chain -> corresponding small cyclic amine linker preserving core and terminal attachment vectors; cyclization | excluded_evidence_unverified | exact+family+mechanism searched; WT-improvement evidence not isolated from other topology/stereochemical changes |
| EGFR-SEED-18.06 | flexible salicyl carbonyl/aryl geometry -> ortho-hydroxy salicyl motif capable of an intramolecular O-H···O=C contact; conformational preorganization | exact_duplicate_of | EGFR_WT_INHIB_019 |
| EGFR-SEED-19.01 | R-pyrrolidine Cys797-warhead spacer -> S-pyrrolidine spacer with identical connectivity and acrylamide; stereochemical inversion | retained_strategy_id | EGFR_WT_INHIB_017 |
| EGFR-SEED-19.02 | achiral cyclic Cys797-warhead spacer -> single-configured carbon-substituted pyrrolidine spacer at the corresponding vector; stereocenter installation | excluded_evidence_unverified | exact+family+mechanism searched; available WT data do not isolate stereocenter installation from topology change |
| EGFR-SEED-19.03 | freely rotating biaryl ATP-site inhibitor -> configurationally stable atropisomer with the same substituents; atropisomer control | excluded_out_of_scope | targeted literature support found RET/EGFR-mutant applications, not transferable WT-improvement evidence |
| EGFR-SEED-19.04 | flexible aryl-linker-aryl ATP-site motif -> fused or bridged rigid analogue preserving both pharmacophore vectors; rigidification | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support beyond other non-equivalent edits |
| EGFR-SEED-20.01 | single core substituent at one peripheral carbon -> same substituent enumerated across named nonequivalent 6- and 7-quinazoline positions with hinge motif fixed; core positional scan | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying position-by-position WT evidence isolated from substituent-class changes |
| EGFR-SEED-20.02 | 6-quinazoline solvent-exit substituent -> 7-quinazoline solvent-exit substituent with identical tail and hinge/aniline motifs; exit-vector relocation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying matched WT EGFR support |
| EGFR-SEED-21.01 | 4-anilinoquinazoline ATP-site core -> pyrrolo[3,2-d]pyrimidine ATP-site core preserving Met793 anchor, hydrophobic-pocket attachment, and solvent exit vector; whole-core scaffold hop | exact_duplicate_of | EGFR_WT_INHIB_007 |
| EGFR-DISC-001 | N9-isopropyl purine-like ATP-site substituent -> N9-cyclopentyl substituent at the same attachment; hydrophobic-clamp growth/preorganization | retained_strategy_id | EGFR_WT_INHIB_013 |
| EGFR-DISC-002 | 6-salicyl-4-anilinoquinazoline para-H on the salicyl ring -> para-CF3 at the same carbon; hydrophobic/electronic substituent installation | retained_strategy_id | EGFR_WT_INHIB_020 |
| EGFR-DISC-003 | bromo-substituted 6-salicyl-4-anilinoquinazoline aryl position -> chloro at the same position; Br-to-Cl halogen replacement | retained_strategy_id | EGFR_WT_INHIB_021 |
| EGFR-DISC-004 | 6,7-open-edge 4-anilinoquinazoline -> morpholin-3-one-fused quinazoline across the 6,7 edge; core annulation | retained_strategy_id | EGFR_WT_INHIB_022 |
| EGFR-DISC-005 | 6,7-dioxygenated open-chain 4-anilinoquinazoline -> 6,7-alkylenedioxy-fused 4-anilinoquinazoline; core ring fusion | retained_strategy_id | EGFR_WT_INHIB_023 |
| EGFR-DISC-006 | meta-CF3 6-salicyl-4-anilinoquinazoline -> para-CF3 regioisomer with all other attachments fixed; peripheral substituent relocation | retained_strategy_id | EGFR_WT_INHIB_024 |
| EGFR-DISC-007 | 4-anilinoquinazoline fused bicyclic core -> 4-arylaminopyrimidine monocyclic core retaining hinge and aryl attachment vectors; core ring contraction/deannulation | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support for the isolated topology edit |
| EGFR-DISC-008 | quinazoline-like six-membered fused hinge system -> pyrimidoazepine-like seven-membered fused hinge system preserving hinge vectors; core ring expansion | excluded_evidence_unverified | exact+family+mechanism searched; no qualifying WT EGFR support for the isolated topology edit |
| EGFR-DISC-009 | R-pyrrolidine Cys797-warhead spacer -> S-pyrrolidine spacer with identical connectivity and acrylamide; stereochemical inversion | exact_duplicate_of | EGFR_WT_INHIB_017 |
| EGFR-DISC-010 | 7-methoxy 4-anilinoquinazoline -> 7-H analogue; methoxy deletion | excluded_mechanistically_indefensible | examined WT binding data showed potency loss after this deletion |
| EGFR-DISC-011 | Cys797-directed acrylamide -> propiolamide at the same cyclic-spacer attachment; warhead-class replacement | exact_duplicate_of | EGFR_WT_INHIB_015 |
| EGFR-DISC-012 | 2-fluoro-5-chloroaniline -> 2-fluoro-3-chloroaniline at the same quinazoline attachment; chlorine positional relocation | exact_duplicate_of | EGFR_WT_INHIB_009 |
| EGFR-DISC-013 | 2-fluoro-3-chloroaniline -> 2-fluoro-3,4-dichloroaniline at the same quinazoline attachment; H-to-Cl halogenation | exact_duplicate_of | EGFR_WT_INHIB_010 |
| EGFR-DISC-014 | -CH2-NH- linker between quinazoline and salicyl ring -> -CO-NH- linker preserving endpoints; linker electronic/rigidity edit | excluded_mechanistically_indefensible | examined WT enzyme series did not show a material potency advantage |

## 2. Compact evidence

| source_id | citation | endpoint_and_support | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | ---------------------- | ------------ | ---------------------- | ---------- |
| S01 | Morese PA et al. “Factors affecting irreversible inhibition of EGFR and influence of chirality on covalent binding.” *Commun Chem.* 2025;8:111. DOI: 10.1038/s42004-025-01501-6. URL: https://www.nature.com/articles/s42004-025-01501-6. citeturn21view0turn23view2turn23view3 | Primary article; WT EGFR TR-FRET ATP-site probe displacement, intact-protein WT covalent-adduct MS, and WT EGFR X-ray structures. Supports aniline halogen regiochemistry, 7-methoxy retention, 6/7 peripheral-series geometry, R-to-S spacer stereochemistry, acrylamide/propiolamide reactivity effects, and geometry-first Cys797 design [S01]. citeturn23view2turn23view3 | full-text examined | EGFR_WT_INHIB_002, EGFR_WT_INHIB_003, EGFR_WT_INHIB_004, EGFR_WT_INHIB_005, EGFR_WT_INHIB_009, EGFR_WT_INHIB_010, EGFR_WT_INHIB_011, EGFR_WT_INHIB_012, EGFR_WT_INHIB_014, EGFR_WT_INHIB_015, EGFR_WT_INHIB_017 | TR-FRET is a binding/probe-displacement proxy rather than catalytic inhibition. Propiolamide's higher intrinsic reactivity can mask noncovalent SAR; greater reactivity was not interpreted as generally superior. Only the authors’ own data were used; blocked-source-derived background was not used. |
| S02 | Aertgeerts K et al. “Structural Analysis of the Mechanism of Inhibition and Allosteric Activation of the Kinase Domain of HER2 Protein.” *J Biol Chem.* 2011;286:18756–18765. DOI: 10.1074/jbc.M110.206193. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3099692/ . citeturn26search0 | Primary structural article; experimental WT EGFR–TAK-285 complex supports an inactive DFG-in/αC-out ATP-site pose, a direct pyrrolo[3,2-d]pyrimidine N–Met793 interaction, a second ring-N water-mediated interaction toward Thr854, and occupancy of the Thr790-adjacent hydrophobic pocket [S02]. citeturn26search0 | full-text examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_002, EGFR_WT_INHIB_004, EGFR_WT_INHIB_006, EGFR_WT_INHIB_007, EGFR_WT_INHIB_018 | Structural rationale does not constitute a matched transformation or prove that CH-to-N insertion alone improves catalytic WT inhibition. |
| S03 | Stamos J, Sliwkowski MX, Eigenbrot C. “Structure of the epidermal growth factor receptor kinase domain alone and in complex with a 4-anilinoquinazoline inhibitor.” *J Biol Chem.* 2002;277:46265–46272. DOI: 10.1074/jbc.M207135200. URL: https://pubmed.ncbi.nlm.nih.gov/12196540/ . citeturn26search1 | Primary WT EGFR structural study; establishes the WT EGFR–erlotinib 4-anilinoquinazoline ATP-site complex, PDB 1M17, as an experimental reference for preserving the canonical hinge/pocket architecture during scaffold hopping [S03]. citeturn26search1 | abstract/figure examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_007 | Abstract/figure-level examination only; detailed atom-by-atom interaction claims are assigned principally to the fully examined WT structural source S02. |
| S04 | Li DD et al. “Optimization of Substituted 6-Salicyl-4-Anilinoquinazoline Derivatives as Dual EGFR/HER2 Tyrosine Kinase Inhibitors.” *PLoS One.* 2013;8:e69427. DOI: 10.1371/journal.pone.0069427. URL: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0069427 . citeturn21view2turn22view0turn22view1 | Primary article; human EGFR enzyme IC50 SAR supports locally potency-favored salicyl OH, para rather than meta substitution in the reported series, CF3 substitution, and Cl-versus-Br/disubstitution effects; the ortho-OH was proposed to preorganize the salicyl carbonyl through an intramolecular hydrogen bond [S04]. citeturn22view0turn22view1 | full-text examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_004, EGFR_WT_INHIB_019, EGFR_WT_INHIB_020, EGFR_WT_INHIB_021, EGFR_WT_INHIB_024 | Accessible text identifies human EGFR enzyme IC50 but does not provide all exact matched-pair table values/construct and ATP conditions needed for the strict direct_wild_type_EGFR_inhibition label. Docking-based interaction assignments are treated as hypotheses. Only this paper’s own experimental series was used; inherited material from blocked references was not used. |
| S05 | Zhu SJ et al. “Structural insights into drug development strategy targeting EGFR T790M/C797S.” *Oncotarget.* 2018;9:13652–13665. DOI: 10.18632/oncotarget.24113. URL: https://www.oncotarget.com/article/24113/text/ . citeturn18search17 | Primary structural/SAR article; purine-like inhibitors show Met793-directed hinge contacts and a Leu718/Val726/Leu844 hydrophobic-clamp size preference, including a cyclopentyl geometry favored over smaller isopropyl and less-compatible cyclohexyl groups [S05]. | full-text examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_002, EGFR_WT_INHIB_008, EGFR_WT_INHIB_013 | Exact inhibitor structures were obtained with mutant EGFR. Support is therefore limited to demonstrably conserved, transferable ATP-site geometry; mutant potency is not used as WT potency evidence. |
| S06 | Todsaporn D et al. “Discovery of Novel EGFR Inhibitor Targeting Wild-Type and Mutant EGFR.” *Molecules.* 2023;28:3014. DOI: 10.3390/molecules28073014. URL: https://www.mdpi.com/1420-3049/28/7/3014 . citeturn19search4turn19search13 | Primary article; biochemical WT EGFR inhibition is reported for the PD series and the proposed WT ATP-site model places the hinge-binding heterocycle in a Met793 hydrogen-bonding geometry, providing independent WT relevance for alternate hinge chemotypes [S06]. citeturn19search13 | abstract/figure examined | EGFR_WT_INHIB_001, EGFR_WT_INHIB_008 | Abstract/figure only; the Met793 pose is modeled rather than an experimental WT co-crystal, and no exact pyrimidine-to-2-aminopyrimidine matched pair was verified. |
| S07 | Qin X et al. “Novel morpholin-3-one fused quinazoline derivatives as new EGFR inhibitors.” *Bioorg Med Chem Lett.* 2016. DOI: no DOI found. URL: https://www.sciencedirect.com/science/article/am/pii/S0960894X16301123 . citeturn24search10 | Primary article; the abstract reports a morpholin-3-one-fused quinazoline series with nineteen compounds showing EGFRwt kinase IC50 below 1 µM, supporting the bounded 6,7-edge annulation family [S07]. citeturn24search10 | abstract/figure examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_022 | Abstract/figure only; no isolated unannulated-to-annulated matched pair was verified, so the retained operation is mechanistic_hypothesis rather than direct evidence. |
| S08 | Li DD et al. “Discovery of 6-substituted 4-anilinoquinazolines with dioxygenated rings as novel EGFR tyrosine kinase inhibitors.” *Bioorg Med Chem Lett.* 2012;22:5870–5875. DOI: no DOI found. URL: https://pubmed.ncbi.nlm.nih.gov/22901387/ . citeturn19search14turn24search2 | Primary article; examined abstract identifies synthesized 6-substituted 4-anilinoquinazolines containing fused dioxygenated-ring motifs as EGFR tyrosine-kinase inhibitors, supporting 6,7-alkylenedioxy ring fusion as a bounded medicinal-chemistry family [S08]. citeturn24search2 | abstract/figure examined | EGFR_WT_INHIB_003, EGFR_WT_INHIB_023 | Abstract/figure only; exact WT construct and an open-chain-to-fused matched pair were not verified. The paper’s own synthesized series, not inherited blocked-source results, is the support used. |
| S09 | Pemberton N et al. “Vinylpyridine as a Tunable Covalent Warhead Targeting C797 in EGFR.” *ACS Med Chem Lett.* 2024. DOI: 10.1021/acsmedchemlett.3c00425. URL: https://pubs.acs.org/doi/10.1021/acsmedchemlett.3c00425 . citeturn20search1turn20search3 | Primary article; explicitly develops vinylpyridine electrophiles for covalent targeting of EGFR C797, establishing the warhead class as a chemically defined alternative to conventional Michael acceptors [S09]. citeturn20search1 | abstract/figure examined | EGFR_WT_INHIB_005, EGFR_WT_INHIB_016 | Abstract/figure only; an exact acrylamide-to-vinylpyridine WT biochemical matched pair was not verified. WT-specific applicability is therefore mechanistic and additionally anchored by direct WT Cys797 engagement in S01. |
| S10 | Park JH et al. “Erlotinib binds both inactive and active conformations of the EGFR tyrosine kinase domain.” *Biochem J.* 2012;448:417–423. DOI: no DOI found. URL: https://portlandpress.com/biochemj/article/448/3/417/45941/Erlotinib-binds-both-inactive-and-active . citeturn26search25 | Primary conformational study; establishes that an ATP-site EGFR inhibitor can remain compatible with more than one kinase-domain conformation, supporting conformation-aware rather than single-pose-only preorganization [S10]. citeturn26search25 | abstract/figure examined | EGFR_WT_INHIB_004 | Abstract/figure only; this is a conformational design principle, not an exact molecular-edit matched pair. |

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
      "primary_edit_type": "hinge pharmacophore redesign",
      "required_motif": [
        "ATP-site heteroaryl hinge-binding core"
      ],
      "edit_instruction": "Redesign the heteroaryl core so a binding-competent donor/acceptor pattern remains geometrically aligned with the Met793 backbone while established pocket and solvent exit vectors are retained.",
      "property_liability_or_mechanism": [
        "loss of the principal hinge anchor",
        "core reorientation during scaffold changes"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "an experimental or strongly supported ATP-site pose defines the Met793-facing vector"
      ],
      "preserve_constraints": [
        "hydrophobic-pocket and solvent-exit attachment identities",
        "intended active or inactive ATP-site binding mode"
      ],
      "expected_directional_changes": [
        "satisfy_Met793_hinge_geometry",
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
          "from": "4-anilinoquinazoline hinge pharmacophore",
          "to": "pyrrolo[3,2-d]pyrimidine hinge pharmacophore with matched Met793 and exit-vector geometry"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_002",
      "strategy_name": "Optimize wild-type gatekeeper-adjacent hydrophobic occupancy",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "pocket-facing substituent optimization",
      "required_motif": [
        "ATP-site substituent directed behind or beside wild-type Thr790"
      ],
      "edit_instruction": "Change size, regiochemistry, or hydrophobic surface only at the established Thr790-adjacent vector to improve pocket complementarity without forcing a new core pose.",
      "property_liability_or_mechanism": [
        "underfilled wild-type hydrophobic pocket",
        "steric mismatch near Thr790"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the WT EGFR pose places the substituent in the Thr790-adjacent hydrophobic region"
      ],
      "preserve_constraints": [
        "Met793 hinge anchor",
        "existing substituent attachment atom and pocket-facing vector"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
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
          "from": "2-fluoro-5-chloroaniline pocket group",
          "to": "2-fluoro-3-chloroaniline pocket group at the same attachment"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_003",
      "strategy_name": "Exploit validated fused-core peripheral exit vectors",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "peripheral substituent design",
      "required_motif": [
        "4-anilinoquinazoline-like core with experimentally used 6- or 7-edge substitution"
      ],
      "edit_instruction": "Edit only a validated peripheral position to add a locally supported substituent or fused motif while retaining hinge and hydrophobic-pocket vectors.",
      "property_liability_or_mechanism": [
        "underused peripheral pocket or solvent-facing space",
        "need for local interaction tuning without core displacement"
      ],
      "allowed_modification_scope": [
        "non-core_substituent",
        "scaffold_core"
      ],
      "applicable_when": [
        "the chosen 6- or 7-edge vector is supported by a WT-relevant EGFR series"
      ],
      "preserve_constraints": [
        "hinge-binding motif",
        "aniline or equivalent hydrophobic-pocket attachment"
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "7-H 4-anilinoquinazoline",
          "to": "7-methoxy 4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_004",
      "strategy_name": "Preorganize the EGFR-bound conformation without changing pharmacophore identity",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "conformational preorganization",
      "required_motif": [
        "flexible ATP-site ligand with a structurally defined bound geometry"
      ],
      "edit_instruction": "Restrict torsional or stereochemical freedom so the low-energy solution conformer more closely matches the supported WT EGFR-bound geometry.",
      "property_liability_or_mechanism": [
        "ligand strain",
        "entropic cost of binding",
        "misaligned covalent or noncovalent vectors"
      ],
      "allowed_modification_scope": [
        "linker",
        "non-core_substituent"
      ],
      "applicable_when": [
        "a WT structure or closely transferable geometry identifies the productive conformer"
      ],
      "preserve_constraints": [
        "hinge anchor",
        "attachment identities and intended three-dimensional vectors"
      ],
      "expected_directional_changes": [
        "decrease_wild_type_EGFR_IC50",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "synthetic_complexity_increase",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "R-configured pyrrolidine warhead spacer",
          "to": "S-configured pyrrolidine warhead spacer with unchanged connectivity"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_005",
      "strategy_name": "Tune wild-type Cys797 covalency by geometry before intrinsic reactivity",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "covalent inhibitor design",
      "required_motif": [
        "WT-compatible ATP-site scaffold with an electrophile vector toward Cys797"
      ],
      "edit_instruction": "Prioritize electrophile trajectory and noncovalent recognition, then adjust warhead class or reactivity only within geometry that can productively engage Cys797.",
      "property_liability_or_mechanism": [
        "poor Cys797 reach or trajectory",
        "excess intrinsic electrophile reactivity masking recognition SAR"
      ],
      "allowed_modification_scope": [
        "linker",
        "non-core_substituent"
      ],
      "applicable_when": [
        "WT Cys797 engagement or a WT structure supports the covalent trajectory"
      ],
      "preserve_constraints": [
        "Met793 and pocket recognition",
        "Cys797-facing attachment vector"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "reactive_metabolite_risk"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "nonreactive acetamide on a Cys797-facing spacer",
          "to": "acrylamide on the same Cys797-facing spacer"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_006",
      "strategy_name": "Engineer direct and water-mediated polar contacts only at validated WT vectors",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "polar interaction network design",
      "required_motif": [
        "ATP-site polar atom near a structurally resolved WT EGFR interaction network"
      ],
      "edit_instruction": "Install or preserve a polar atom only when its orientation can satisfy a direct hinge contact or a supported water-mediated network without creating buried unsatisfied polarity.",
      "property_liability_or_mechanism": [
        "unsatisfied polarity",
        "missed direct or water-mediated hydrogen bond"
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "non-core_substituent"
      ],
      "applicable_when": [
        "a WT EGFR structure resolves the relevant direct or water-mediated contact geometry"
      ],
      "preserve_constraints": [
        "core pose",
        "neighboring hydrophobic packing and water-network access"
      ],
      "expected_directional_changes": [
        "satisfy_Met793_hinge_geometry",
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
          "from": "distal pyrrolopyrimidine ring CH at a Thr854-water vector",
          "to": "distal pyrrolopyrimidine ring N at the same water-network vector"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_007",
      "strategy_name": "Hop a 4-anilinoquinazoline hinge core to pyrrolo[3,2-d]pyrimidine",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "whole-core scaffold replacement",
      "required_motif": [
        "4-anilinoquinazoline-like ATP-site core with defined hinge, hydrophobe, and solvent attachments"
      ],
      "edit_instruction": "Replace the quinazoline core with pyrrolo[3,2-d]pyrimidine while mapping the Met793-facing acceptor and both major exit vectors onto the new core.",
      "property_liability_or_mechanism": [
        "need for a new core while preserving WT EGFR recognition",
        "core-specific property liability"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the new core can reproduce the WT Met793 contact and established hydrophobic-pocket trajectory"
      ],
      "preserve_constraints": [
        "attachment identities",
        "relative hinge-to-pocket and hinge-to-solvent vectors"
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
          "from": "4-anilinoquinazoline core with one hinge-facing ring N",
          "to": "pyrrolo[3,2-d]pyrimidine core with the corresponding Met793-facing ring N"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_008",
      "strategy_name": "Install an exocyclic amino donor on a pyrimidine hinge core",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "exocyclic donor installation",
      "required_motif": [
        "pyrimidine-like hinge core lacking a C2 exocyclic donor"
      ],
      "edit_instruction": "Replace C2-H with C2-NH2 when the resulting 2-aminopyrimidine geometry can pair the exocyclic donor with the ring acceptor toward Met793.",
      "property_liability_or_mechanism": [
        "single-contact hinge recognition",
        "suboptimal hinge complementarity"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "modeling or structure places C2-NH2 toward the Met793 carbonyl without steric conflict"
      ],
      "preserve_constraints": [
        "ring acceptor orientation",
        "hydrophobic-pocket and solvent exit vectors"
      ],
      "expected_directional_changes": [
        "satisfy_Met793_hinge_geometry",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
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
      "strategy_id": "EGFR_WT_INHIB_009",
      "strategy_name": "Relocate an aniline chlorine from the 5-position to the 3-position",
      "strategy_tier": "core",
      "evidence_basis": "binding_proxy",
      "primary_edit_type": "substituent positional relocation",
      "required_motif": [
        "2-fluoro-5-chloroaniline attached to a WT-binding 4-anilinoquinazoline-like core"
      ],
      "edit_instruction": "Move the chlorine from aniline C5 to C3 while preserving the 2-fluoro group, aniline attachment atom, core, and other substituents.",
      "property_liability_or_mechanism": [
        "suboptimal hydrophobic-pocket regiochemistry"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the aniline occupies the canonical WT EGFR hydrophobic-pocket vector"
      ],
      "preserve_constraints": [
        "aniline-to-core bond",
        "2-fluoro substituent and remaining scaffold"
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
      "strategy_id": "EGFR_WT_INHIB_010",
      "strategy_name": "Install a second chlorine on 2-fluoro-3-chloroaniline",
      "strategy_tier": "core",
      "evidence_basis": "binding_proxy",
      "primary_edit_type": "halogen installation",
      "required_motif": [
        "2-fluoro-3-chloroaniline hydrophobic-pocket group on a WT-binding anilinoquinazoline"
      ],
      "edit_instruction": "Replace aniline C4-H with chlorine, keeping the 2-fluoro and 3-chloro substituents and the aniline attachment fixed.",
      "property_liability_or_mechanism": [
        "underfilled hydrophobic surface near the aniline pocket vector"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the C4 vector remains inside the WT hydrophobic pocket rather than solvent exposed"
      ],
      "preserve_constraints": [
        "aniline attachment atom",
        "hinge core and C2-fluoro/C3-chloro pattern"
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
      "strategy_id": "EGFR_WT_INHIB_011",
      "strategy_name": "Install 7-methoxy on a 4-anilinoquinazoline core",
      "strategy_tier": "core",
      "evidence_basis": "binding_proxy",
      "primary_edit_type": "alkoxy installation",
      "required_motif": [
        "7-H 4-anilinoquinazoline-like WT EGFR binder"
      ],
      "edit_instruction": "Replace 7-H with methoxy while preserving the 4-aniline and any 6-position substituent or exit vector.",
      "property_liability_or_mechanism": [
        "loss of productive peripheral recognition in 7-unsubstituted analogues"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the series uses the same 7-position orientation as the examined WT-binding anilinoquinazolines"
      ],
      "preserve_constraints": [
        "4-aniline hydrophobic vector",
        "6-position attachment identity when present"
      ],
      "expected_directional_changes": [
        "increase_wild_type_binding_affinity",
        "preserve_inhibitor_mode"
      ],
      "tradeoff_watchlist": [
        "solubility_loss",
        "metabolic_instability"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "7-H-4-anilinoquinazoline",
          "to": "7-methoxy-4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_012",
      "strategy_name": "Add a 6-alkoxy side-chain beside a retained 7-methoxy group",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "matched peripheral disubstitution",
      "required_motif": [
        "7-methoxy-4-anilinoquinazoline with 6-H and an established WT-compatible pose"
      ],
      "edit_instruction": "Replace 6-H with an O-linked side chain while retaining 7-methoxy and the 4-aniline vector, using the experimentally exploited 6-edge exit direction.",
      "property_liability_or_mechanism": [
        "unused peripheral exit vector",
        "need for added local contacts without changing hinge recognition"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the 6-position projects toward the validated peripheral or solvent-facing region"
      ],
      "preserve_constraints": [
        "7-methoxy",
        "4-aniline and hinge geometry"
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "permeability_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "6-H-7-methoxy-4-anilinoquinazoline",
          "to": "6-alkoxy-side-chain-7-methoxy-4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_013",
      "strategy_name": "Replace an N9 isopropyl hydrophobe with cyclopentyl",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "hydrophobe replacement",
      "required_motif": [
        "purine-like ATP-site core bearing an N9-isopropyl substituent toward the Leu718/Val726/Leu844 hydrophobic clamp"
      ],
      "edit_instruction": "Replace N9-isopropyl with N9-cyclopentyl while leaving the hinge-binding core and other exit vectors unchanged.",
      "property_liability_or_mechanism": [
        "underfilled hydrophobic clamp",
        "suboptimal hydrophobe shape"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the WT-compatible pose directs N9 toward the conserved Leu718/Val726/Leu844 clamp"
      ],
      "preserve_constraints": [
        "N9 attachment atom",
        "hinge contacts and other substituent vectors"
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
          "from": "N9-isopropyl purine-like hinge binder",
          "to": "N9-cyclopentyl purine-like hinge binder"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_014",
      "strategy_name": "Replace a matched acetamide with a Cys797-directed acrylamide",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "electrophile installation",
      "required_motif": [
        "nonreactive acetamide on a spacer already oriented toward WT Cys797"
      ],
      "edit_instruction": "Replace the terminal acetamide with acrylamide without moving the spacer attachment or ATP-site scaffold.",
      "property_liability_or_mechanism": [
        "absence of productive WT Cys797 covalency despite correct reach"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "WT structure or engagement data show that the spacer places the amide terminus beside Cys797"
      ],
      "preserve_constraints": [
        "noncovalent ATP-site interactions",
        "warhead attachment atom and spacer stereochemistry"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "reactive_metabolite_risk"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "spacer-NHCOCH3",
          "to": "spacer-NHCOCH=CH2"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_015",
      "strategy_name": "Replace a Cys797-directed acrylamide with propiolamide",
      "strategy_tier": "special_case",
      "evidence_basis": "binding_proxy",
      "primary_edit_type": "warhead-class replacement",
      "required_motif": [
        "Cys797-facing acrylamide on a WT-binding ATP-site scaffold"
      ],
      "edit_instruction": "Replace acrylamide with propiolamide at the same attachment only when faster electrophile chemistry is intentionally being tested.",
      "property_liability_or_mechanism": [
        "insufficient apparent covalent contribution at the assay timescale"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the acrylamide trajectory already reaches WT Cys797 and noncovalent affinity is retained"
      ],
      "preserve_constraints": [
        "warhead attachment atom",
        "spacer geometry and ATP-site pharmacophore"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "reactive_metabolite_risk"
      ],
      "risk_level": "high",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "spacer-NHCOCH=CH2",
          "to": "spacer-NHCOC≡CH"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_016",
      "strategy_name": "Replace an acrylamide with a Cys797-directed vinylpyridine warhead",
      "strategy_tier": "special_case",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "warhead-class replacement",
      "required_motif": [
        "WT-compatible Cys797-facing electrophile vector currently bearing acrylamide"
      ],
      "edit_instruction": "Replace the acrylamide with a vinylpyridine electrophile only after re-establishing the Cys797 trajectory for the new warhead geometry.",
      "property_liability_or_mechanism": [
        "need to tune covalent reactivity or orientation without abandoning Cys797 targeting"
      ],
      "allowed_modification_scope": [
        "non-core_substituent",
        "linker"
      ],
      "applicable_when": [
        "the ATP-site pose provides a Cys797-facing exit vector and the vinylpyridine can be positioned for thiol addition"
      ],
      "preserve_constraints": [
        "hinge and hydrophobic-pocket interactions",
        "Cys797-facing trajectory"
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
          "to": "Cys797-facing vinylpyridine electrophile"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_017",
      "strategy_name": "Invert a Cys797-warhead pyrrolidine spacer from R to S",
      "strategy_tier": "special_case",
      "evidence_basis": "covalent_engagement_proxy",
      "primary_edit_type": "stereochemical inversion",
      "required_motif": [
        "R-configured pyrrolidine spacer linking a WT-binding quinazoline to acrylamide"
      ],
      "edit_instruction": "Invert only the pyrrolidine stereocenter from R to S while preserving connectivity, warhead, core, and substituents.",
      "property_liability_or_mechanism": [
        "strained productive covalent geometry",
        "misaligned Cys797 trajectory"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "the spacer stereocenter controls acrylamide approach to WT Cys797"
      ],
      "preserve_constraints": [
        "connectivity",
        "warhead class and ATP-site pharmacophore"
      ],
      "expected_directional_changes": [
        "improve_Cys797_engagement",
        "increase_wild_type_binding_affinity"
      ],
      "tradeoff_watchlist": [
        "selectivity_loss",
        "synthetic_complexity_increase"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "R-pyrrolidine-acrylamide spacer",
          "to": "S-pyrrolidine-acrylamide spacer"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_018",
      "strategy_name": "Insert a distal ring nitrogen to support the Thr854 water network",
      "strategy_tier": "exploratory",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "ring CH-to-N insertion",
      "required_motif": [
        "pyrrolo[3,2-d]pyrimidine-like hinge core with a distal ring CH aligned to the WT Thr854-associated water network"
      ],
      "edit_instruction": "Replace the distal water-facing ring CH with N while keeping the separate Met793-anchoring ring N and substituent vectors unchanged.",
      "property_liability_or_mechanism": [
        "missed water-mediated polar stabilization"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the WT pose places the new N at the observed water-mediated Thr854 vector without perturbing the hinge anchor"
      ],
      "preserve_constraints": [
        "Met793-facing acceptor",
        "core substitution and exit-vector geometry"
      ],
      "expected_directional_changes": [
        "preserve_inhibitor_mode",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "potency_loss",
        "selectivity_loss"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "distal-CH pyrrolo[3,2-d]pyrimidine analogue",
          "to": "distal-N pyrrolo[3,2-d]pyrimidine analogue"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_019",
      "strategy_name": "Install ortho-hydroxyl on a 6-salicyl quinazoline substituent",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "hydrogen-bond donor installation",
      "required_motif": [
        "6-salicyl-4-anilinoquinazoline with ortho-H adjacent to the salicyl carbonyl"
      ],
      "edit_instruction": "Replace the salicyl ortho-H with OH to enable the locally reported potency-favoring polar and intramolecular-hydrogen-bond geometry.",
      "property_liability_or_mechanism": [
        "flexible salicyl orientation",
        "missing local polar stabilization"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the salicyl carbonyl and ortho position are retained in the same 6-position attachment geometry"
      ],
      "preserve_constraints": [
        "quinazoline hinge motif",
        "salicyl attachment and carbonyl"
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
      "strategy_id": "EGFR_WT_INHIB_020",
      "strategy_name": "Install para-trifluoromethyl on the 6-salicyl aryl ring",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "trifluoromethyl installation",
      "required_motif": [
        "6-salicyl-4-anilinoquinazoline with para-H on the salicyl ring"
      ],
      "edit_instruction": "Replace the salicyl para-H with CF3 while retaining the salicyl carbonyl, quinazoline attachment, and aniline motif.",
      "property_liability_or_mechanism": [
        "underoptimized peripheral hydrophobic/electronic substitution"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the para vector corresponds to the potency-favored position in the examined human EGFR enzyme series"
      ],
      "preserve_constraints": [
        "salicyl attachment identity",
        "hinge and aniline pharmacophores"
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
          "from": "para-H 6-salicyl-4-anilinoquinazoline",
          "to": "para-CF3 6-salicyl-4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_021",
      "strategy_name": "Replace an aryl bromine with chlorine in a 6-salicyl quinazoline series",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "halogen replacement",
      "required_motif": [
        "bromo-substituted aryl position in a 6-salicyl-4-anilinoquinazoline EGFR series"
      ],
      "edit_instruction": "Replace Br with Cl at the identical aryl carbon without changing substitution pattern or attachment vectors.",
      "property_liability_or_mechanism": [
        "suboptimal halogen size at a WT EGFR-compatible aryl site"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the matched local series supports chlorine at that exact aryl vector"
      ],
      "preserve_constraints": [
        "aryl regiochemistry",
        "quinazoline and salicyl attachment identities"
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
          "from": "aryl-Br 6-salicyl-4-anilinoquinazoline",
          "to": "aryl-Cl 6-salicyl-4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_022",
      "strategy_name": "Annulate a morpholin-3-one ring across the quinazoline peripheral edge",
      "strategy_tier": "exploratory",
      "evidence_basis": "mechanistic_hypothesis",
      "primary_edit_type": "core annulation",
      "required_motif": [
        "4-anilinoquinazoline with an unannulated 6,7 peripheral edge"
      ],
      "edit_instruction": "Fuse a morpholin-3-one ring across the 6,7 edge while preserving the quinazoline hinge nitrogens and 4-aniline attachment.",
      "property_liability_or_mechanism": [
        "need for peripheral topology and preorganization change without replacing the hinge core"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "the fused ring does not occlude the Met793 hinge vector or 4-aniline hydrophobic trajectory"
      ],
      "preserve_constraints": [
        "quinazoline hinge atom identities",
        "4-aniline attachment"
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
      "strategy_id": "EGFR_WT_INHIB_023",
      "strategy_name": "Fuse an alkylenedioxy ring across the quinazoline 6,7 edge",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "core ring fusion",
      "required_motif": [
        "6,7-dioxygenated 4-anilinoquinazoline capable of O-to-O bridging"
      ],
      "edit_instruction": "Bridge the two 6,7 oxygen substituents with a short alkylene unit to create a fused alkylenedioxy ring while retaining hinge and 4-aniline vectors.",
      "property_liability_or_mechanism": [
        "excess peripheral flexibility",
        "opportunity to preorganize a validated dioxygenated edge"
      ],
      "allowed_modification_scope": [
        "scaffold_core"
      ],
      "applicable_when": [
        "both oxygens occupy the experimentally explored 6,7 edge and bridging does not alter the hinge anchor"
      ],
      "preserve_constraints": [
        "6- and 7-oxygen attachment identities",
        "4-aniline and hinge geometry"
      ],
      "expected_directional_changes": [
        "preserve_vector_geometry",
        "decrease_wild_type_EGFR_IC50"
      ],
      "tradeoff_watchlist": [
        "synthetic_complexity_increase",
        "potency_loss"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "6,7-dihydroxy-4-anilinoquinazoline",
          "to": "6,7-(O-CH2-CH2-O)-fused 4-anilinoquinazoline"
        }
      ]
    },
    {
      "strategy_id": "EGFR_WT_INHIB_024",
      "strategy_name": "Relocate a salicyl trifluoromethyl substituent from meta to para",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_heuristic",
      "primary_edit_type": "substituent positional relocation",
      "required_motif": [
        "meta-CF3 6-salicyl-4-anilinoquinazoline"
      ],
      "edit_instruction": "Move CF3 from the salicyl meta position to the para position, holding the salicyl attachment, carbonyl, quinazoline, and aniline pattern fixed.",
      "property_liability_or_mechanism": [
        "suboptimal peripheral substituent regiochemistry"
      ],
      "allowed_modification_scope": [
        "non-core_substituent"
      ],
      "applicable_when": [
        "the salicyl ring is attached through the same 6-position vector used in the examined enzyme SAR"
      ],
      "preserve_constraints": [
        "all non-CF3 substituents",
        "salicyl-to-core attachment and hinge pharmacophore"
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
          "from": "meta-CF3 6-salicyl-4-anilinoquinazoline",
          "to": "para-CF3 6-salicyl-4-anilinoquinazoline"
        }
      ]
    }
  ]
}
```