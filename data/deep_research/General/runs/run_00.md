## 1. Compact research and strategy audit

`search_scope:` ring size; cyclization/ring opening; annulation/fusion; saturation/aromaticity; ring-atom/heteroatom editing; linker length/composition/geometry/rigidity; substituent occupancy and position; functional-group interconversion; bioisosteric replacement; hydrogen-bond pattern; local polarity; ionization/pKa; stereochemistry; conformational restriction; scaffold hopping; molecular simplification; intramolecular hydrogen bonding; isotope substitution; skeletal editing; primary medicinal-chemistry series, matched-molecular-pair/analogue-series datasets, experimental structural/NMR studies, primary synthetic editing studies, and primary cheminformatics/database papers

`sources:` sources_identified=18; sources_screened=18; sources_examined=17; sources_included=15; sources_used_directly=13; full_text_examined=3

`discovery:` open_discovery_completed=yes; seeded_gap_audit_completed=yes; open_ended_expansion_completed=yes

`coverage_audit:` areas_accounted=12/12; registered_seed_operations=20; registered_discovered_operations=3; all_gap_searches_completed=yes

`retained:` total_strategies=15; strategies_by_tier={core:14, exploratory:0, special_case:1}; strategies_by_evidence_basis={matched_molecular_pair_statistical_evidence:9, cross_series_medicinal_chemistry_evidence:0, series_level_transformation_evidence:1, structural_rationale:2, medicinal_chemistry_review_precedent:0, mechanistic_rationale:3}

`disposition:` operations_examined=23; retained_as_strategy=15; represented_as_implementation_of=0; merged_into=0; excluded_too_narrow_or_series_specific=0; excluded_too_vague=3; excluded_out_of_scope=0; excluded_evidence_unverified=5

`compression:` operations_mapped_to_final_strategies=15; final_strategy_count=15; multiple_operations_may_share_strategy=yes

`final_expansion_new_strategies:` 0

`source_reconciliation:` evidence_table_rows=15; supported_strategy_id_union_count=15; final_strategy_count=15; unsupported_final_strategy_ids=[]; unknown_supported_strategy_ids=[]

`evidence_coverage:` grouped_strategies_with_full_text_scope_support=0/0; mapped_operations_with_qualifying_evidence=15/15; unsupported_mapped_operation_ids=[]; contradictory_source_support_rows=[]

`source_exclusion_audit:` blocked_sources=0; overlaps_detected=0; blocked_sources_used=0

`untracked_screening:` broad exploratory search-result scanning, terminology discovery, and citation-chain reconnaissance outside the prospectively tracked 18-source shortlist were not prospectively tracked

`search_limitations:` several publisher full texts were inaccessible; grouped cards were therefore avoided unless the operation could be supported at its bounded scope, and ring opening, ring fusion/annulation, substituent relocation, and molecular simplification were excluded rather than inferred from secondary-only or insufficiently examined evidence

| operation_id | discovered_operation | disposition | final_ref |
| ------------ | -------------------- | ----------- | --------- |
| GMCT-SEED-01.01 | Ring expansion/contraction with retained ring attachments | retained_as_strategy | GMCT_001 |
| GMCT-SEED-02.01 | Intramolecular ring closure/cyclization | retained_as_strategy | GMCT_002 |
| GMCT-SEED-02.02 | Ring opening/decyclization | excluded_evidence_unverified | targeted primary-evidence search did not verify the operation at required review depth |
| GMCT-SEED-02.03 | Ring fusion, annulation, and deannulation | excluded_evidence_unverified | qualifying primary medicinal-chemistry support for the complete bounded family was not verified |
| GMCT-SEED-03.01 | Aromatic/partially saturated/saturated ring-state editing | retained_as_strategy | GMCT_003 |
| GMCT-SEED-04.01 | Ring carbon/heteroatom pattern editing at fixed ring topology | retained_as_strategy | GMCT_004 |
| GMCT-SEED-05.01 | Linker homologation/dehomologation | retained_as_strategy | GMCT_005 |
| GMCT-SEED-05.02 | Linker atom or compact-group composition replacement | retained_as_strategy | GMCT_006 |
| GMCT-SEED-05.03 | Linker bond-geometry and local-rigidity editing | retained_as_strategy | GMCT_007 |
| GMCT-SEED-06.01 | Fixed-site substituent addition, deletion, size, shape, and branching scan | retained_as_strategy | GMCT_008 |
| GMCT-SEED-06.02 | Relocation of an otherwise retained substituent to another attachment position | excluded_evidence_unverified | isolated positional-relocation principle lacked qualifying primary support at required review depth |
| GMCT-SEED-07.01 | Local functional-group interconversion at retained attachment topology | retained_as_strategy | GMCT_009 |
| GMCT-SEED-08.01 | Function- or geometry-preserving bioisosteric motif replacement | retained_as_strategy | GMCT_010 |
| GMCT-SEED-09.01 | Accessible hydrogen-bond donor/acceptor pattern editing | retained_as_strategy | GMCT_011 |
| GMCT-SEED-09.02 | Generic local-polarity editing | excluded_too_vague | polarity is an optimization objective produced by several independent edit axes rather than one transformation dimension |
| GMCT-SEED-09.03 | Ionization-state and pKa editing around an ionizable center | retained_as_strategy | GMCT_012 |
| GMCT-SEED-10.01 | Configurational stereochemistry editing at fixed constitution | retained_as_strategy | GMCT_013 |
| GMCT-SEED-10.02 | Generic conformational restriction/rigidification | excluded_too_vague | umbrella spans cyclization, linker rigidification, stereochemical control, and core replacement rather than one primary edit dimension |
| GMCT-SEED-11.01 | Scaffold hopping/core-topology replacement with pharmacophore remapping | retained_as_strategy | GMCT_014 |
| GMCT-SEED-12.01 | Molecular simplification/deconstruction | excluded_evidence_unverified | review precedent was found, but qualifying primary support was not verified at the required review depth |
| GMCT-DISC-001 | Intramolecular-hydrogen-bond creation/disruption | retained_as_strategy | GMCT_015 |
| GMCT-DISC-002 | H→D isotopic substitution at metabolic or mechanistically sensitive sites | excluded_evidence_unverified | qualifying directly examined evidence was insufficient for retention in the frozen library |
| GMCT-DISC-003 | Single-atom skeletal editing as a generic umbrella | excluded_too_vague | insertion, deletion, substitution, ring-size, and heteroatom edits span independent structural axes |

## 2. Compact evidence

| source_id | citation | evidence_and_supported_principle | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | -------------------------------- | ------------ | ---------------------- | ---------- |
| S01 | Cuozzo A, et al. *SwissBioisostere 2021: updated structural, bioactivity and physicochemical data delivered by a reshaped web interface.* Nucleic Acids Res. 2022;50(D1):D1382-D1390. DOI: 10.1093/nar/gkab1047. URL: https://academic.oup.com/nar/article/50/D1/D1382/6426059. citeturn16view0 | [S01] The full paper constructs matched molecular pairs from ChEMBL and explicitly partitions replacements into one-attachment side chains, two-attachment linkers, and three-attachment scaffolds; the 2021 database contains more than 25 million unique replacements. At this broad replacement-family scope, the algorithmic space genuinely contains ring-containing fragment alternatives, length/composition/geometry-varying linkers, bioisosteric motif exchanges, and scaffold replacements, supporting those transformation axes without assuming a favorable property direction. citeturn16view0 | full-text examined | GMCT_004, GMCT_005, GMCT_006, GMCT_007, GMCT_010, GMCT_014 | Supports applicability and enumeration of broad fragment-replacement families, not a universal medicinal-chemistry outcome for any particular replacement. |
| S02 | Takeuchi K, Kunimoto R, Bajorath J. *Global Assessment of Substituents on the Basis of Analogue Series.* J Med Chem. 2020;63(23):15013-15020. DOI: 10.1021/acs.jmedchem.0c01607. URL: https://pubmed.ncbi.nlm.nih.gov/33253557/. citeturn15search6turn15search26 | [S02] Analysis of about 24,000 bioactive analogue series yielded more than 19,000 substituents and site-specific replacement networks, directly supporting fixed-site R-group/substituent exploration as a recurrent medicinal-chemistry design operation. citeturn15search6turn15search26 | abstract/figure examined | GMCT_008 | Supports substituent-space enumeration and replacement pathways; it does not imply that enlarging, deleting, or branching a substituent has a universally favorable direction. |
| S03 | Liu DH, et al. *Late-Stage Saturation of Drug Molecules.* J Am Chem Soc. 2024;146(17):11866-11875. DOI: 10.1021/jacs.4c00807. URL: https://pubmed.ncbi.nlm.nih.gov/38621677/. citeturn23search2turn23search6 | [S03] The study combines direct late-stage arene saturation with a ChEMBL analysis containing thousands of aromatic/saturated matched pairs; benzene→cyclohexane and pyridine→piperidine families dominate the identified pairs. It therefore directly supports ring saturation as a discrete edit axis and documents direct consequences such as increased sp3 character, while showing that heteroarene saturation can additionally change hydrogen bonding and ionization. citeturn23search2turn23search6 | abstract/figure examined | GMCT_003 | Individual potency, solubility, and stability changes are molecule-dependent; the evidence does not justify a universally favorable direction for saturation. |
| S04 | Over B, et al. *Impact of Stereospecific Intramolecular Hydrogen Bonding on Cell Permeability and Physicochemical Properties.* J Med Chem. 2014;57(6):2746-2754. DOI: 10.1021/jm500059t. URL: https://www.broadinstitute.org/publications/broad129086. citeturn23search1turn23search5 | [S04] Experimental profiling of eight stereoisomeric inhibitors, combined with NMR and computational analysis, linked stereochemistry-dependent formation of an internal N-H···NR3 hydrogen bond to substantial differences in pKa, solubility, lipophilicity, and permeability. This directly supports stereochemical configuration as a meaningful 3D edit, pKa/ionization as a structurally tunable mechanism, and IMHB engineering as a distinct conformational/polarity mechanism. citeturn23search5 | abstract/figure examined | GMCT_012, GMCT_013, GMCT_015 | One stereoisomeric chemical system; used for structural/mechanistic rationale rather than to claim general directional effects across chemical space. |
| S05 | Abraham MH, et al. *An NMR method for quantitative assessment of intramolecular hydrogen bonding; application to physicochemical, environmental, and biochemical properties.* J Org Chem. 2014. DOI: 10.1021/jo502080p. citeturn13view7 | [S05] NMR measurements across 55 OH-containing and 60 NH-containing compounds quantitatively assessed intramolecular hydrogen bonding and related it to physicochemical behavior, providing experimental mechanistic support for treating internal hydrogen-bond propensity as an editable molecular feature distinct from nominal HBD/HBA counts. [S05] citeturn13view7 | abstract/figure examined | GMCT_015 | Mechanistic physicochemical study rather than a hit-to-lead analogue campaign; it supports the IMHB mechanism, not universal optimization benefit. |
| S06 | Schuetz DA, et al. *A structure-kinetic relationship study using matched molecular pair analysis.* RSC Med Chem. 2020;11:1285 ff. URL: https://pubs.rsc.org/md/article/11/11/1285/689931/A-structure-kinetic-relationship-study-using. citeturn15search25turn19search39 | [S06] This large-scale matched-pair study treats localized molecular changes—including functional-group replacement—and analyzes polarity-related consequences on binding kinetics. It supports local functional-group identity changes and accessible polar/H-bonding changes as experimentally interpretable single-point molecular edits. citeturn15search25turn19search39 | abstract/figure examined | GMCT_009, GMCT_011 | The measured endpoint is binding kinetics; support for hydrogen-bond-pattern editing is mechanistic and local, not a claim that donor or acceptor deletion generally improves potency or permeability. |
| S07 | Dubois MAJ, et al. *Investigating 3,3-diaryloxetanes as potential bioisosteres through matched molecular pair analysis.* RSC Med Chem. 2021;12:2045 ff. URL: https://pubs.rsc.org/md/article/12/12/2045/731910/Investigating-3-3-diaryloxetanes-as-potential. citeturn19search31 | [S07] Purpose-built drug-like matched pairs experimentally test 3,3-diaryloxetanes as replacements for established diaryl motifs, providing a concrete primary example of bioisosteric motif replacement evaluated through controlled structural pairs. [S07] citeturn19search31 | abstract/figure examined | GMCT_010 | Bounded to the oxetane replacement family; it is representative implementation evidence and does not by itself establish the full diversity of bioisosteric replacements. |
| S08 | Bergner A, et al. *Hit Expansion Approaches Using Multiple Similarity Methods and Cheminformatics Analysis.* 2013. citeturn1search10 | [S08] The reported medicinal-chemistry-oriented hit-expansion rule set explicitly includes expansion and contraction of ring assemblies while retaining R-group context, directly recognizing ring member count as an actionable structural degree of freedom. [S08] citeturn1search10 | abstract/figure examined | GMCT_001 | Computational hit-expansion evidence; it establishes the operation as a medicinal-chemistry design move but does not establish a universal biological or ADME consequence. |
| S09 | Jurczyk J, et al. *Photomediated ring contraction of saturated heterocycles.* Science. 2021. DOI: 10.1126/science.abi7183. URL: https://www.science.org/doi/10.1126/science.abi7183. citeturn17search31 | [S09] The primary study directly converts piperidines and related saturated heterocycles to smaller rings, supplying exact experimental evidence that ring contraction can be executed on drug-relevant cyclic frameworks. [S09] citeturn17search31 | abstract/figure examined | GMCT_001 | Primarily synthetic-access evidence; no claim is made that contraction itself improves a medicinal property. |
| S10 | Ueno R, et al. *Pyrrolidine synthesis via ring contraction of pyridines.* Nat Commun. 2025. DOI: 10.1038/s41467-025-57527-w. URL: https://www.nature.com/articles/s41467-025-57527-w. citeturn17search27 | [S10] Direct pyridine-to-pyrrolidine skeletal contraction supplies an additional experimentally demonstrated direction of ring-size editing in medicinally common N-heterocycle space. [S10] citeturn17search27 | abstract/figure examined | GMCT_001 | The transformation simultaneously changes saturation and ring size; it supports feasibility of the contraction operation, not an isolated medicinal-property effect of size alone. |
| S11 | Engelhardt H, et al. *Start Selective and Rigidify: The Discovery Path toward a Next Generation of EGFR Tyrosine Kinase Inhibitors.* 2019. URL: https://www.sciencedirect.com/org/science/article/pii/S1520480419002953. citeturn23search16 | [S11] The medicinal-chemistry series explicitly used macrocyclization to reduce ligand conformational entropy and improve the optimized binding profile, providing series-level evidence for intramolecular ring closure as a lead-optimization operation. [S11] citeturn23search16 | abstract/figure examined | GMCT_002 | Supports cyclization/macrocyclization in a specific optimization series; it does not support the reverse ring-opening operation, which was therefore not retained. |
| S12 | Dalke A, Hert J, Kramer C. *mmpdb: An Open-Source Matched Molecular Pair Platform for Large Multiproperty Data Sets.* J Chem Inf Model. 2018;58(5):902 ff. URL: https://pubs.acs.org/jcisd8/article/58/5/902/863738/mmpdb-An-Open-Source-Matched-Molecular-Pair. citeturn19search19 | [S12] The paper establishes a primary computational framework for systematically compiling medicinal-chemistry transformation rules from compound/property data and was used to validate the matched-pair search methodology, not to support a particular retained edit family. [S12] citeturn19search19 | abstract/figure examined | none | Methodological background only; no final strategy is credited to it. |
| S13 | Wirth M, Zoete V, Michielin O, Sauer WHB. *SwissBioisostere: a database of molecular replacements for ligand design.* Nucleic Acids Res. 2013;41:D1137-D1143. URL: https://pubmed.ncbi.nlm.nih.gov/23161688/. citeturn15search12turn16view0 | [S13] The original SwissBioisostere primary database study organizes experimentally observed molecular replacements for ligand design and provides direct data-driven precedent for bioisosteric replacement and pharmacophore-preserving scaffold/linker replacement. [S13] citeturn15search12turn16view0 | abstract/figure examined | GMCT_010, GMCT_014 | Older and smaller database generation than S01; retained as independent historical primary evidence for the same replacement principles rather than for new property-direction claims. |
| S14 | Zhang F, Sasmal HS, Rana D, Glorius F. *Switchable and Chemoselective Arene Hydrogenation for Late-Stage Saturation.* J Am Chem Soc. 2024;146:18682 ff. DOI: 10.1021/jacs.4c05883. URL: https://pubmed.ncbi.nlm.nih.gov/38934861/. citeturn23search23turn23search28 | [S14] Selective late-stage hydrogenation of benzene and pyridine rings in complex substrates provides direct experimental support for controlled aromatic→saturated ring editing and explicitly frames the operation as a route to increased sp3 character in drug-like structures. [S14] citeturn23search23turn23search28 | abstract/figure examined | GMCT_003 | Primarily transformation-feasibility evidence; statements that saturation will improve a drug property are treated as hypotheses rather than universal outcomes. |
| S15 | Alberga D, et al. *A Reinforcement Learning-Guided Genetic Algorithm … (ALCHIMIA).* J Chem Inf Model. 2026. DOI: 10.1021/acs.jcim.6c00397. URL: https://pubs.acs.org/doi/10.1021/acs.jcim.6c00397. citeturn18search1 | [S15] The abstract reports a vocabulary of 33 medicinal-chemistry-inspired molecular transformation operations and was used as an open-ended taxonomy check after the seed audit. [S15] citeturn18search1 | abstract/figure examined | none | The accessible abstract does not enumerate the operations at sufficient granularity to support any particular retained card, so it is not credited to a final strategy. |

## 3. Final machine-readable JSON strategy library

```json
{
  "target_property": "general_medicinal_chemistry_transformation",
  "library_name": "general_medicinal_chemistry_transformation_strategy_library",
  "library_version": "draft_v0.4",
  "description": "Compact literature-curated molecular transformation principles used in small-molecule medicinal chemistry during hit-to-lead and lead optimization.",
  "strategies": [
    {
      "strategy_id": "GMCT_001",
      "strategy_name": "Ring-size editing",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_rationale",
      "primary_edit_type": "ring_size",
      "required_motif": [
        "A nonessential or tunable carbocycle or heterocycle whose attachment relationships can be retained while changing member count."
      ],
      "edit_instruction": "Expand or contract the existing ring by changing its member count while retaining ring identity as a cyclic element and preserving the intended attachment relationships to the rest of the molecule.",
      "property_liability_or_mechanism": [
        "Use when ring strain, pocket occupancy, exit-vector spacing, or ring conformational preferences are plausible optimization variables; downstream potency or ADME effects are context-dependent."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core",
        "side_chain"
      ],
      "applicable_when": [
        "At least one adjacent ring size is synthetically accessible and the pharmacophore does not require the original ring perimeter exactly.",
        "The edit can be made without unintentionally changing the number or identity of key attachment points."
      ],
      "preserve_constraints": [
        "pharmacophoric substituent identities when possible",
        "attachment identities",
        "key stereochemistry outside the edited ring"
      ],
      "expected_directional_changes": [
        "alter_ring_size",
        "alter_ring_strain",
        "alter_molecular_shape",
        "alter_exit_vector_spacing"
      ],
      "tradeoff_watchlist": [
        "changed conformational ensemble",
        "loss of pocket complementarity",
        "new stereochemical complexity",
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
        "adjacent-ring-size expansion",
        "adjacent-ring-size contraction"
      ]
    },
    {
      "strategy_id": "GMCT_002",
      "strategy_name": "Ring closure by cyclization",
      "strategy_tier": "core",
      "evidence_basis": "series_level_transformation_evidence",
      "primary_edit_type": "cyclicity",
      "required_motif": [
        "Two atoms or substituent termini within one molecule that can be covalently connected without deleting an essential pharmacophoric feature."
      ],
      "edit_instruction": "Create one intramolecular bond between preselected termini to convert an acyclic or less-cyclic arrangement into a ring while preserving the pharmacophoric groups and intended connection order.",
      "property_liability_or_mechanism": [
        "May be used to preorganize a binding conformation and reduce conformational entropy; effects on potency, permeability, solubility, and metabolism remain series-dependent."
      ],
      "allowed_modification_scope": [
        "linker",
        "scaffold_core",
        "side_chain"
      ],
      "applicable_when": [
        "A plausible bound-like geometry places two connectable termini at a ring-closure distance.",
        "The added bond does not force essential groups into an incompatible geometry."
      ],
      "preserve_constraints": [
        "pharmacophoric groups",
        "attachment identities",
        "required relative orientation of binding vectors"
      ],
      "expected_directional_changes": [
        "increase_cyclicity",
        "decrease_rotatable_bonds",
        "alter_conformational_ensemble",
        "alter_molecular_shape"
      ],
      "tradeoff_watchlist": [
        "conformational overconstraint",
        "ring strain",
        "increased synthetic complexity",
        "loss of solubility or permeability in some series"
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "an acyclic inhibitor containing two tetherable side-chain termini",
          "to": "the corresponding macrocyclic analogue formed by a new intramolecular C-C or C-N bond"
        }
      ],
      "enumeration_variants": [
        "small-ring closure",
        "medium-ring closure",
        "macrocyclization"
      ]
    },
    {
      "strategy_id": "GMCT_003",
      "strategy_name": "Ring saturation and aromaticity editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "ring_saturation_state",
      "required_motif": [
        "An aromatic, partially saturated, or saturated ring for which the ring atom count and principal attachment pattern can be retained."
      ],
      "edit_instruction": "Change the degree of unsaturation of the ring while keeping its member count and principal substitution pattern as constant as practical.",
      "property_liability_or_mechanism": [
        "Used to alter aromaticity, Fsp3, shape, and conformational behavior; heteroarene saturation can additionally change hydrogen-bonding and ionization."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core",
        "side_chain"
      ],
      "applicable_when": [
        "The target interaction does not require the original aromatic pi system or exact saturated-ring conformation.",
        "Aromatic and saturated analogues can be compared without additional major substitutions."
      ],
      "preserve_constraints": [
        "ring member count",
        "principal attachment positions",
        "essential substituent identities"
      ],
      "expected_directional_changes": [
        "alter_saturation_state",
        "alter_aromaticity",
        "alter_Fsp3",
        "alter_molecular_shape",
        "alter_conformational_freedom"
      ],
      "tradeoff_watchlist": [
        "loss of aromatic stacking",
        "new stereocenters",
        "changed pKa for azaarenes",
        "changed metabolic oxidation pattern"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "phenyl substituent",
          "to": "cyclohexyl substituent"
        },
        {
          "from": "pyridyl substituent",
          "to": "piperidyl substituent"
        }
      ],
      "enumeration_variants": [
        "aromatic_to_partially_saturated",
        "aromatic_to_saturated",
        "saturated_to_more_unsaturated"
      ]
    },
    {
      "strategy_id": "GMCT_004",
      "strategy_name": "Ring-atom and heteroatom editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "ring_atom_identity",
      "required_motif": [
        "A ring in which one or more ring positions can tolerate atom-identity changes without changing the intended ring size or attachment topology."
      ],
      "edit_instruction": "Change the identity of one or more ring atoms, especially carbon/heteroatom patterning, while holding ring size, connectivity, and principal exit vectors fixed.",
      "property_liability_or_mechanism": [
        "May tune local electronics, hydrogen-bond acceptor pattern, dipole, lipophilicity, and ionization without requiring a scaffold-size change."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "The binding model or SAR permits heterocycle alternatives with the same ring topology.",
        "The modified ring can maintain required substitution positions and overall attachment geometry."
      ],
      "preserve_constraints": [
        "ring size",
        "ring connectivity",
        "principal exit vectors",
        "essential exocyclic pharmacophoric groups"
      ],
      "expected_directional_changes": [
        "alter_ring_heteroatom_pattern",
        "alter_local_electronics",
        "alter_hydrogen_bond_pattern",
        "alter_local_polarity",
        "alter_ionization_propensity"
      ],
      "tradeoff_watchlist": [
        "unexpected pKa shifts",
        "loss or gain of metal coordination",
        "changed tautomerism",
        "changed oxidative metabolism"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "phenyl ring",
          "to": "pyridyl ring by C-H to N substitution at one ring position"
        },
        {
          "from": "pyridyl ring",
          "to": "pyrimidinyl ring by an additional ring C-H to N substitution"
        }
      ],
      "enumeration_variants": [
        "single_aza_scan",
        "bounded_multi_aza_scan",
        "O_N_S ring-atom exchange when valence and topology permit"
      ]
    },
    {
      "strategy_id": "GMCT_005",
      "strategy_name": "Linker-length editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "linker_length",
      "required_motif": [
        "Two retained molecular fragments connected by a linker whose atom count is not itself an essential pharmacophore."
      ],
      "edit_instruction": "Increase or decrease the number of atoms in the linker while preserving the identities of the connected fragments and their attachment points.",
      "property_liability_or_mechanism": [
        "Used to scan pharmacophore separation, reach, and pocket fit; downstream activity and ADME effects are context-dependent."
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "The two connected fragments are independently worth preserving and uncertainty remains about their optimal separation.",
        "Homologation does not necessarily alter an essential linker functional group."
      ],
      "preserve_constraints": [
        "connected fragment identities",
        "linker attachment atoms",
        "key terminal pharmacophores"
      ],
      "expected_directional_changes": [
        "modulate_linker_length",
        "alter_pharmacophore_distance",
        "alter_rotatable_bond_count",
        "alter_conformational_ensemble"
      ],
      "tradeoff_watchlist": [
        "entropic penalty from longer linkers",
        "steric compression from shorter linkers",
        "changed metabolic flexibility",
        "loss of binding geometry"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A-CH2-CH2-B",
          "to": "A-CH2-CH2-CH2-B"
        }
      ],
      "enumeration_variants": [
        "one-atom homologation",
        "one-atom dehomologation",
        "bounded two-atom length scan"
      ]
    },
    {
      "strategy_id": "GMCT_006",
      "strategy_name": "Linker-composition editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "linker_atom_or_group_identity",
      "required_motif": [
        "Two retained fragments joined by a linker for which composition can change without changing the intended endpoint connectivity."
      ],
      "edit_instruction": "Replace atoms or compact functional units within the linker while keeping the same two endpoint attachments and approximately the same linker length unless length change is explicitly secondary.",
      "property_liability_or_mechanism": [
        "May alter local polarity, hydrogen bonding, lipophilicity, chemical stability, and metabolic susceptibility while retaining gross connectivity."
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "The linker is not required to present a unique covalent-reactive or catalytic motif.",
        "Alternative linker compositions can preserve the required endpoint connectivity."
      ],
      "preserve_constraints": [
        "two endpoint attachments",
        "connected fragment identities",
        "essential terminal pharmacophores"
      ],
      "expected_directional_changes": [
        "alter_linker_composition",
        "alter_local_polarity",
        "alter_hydrogen_bond_pattern",
        "alter_local_electronics"
      ],
      "tradeoff_watchlist": [
        "new donor or acceptor liabilities",
        "changed pKa",
        "linker cleavage or hydrolysis",
        "changed torsional preferences"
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
        "C_to_O replacement",
        "C_to_N replacement",
        "thioether_ether_methylene exchange when valence permits"
      ]
    },
    {
      "strategy_id": "GMCT_007",
      "strategy_name": "Linker geometry and rigidity editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "linker_geometry_and_conformational_freedom",
      "required_motif": [
        "A two-attachment linker containing a bond or short segment whose geometry or conformational freedom can be changed without altering endpoint identities."
      ],
      "edit_instruction": "Change linker bond order or local rigidity to alter endpoint geometry and conformational freedom while preserving linker endpoints and, as far as practical, linker length.",
      "property_liability_or_mechanism": [
        "Used to test preorganization, relative exit-vector orientation, and the cost of flexible binding conformations."
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "The endpoint fragments should be retained but their relative orientation or linker flexibility is uncertain.",
        "A rigidified analogue can preserve the intended pharmacophoric separation."
      ],
      "preserve_constraints": [
        "linker endpoints",
        "connected fragment identities",
        "essential pharmacophoric groups"
      ],
      "expected_directional_changes": [
        "alter_linker_geometry",
        "alter_conformational_freedom",
        "alter_rotatable_bond_count",
        "alter_exit_vector_orientation"
      ],
      "tradeoff_watchlist": [
        "overconstraint",
        "E/Z or atropisomer complexity",
        "loss of adaptable binding",
        "changed synthetic accessibility"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A-CH2-CH2-B",
          "to": "A-CH=CH-B"
        },
        {
          "from": "A-CH2-CH2-B",
          "to": "A-C≡C-B"
        }
      ],
      "enumeration_variants": [
        "single_bond_to_alkene",
        "single_bond_to_alkyne",
        "locally_rigid_two-attachment surrogate"
      ]
    },
    {
      "strategy_id": "GMCT_008",
      "strategy_name": "Substituent steric-occupancy editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "substituent_size_shape_and_branching",
      "required_motif": [
        "A noncore substitution site at which peripheral heavy-atom occupancy can be varied without changing the molecular scaffold or attachment position."
      ],
      "edit_instruction": "Add, delete, enlarge, shrink, or branch the substituent at one fixed attachment site to scan local steric occupancy while keeping the scaffold and substitution position constant.",
      "property_liability_or_mechanism": [
        "Used to probe pocket occupancy, steric clashes, hydrophobic contacts, and exposure of metabolic soft spots; downstream effects are series-specific."
      ],
      "allowed_modification_scope": [
        "non_core_substituent",
        "side_chain"
      ],
      "applicable_when": [
        "A defined substitution site is available and the core pharmacophore is retained.",
        "The principal question is local occupancy rather than substituent relocation or scaffold change."
      ],
      "preserve_constraints": [
        "scaffold identity",
        "substitution position",
        "key pharmacophoric groups outside the edited substituent"
      ],
      "expected_directional_changes": [
        "alter_local_steric_occupancy",
        "alter_substituent_volume",
        "alter_branching",
        "alter_heavy_atom_count"
      ],
      "tradeoff_watchlist": [
        "steric clash",
        "lipophilicity increase",
        "new metabolic pathways",
        "loss of ligand efficiency with unnecessary growth"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-H",
          "to": "Ar-CH3"
        },
        {
          "from": "Ar-CH3",
          "to": "Ar-CH(CH3)2"
        }
      ],
      "enumeration_variants": [
        "H_methyl_scan",
        "linear_homologation",
        "branching_scan",
        "substituent_deletion"
      ]
    },
    {
      "strategy_id": "GMCT_009",
      "strategy_name": "Functional-group interconversion",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "local_functional_group_identity",
      "required_motif": [
        "A localized functional group whose attachment position and surrounding molecular connectivity can be retained while its functional-group class changes."
      ],
      "edit_instruction": "Convert one local functional group into another at the same structural position while preserving the surrounding attachment topology and unrelated pharmacophoric elements.",
      "property_liability_or_mechanism": [
        "Used to alter reactivity, hydrogen-bonding, polarity, oxidation state, chemical stability, or metabolic handling when the original functional group is not uniquely required."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "linker",
        "non_core_substituent"
      ],
      "applicable_when": [
        "The edited group is locally replaceable and comparable analogues can retain the same surrounding skeleton.",
        "Changing functional-group class is an independent optimization question rather than a wholesale scaffold change."
      ],
      "preserve_constraints": [
        "attachment position",
        "surrounding carbon skeleton where practical",
        "unrelated pharmacophoric groups"
      ],
      "expected_directional_changes": [
        "alter_functional_group_identity",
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
          "from": "R-CH2OH",
          "to": "R-CHO"
        },
        {
          "from": "R-CO2Me",
          "to": "R-CONHMe"
        }
      ],
      "enumeration_variants": [
        "oxidation_state_interconversion",
        "ester_amide_interconversion",
        "alcohol_ether_carbonyl local series when connectivity permits"
      ]
    },
    {
      "strategy_id": "GMCT_010",
      "strategy_name": "Bioisosteric motif replacement",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "function_preserving_motif_identity",
      "required_motif": [
        "A bounded atom, functional group, side chain, linker, or compact ring motif with identifiable steric, electronic, or interaction roles that can be approximated by a surrogate."
      ],
      "edit_instruction": "Replace the bounded motif with a chemically distinct surrogate selected to preserve the interaction role or approximate geometry while allowing its local physicochemical profile to change.",
      "property_liability_or_mechanism": [
        "Used to seek retained recognition while modifying local electronics, polarity, lipophilicity, stability, metabolism, or intellectual-property space; successful outcomes are context-dependent."
      ],
      "allowed_modification_scope": [
        "non_core_substituent",
        "side_chain",
        "linker",
        "ring_system"
      ],
      "applicable_when": [
        "The key role of the source motif is sufficiently understood to define what should be preserved.",
        "Candidate surrogates can be attached through the same or closely analogous vectors."
      ],
      "preserve_constraints": [
        "essential pharmacophore role",
        "principal attachment vectors",
        "critical charge state when required"
      ],
      "expected_directional_changes": [
        "alter_motif_identity",
        "preserve_approximate_pharmacophore_geometry",
        "alter_local_electronics",
        "alter_local_polarity"
      ],
      "tradeoff_watchlist": [
        "false bioisosterism in the specific binding site",
        "changed tautomerism or pKa",
        "unexpected shape mismatch",
        "synthetic complexity"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "carboxylic acid",
          "to": "tetrazole attached through the corresponding carbon vector"
        },
        {
          "from": "diaryl ketone central carbonyl motif",
          "to": "3,3-diaryloxetane"
        }
      ],
      "enumeration_variants": [
        "classical_isostere",
        "nonclassical_isostere",
        "ring_or_linker_surrogate with preserved attachment vectors"
      ]
    },
    {
      "strategy_id": "GMCT_011",
      "strategy_name": "Hydrogen-bond donor/acceptor pattern editing",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_rationale",
      "primary_edit_type": "accessible_hydrogen_bond_pattern",
      "required_motif": [
        "A localized donor or acceptor whose presence, absence, or strength can be changed without making ionization-state tuning or intramolecular hydrogen bonding the primary edit."
      ],
      "edit_instruction": "Add, remove, or attenuate an exposed hydrogen-bond donor or acceptor at a defined site while preserving the surrounding scaffold and avoiding an independent pKa-targeting or intramolecular-hydrogen-bond design change.",
      "property_liability_or_mechanism": [
        "Used to test direct target hydrogen bonds, desolvation cost, exposed polarity, and permeability-sensitive polar contacts; effects on potency or permeability are not intrinsically directional."
      ],
      "allowed_modification_scope": [
        "non_core_substituent",
        "side_chain",
        "linker",
        "ring_system"
      ],
      "applicable_when": [
        "A specific donor or acceptor is uncertain or suspected to be nonproductive.",
        "The edit can isolate accessible hydrogen-bonding more cleanly than a large scaffold change."
      ],
      "preserve_constraints": [
        "scaffold connectivity",
        "attachment position",
        "formal charge where feasible",
        "unrelated pharmacophoric interactions"
      ],
      "expected_directional_changes": [
        "alter_hydrogen_bond_pattern",
        "alter_HBD_count",
        "alter_HBA_count",
        "alter_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "loss of target or water-network interaction",
        "changed tautomerism",
        "unintended pKa shift",
        "coupled steric change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "secondary amide N-H",
          "to": "N-methyl amide to remove the amide donor while retaining the carbonyl acceptor"
        }
      ],
      "enumeration_variants": [
        "donor_deletion",
        "acceptor_deletion",
        "donor_or_acceptor_attenuation"
      ]
    },
    {
      "strategy_id": "GMCT_012",
      "strategy_name": "Ionization and pKa editing",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_rationale",
      "primary_edit_type": "ionization_propensity",
      "required_motif": [
        "An ionizable center, latent ionizable center, or electronically coupled neighborhood whose acid/base equilibrium can be shifted by a localized structural edit."
      ],
      "edit_instruction": "Modify atom identity or local electronic substitution around the ionizable center to shift its pKa or create/remove practical ionization while preserving the intended pharmacophore geometry as far as possible.",
      "property_liability_or_mechanism": [
        "Used when charge-state distribution is implicated in solubility, permeability, target binding, tissue distribution, clearance, hERG, or related liabilities; downstream responses can oppose one another."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "ring_system",
        "non_core_substituent"
      ],
      "applicable_when": [
        "The relevant ionizable center and desired direction of pKa change are chemically interpretable.",
        "The edit can be localized without destroying an essential ionic interaction."
      ],
      "preserve_constraints": [
        "essential binding geometry",
        "required formal charge when indispensable",
        "unrelated pharmacophoric groups"
      ],
      "expected_directional_changes": [
        "alter_ionization_propensity",
        "shift_pKa",
        "alter_charge_state_distribution",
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
          "from": "piperidine tertiary amine",
          "to": "morpholine analogue with the same two principal substituent vectors"
        }
      ],
      "enumeration_variants": [
        "basicity_decrease",
        "basicity_increase",
        "acidity_shift",
        "neutralize_or_introduce ionizable center when pharmacophore permits"
      ]
    },
    {
      "strategy_id": "GMCT_013",
      "strategy_name": "Stereochemical configuration editing",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "stereochemical_configuration",
      "required_motif": [
        "One or more configurationally stable stereogenic elements whose constitution can be held fixed or nearly fixed."
      ],
      "edit_instruction": "Invert or enumerate stereochemical configuration while retaining molecular constitution and the identities of attached groups.",
      "property_liability_or_mechanism": [
        "Used to test three-dimensional target complementarity, selectivity, conformer populations, and stereochemistry-dependent physicochemical behavior."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "side_chain"
      ],
      "applicable_when": [
        "The stereoisomers are isolable or configurationally stable on the assay timescale.",
        "Constitutional changes are unnecessary to test the stereochemical question."
      ],
      "preserve_constraints": [
        "atom connectivity",
        "substituent identities",
        "formal charge",
        "unrelated stereocenters unless intentionally enumerated"
      ],
      "expected_directional_changes": [
        "alter_3D_arrangement",
        "alter_relative_substituent_orientation",
        "alter_conformer_populations"
      ],
      "tradeoff_watchlist": [
        "stereochemical instability",
        "different metabolism of stereoisomers",
        "synthetic separation burden",
        "large activity cliffs"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "(R)-configured analogue at one tetrahedral stereocenter",
          "to": "the corresponding (S)-configured analogue with identical constitution"
        },
        {
          "from": "cis-1,3-disubstituted ring",
          "to": "trans-1,3-disubstituted ring with the same substituents"
        }
      ],
      "enumeration_variants": [
        "R_S inversion",
        "cis_trans ring stereochemistry",
        "bounded multi-stereocenter enumeration"
      ]
    },
    {
      "strategy_id": "GMCT_014",
      "strategy_name": "Scaffold hopping and core-topology replacement",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "scaffold_core_identity_and_topology",
      "required_motif": [
        "A defined pharmacophore or set of substituent vectors that can be supported by more than one central core or scaffold topology."
      ],
      "edit_instruction": "Replace the central scaffold with a topologically or chemically distinct core while deliberately remapping and preserving the essential pharmacophore and principal exit vectors.",
      "property_liability_or_mechanism": [
        "Used to access new chemotypes, escape core-specific liabilities, alter shape or physicochemical properties, or explore intellectual-property space while attempting to retain target recognition."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "Key recognition features and their approximate three-dimensional arrangement are known well enough to remap onto another core.",
        "A large edit is justified by limitations of the incumbent scaffold or by the need for chemotype diversity."
      ],
      "preserve_constraints": [
        "essential pharmacophoric groups or interaction features",
        "relative exit-vector geometry within a defined tolerance",
        "required charge or metal-binding motif when indispensable"
      ],
      "expected_directional_changes": [
        "alter_core_topology",
        "alter_scaffold_identity",
        "alter_molecular_shape",
        "alter_exit_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "loss of potency from imperfect pharmacophore mapping",
        "new selectivity profile",
        "large ADME shift",
        "synthetic redevelopment"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "a fused bicyclic core bearing two fixed pharmacophoric side chains",
          "to": "a monocyclic heteroaromatic core that repositions the same two side chains to approximate their original three-dimensional vectors"
        }
      ],
      "enumeration_variants": [
        "ring_scaffold_hop",
        "heterocycle_scaffold_hop",
        "topology-changing core replacement"
      ]
    },
    {
      "strategy_id": "GMCT_015",
      "strategy_name": "Intramolecular-hydrogen-bond engineering",
      "strategy_tier": "special_case",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "intramolecular_hydrogen_bond_propensity",
      "required_motif": [
        "A donor-acceptor pair whose relative geometry can be changed so that an intramolecular hydrogen bond can be formed, strengthened, weakened, or disrupted."
      ],
      "edit_instruction": "Change the spatial relationship or local chemistry of an internal donor-acceptor pair to modulate intramolecular hydrogen-bond formation while keeping the intended external pharmacophore as intact as possible.",
      "property_liability_or_mechanism": [
        "May alter conformational preorganization, exposed polarity, apparent lipophilicity, pKa, solubility, and membrane permeability; the direction and net benefit are strongly context-dependent."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "linker",
        "scaffold_core",
        "ring_system"
      ],
      "applicable_when": [
        "A plausible intramolecular donor-acceptor geometry exists and can be assessed experimentally or structurally.",
        "Balancing exposed polarity and conformation is a specific design hypothesis rather than a generic polarity goal."
      ],
      "preserve_constraints": [
        "external target-facing pharmacophore",
        "essential formal charge where required",
        "key intermolecular hydrogen bonds that must remain available"
      ],
      "expected_directional_changes": [
        "alter_intramolecular_hydrogen_bond_propensity",
        "alter_exposed_polarity",
        "alter_conformer_population",
        "alter_effective_hydrogen_bonding_to_solvent"
      ],
      "tradeoff_watchlist": [
        "reduced aqueous solubility",
        "masking a required intermolecular hydrogen bond",
        "pKa shifts",
        "conformation-specific effects that do not transfer across series"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "a stereoisomeric amino-amide arrangement that does not favor an internal N-H···N contact",
          "to": "the corresponding stereoisomer that places the donor and tertiary amine acceptor in a favorable intramolecular-hydrogen-bond geometry"
        }
      ],
      "enumeration_variants": [
        "create_IMHB",
        "disrupt_IMHB",
        "tune_IMHB geometry or donor-acceptor strength"
      ]
    }
  ]
}
```