## 1. Compact research and strategy audit

search_scope: precision_mode; conventional small-molecule hit-to-lead/lead-optimization transformations spanning ring size/topology/saturation/heteroatom identity, linkers, substituents, functional groups, bioisosteres, hydrogen bonding, ionization, conformational control, scaffold replacement, simplification, intramolecular hydrogen bonding, and macrocyclization; source types prioritized peer-reviewed medicinal-chemistry studies, matched-pair/statistical analyses, experimental/review literature, and medicinal-chemistry perspectives.

sources: sources_identified=not prospectively tracked; sources_screened=not prospectively tracked; sources_examined=not prospectively tracked; sources_included=19; sources_used_directly=19; full_text_examined=0

discovery: open_discovery_completed=yes, seeded_gap_audit_completed=yes, open_ended_expansion_completed=yes

coverage_audit: areas_accounted=12/12, registered_seed_operations=21, registered_discovered_operations=12, all_gap_searches_completed=yes

retained: total_strategies=21; strategies_by_tier={core:16, exploratory:4, special_case:1}; strategies_by_evidence_basis={matched_molecular_pair_statistical_evidence:2, cross_series_medicinal_chemistry_evidence:0, series_level_transformation_evidence:1, structural_rationale:0, medicinal_chemistry_review_precedent:17, mechanistic_rationale:1}

disposition: operations_examined=33, retained_as_strategy=21, represented_as_implementation_of=0, merged_into=7, excluded_too_narrow_or_series_specific=0, excluded_too_vague=2, excluded_out_of_scope=2, excluded_evidence_unverified=1

compression: operations_mapped_to_final_strategies=21, final_strategy_count=21, multiple_operations_may_share_strategy=yes

final_expansion_new_strategies: 0

source_reconciliation: evidence_table_rows=19, supported_strategy_id_union_count=21, final_strategy_count=21, unsupported_final_strategy_ids=[], unknown_supported_strategy_ids=[]

evidence_coverage: grouped_strategies_with_full_text_scope_support=0/0, mapped_operations_with_qualifying_evidence=21/21, unsupported_mapped_operation_ids=[], contradictory_source_support_rows=[]

source_exclusion_audit: blocked_sources=0; overlaps_detected=0; blocked_sources_used=0

untracked_screening: broad result-level discovery and preliminary screening before the frozen evidence set were not prospectively counted; no search-volume counts were reconstructed retrospectively

search_limitations: publisher anti-bot/paywall restrictions limited directly examinable material largely to abstracts, indexed figures, and accessible article excerpts; therefore no final strategy combines more than one nonduplicate registered operation, and stereochemical-state editing was conservatively excluded_evidence_unverified rather than supported beyond the directly examined evidence.

| operation_id | discovered_operation | disposition | final_ref |
| ------------ | -------------------- | ----------- | --------- |
| GMCT-SEED-01.01 | Ring-size homologation by ring expansion or contraction | retained_as_strategy | GMCT_001 |
| GMCT-SEED-02.01 | Ring fusion and annulation | retained_as_strategy | GMCT_002 |
| GMCT-SEED-02.02 | Ring closure/opening as a bidirectional cyclization axis | retained_as_strategy | GMCT_003 |
| GMCT-SEED-03.01 | Ring saturation/aromaticity-state editing | retained_as_strategy | GMCT_004 |
| GMCT-SEED-04.01 | Ring-atom identity and heteroatom editing, including aza scans | retained_as_strategy | GMCT_005 |
| GMCT-SEED-05.01 | Linker length homologation/contraction | retained_as_strategy | GMCT_006 |
| GMCT-SEED-05.02 | Linker atom/composition replacement | retained_as_strategy | GMCT_007 |
| GMCT-SEED-05.03 | Linker bond-order, hybridization, and geometry editing | retained_as_strategy | GMCT_008 |
| GMCT-SEED-05.04 | Linker rigidification/flexibilization | retained_as_strategy | GMCT_009 |
| GMCT-SEED-06.01 | Substituent steric-envelope editing: size, shape, and branching | retained_as_strategy | GMCT_010 |
| GMCT-SEED-06.02 | Substituent addition/deletion at a fixed site | retained_as_strategy | GMCT_011 |
| GMCT-SEED-06.03 | Substituent repositioning and positional analogue scanning | retained_as_strategy | GMCT_012 |
| GMCT-SEED-07.01 | Local functional-group interconversion without assumed functional equivalence | retained_as_strategy | GMCT_013 |
| GMCT-SEED-08.01 | Classical/nonclassical bioisosteric replacement | retained_as_strategy | GMCT_014 |
| GMCT-SEED-09.01 | Hydrogen-bond donor/acceptor pattern editing | retained_as_strategy | GMCT_015 |
| GMCT-SEED-09.02 | Generic local-polarity tuning independent of a specified structural edit | excluded_too_vague | Polarity is an outcome descriptor; concrete implementations are captured by H-bond, pKa, FGI, ring-atom, linker-composition, or IMHB strategies |
| GMCT-SEED-09.03 | Ionization and pKa tuning | retained_as_strategy | GMCT_016 |
| GMCT-SEED-10.01 | Stereochemical-state inversion/enumeration | excluded_evidence_unverified | No qualifying directly examined source was retrieved at the required operation granularity |
| GMCT-SEED-10.02 | Conformational restriction and preorganization | retained_as_strategy | GMCT_017 |
| GMCT-SEED-11.01 | Scaffold hopping, including topology-changing core replacement | retained_as_strategy | GMCT_018 |
| GMCT-SEED-12.01 | Molecular simplification by removal/collapse of nonessential structure | retained_as_strategy | GMCT_019 |
| GMCT-DISC-001 | Intramolecular hydrogen-bond engineering | retained_as_strategy | GMCT_020 |
| GMCT-DISC-002 | Single-atom skeletal insertion/deletion used to change ring size | merged_into | GMCT-SEED-01.01 |
| GMCT-DISC-003 | Single-atom skeletal substitution such as N↔C ring editing | merged_into | GMCT-SEED-04.01 |
| GMCT-DISC-004 | H→D isotopic bioisosteric replacement | merged_into | GMCT-SEED-08.01 |
| GMCT-DISC-005 | Carbon↔silicon bioisosteric replacement | merged_into | GMCT-SEED-08.01 |
| GMCT-DISC-006 | Positional fluorine/halogen walking | merged_into | GMCT-SEED-06.03 |
| GMCT-DISC-007 | N-methylation or analogous donor masking | merged_into | GMCT-SEED-09.01 |
| GMCT-DISC-008 | Stereoelectronic conformational biasing used as a torsional constraint | merged_into | GMCT-SEED-10.02 |
| GMCT-DISC-009 | Macrocyclization as large-ring conformational organization | retained_as_strategy | GMCT_021 |
| GMCT-DISC-010 | Molecular chameleonicity as a standalone transformation | excluded_too_vague | Chameleonicity is a behavior/descriptor; actionable structural mechanisms are represented by IMHB and conformational strategies |
| GMCT-DISC-011 | Delivery-only prodrug masking that regenerates unchanged parent | excluded_out_of_scope | Delivery-only prodrug operation excluded by scope |
| GMCT-DISC-012 | Salt, polymorph, crystal-form, or particle-size optimization without covalent structural change | excluded_out_of_scope | No medicinal-chemistry molecular transformation |

## 2. Compact evidence

| source_id | citation | evidence_and_supported_principle | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | -------------------------------- | ------------ | ---------------------- | ---------- |
| [S01] | Bauer MR et al. “Put a ring on it: application of small aliphatic rings in medicinal chemistry.” *RSC Med Chem.* 2021. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC8083977/ citeturn23search8 | Reviews medicinal-chemistry uses of small aliphatic rings and explicitly includes ring-contraction examples, supporting ring-size editing as an established medicinal-chemistry design axis. | abstract/figure examined | GMCT_001 | Review/examples establish the operation family, not a universal favorable direction for potency or ADME. |
| [S02] | Clarke AK, Unsworth WP. “A happy medium: the synthesis of medicinally important medium-sized rings via ring expansion.” *Chem Sci.* 2020;11:2876–2881. DOI: 10.1039/D0SC00568A; URL: https://doi.org/10.1039/D0SC00568A citeturn23search6 | Identifies ring expansion as a route to medicinally relevant medium-sized rings, providing complementary support for the expansion side of ring-size modulation. | abstract/figure examined | GMCT_001 | Primarily a synthetic-access review; it supports feasibility and recognized medicinal relevance, not general optimization outcomes. |
| [S03] | Tang et al. “Harnessing the cyclization strategy for new drug discovery.” 2022. citeturn3search1 | Recognizes cyclization as a medicinal-chemistry strategy for conformational organization and surveys ring-forming implementations; supports bounded ring annulation/closure concepts and the distinct large-ring macrocyclization operation. | abstract/figure examined | GMCT_002, GMCT_003, GMCT_021 | Cyclization is heterogeneous; the source does not imply that every closure, annulation, or macrocycle improves affinity or disposition. |
| [S04] | Lovering F, Bikker J, Humblet C. “Escape from Flatland: Increasing Saturation as an Approach to Improving Clinical Success.” *J Med Chem.* 2009;52:6752–6756. DOI: 10.1021/jm901241e; URL: https://doi.org/10.1021/jm901241e citeturn1search1 | Establishes saturation/Fsp3 and three-dimensionality as medicinal-chemistry design variables; directly supports treating aromaticity/saturation state as an editable structural axis. | abstract/figure examined | GMCT_004 | Dataset-level associations do not establish that saturation of an individual ring will improve a particular downstream property. |
| [S05] | Ertl P. “Ring systems in medicinal chemistry: A cheminformatics analysis.” 2025. citeturn23search0 | Shows that ring systems govern molecular shape and substituent placement and that heterocycles provide distinct interaction patterns; supports ring fusion/topology exploration and ring-atom/heteroatom identity editing as meaningful ring-design variables. | abstract/figure examined | GMCT_002, GMCT_005 | Cheminformatics/review-level evidence does not predict the activity direction of a specific annulation or heteroatom swap. |
| [S06] | Sun H, Tawa G, Wallqvist A. “Classification of scaffold-hopping approaches.” *Drug Discov Today.* 2012;17:310–324. DOI: 10.1016/j.drudis.2011.10.024; URL: https://doi.org/10.1016/j.drudis.2011.10.024 citeturn18search1 | Explicitly classifies heterocycle replacement, ring opening/closure, and higher-order topology changes as scaffold-hopping operations, supporting those bounded transformation families. | abstract/figure examined | GMCT_003, GMCT_005, GMCT_018 | Classification establishes recognized design approaches but not universal preservation of activity after any particular hop. |
| [S07] | Wu et al. “Applications of ‘linkers’ in fragment-based drug design.” *Bioorg Chem.* 2022;127:105921. DOI: 10.1016/j.bioorg.2022.105921; URL: https://doi.org/10.1016/j.bioorg.2022.105921 citeturn12search22 | Reviews linker length, chemical composition, chain/ring character, and conformational organization as separate linker-design considerations, supporting the four retained linker axes. | abstract/figure examined | GMCT_006, GMCT_007, GMCT_008, GMCT_009 | Evidence is FBDD-focused; it supports the structural edit axes, not universal property consequences across all small-molecule programs. |
| [S08] | Hajduk PJ, Sauer DR. “Statistical analysis of the effects of common chemical substituents on ligand potency.” *J Med Chem.* 2008;51:553–564. DOI: 10.1021/jm070838y; URL: https://doi.org/10.1021/jm070838y citeturn25search6 | Large comparative analysis of common substituent changes supports systematic local substituent-size/shape exploration and matched addition/deletion as recurring medicinal-chemistry operations. | abstract/figure examined | GMCT_010, GMCT_011 | Aggregate substituent statistics are strongly chemical-context dependent and should not be interpreted as deterministic potency rules. |
| [S09] | Schönherr H, Cernak T. “Profound Methyl Effects in Drug Discovery and a Call for New C–H Methylation Reactions.” *Angew Chem Int Ed.* 2013;52:12256–12267. DOI: 10.1002/anie.201303207; URL: https://doi.org/10.1002/anie.201303207 citeturn14search40 | Reviews the medicinal-chemistry consequences of H→Me substitution and large activity changes from small occupancy edits, providing a concrete bounded implementation of substituent steric-envelope and addition/deletion strategies. | abstract/figure examined | GMCT_010, GMCT_011 | Methyl effects are unusually context-sensitive and do not establish a generally favorable direction for larger or branched substituents. |
| [S10] | Pennington LD, Aquila BM, Choi Y, Valiulin RA, Muegge I. “Positional Analogue Scanning: An Effective Strategy for Multiparameter Optimization in Drug Design.” *J Med Chem.* 2020;63:8956–8976. DOI: 10.1021/acs.jmedchem.9b02092; URL: https://doi.org/10.1021/acs.jmedchem.9b02092 citeturn25search0turn25search16 | Explicitly recognizes positional analogue scanning as a multiparameter lead-optimization strategy, including systematic relocation of small substituents/atom edits around a retained scaffold. | abstract/figure examined | GMCT_012 | A perspective synthesizing examples; individual positional walks can show discontinuous, series-specific SAR. |
| [S11] | Griffen E, Leach AG, Robb GR, Warner DJ. “Matched Molecular Pairs as a Medicinal Chemistry Tool.” *J Med Chem.* 2011;54:7739–7750. DOI: 10.1021/jm200452d; URL: https://doi.org/10.1021/jm200452d citeturn8search0 | Establishes local molecular transformations and matched replacements as an interpretable medicinal-chemistry framework; representative functional-group and donor/acceptor-changing edits support treating FGI and H-bond-pattern editing as actionable local axes. | abstract/figure examined | GMCT_013, GMCT_015 | MMP effects depend on chemical context; the paper does not justify a universal direction for polarity, activity, or ADME after a given replacement. |
| [S12] | Meanwell NA. “The Influence of Bioisosteres in Drug Design: Tactical Applications to Address Developability Problems.” 2014. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC7416817/ citeturn18search0turn16search2 | Reviews atom-, group-, and higher-order bioisosteric substitutions used to preserve key pharmacophoric function while changing secondary molecular properties; also provides representative donor/acceptor-changing and functional-group replacements. | abstract/figure examined | GMCT_013, GMCT_014, GMCT_015 | Bioisosteric similarity is functional and context-dependent; nominal isosteres can differ substantially in geometry, solvation, pKa, and binding. |
| [S13] | Manallack DT. “The acid-base profile of a contemporary set of drugs: implications for drug discovery.” *SAR QSAR Environ Res.* 2009;20:611–655. DOI: 10.1080/10629360903438313; URL: https://doi.org/10.1080/10629360903438313 citeturn7search1 | Establishes pKa/acid-base state as a key physicochemical variable affecting drug behavior and provides mechanistic support for deliberate structural tuning of ionization. | abstract/figure examined | GMCT_016 | Primarily supports the importance and mechanism of ionization rather than a statistically general property outcome for any particular pKa-changing edit. |
| [S14] | de Sena M. Pinheiro P, Rodrigues DA, do Couto Maia R, Thota S, Fraga CAM. “The Use of Conformational Restriction in Medicinal Chemistry.” *Curr Top Med Chem.* 2019;19:1712–1733. DOI: 10.2174/1568026619666190712205025; URL: https://doi.org/10.2174/1568026619666190712205025 citeturn25search1turn25search21 | Explicitly reviews conformational restriction in hit/lead optimization across medicinal-chemistry programs, supporting restriction/preorganization as a standalone structural design principle. | abstract/figure examined | GMCT_017 | Conformational restriction is beneficial only when the imposed ensemble overlaps productive binding conformations; the source does not support universal potency improvement. |
| [S15] | Caron G, Kihlberg J, Ermondi G. “Intramolecular hydrogen bonding: An opportunity for improved design in medicinal chemistry.” *Med Res Rev.* 2019;39:1707–1729. DOI: 10.1002/med.21562; URL: https://doi.org/10.1002/med.21562 citeturn6search3 | Reviews IMHB classification, design tactics, and medicinal-chemistry consequences, directly supporting deliberate creation/disruption of IMHB as a distinct design operation rather than generic polarity editing. | abstract/figure examined | GMCT_020 | IMHB formation is environment-, protonation-, and geometry-dependent; downstream permeability, solubility, or potency effects are not unidirectional. |
| [S16] | Kuhn B, Mohr P, Stahl M. “Intramolecular Hydrogen Bonding in Medicinal Chemistry.” *J Med Chem.* 2010;53:2601–2611. DOI: 10.1021/jm100087s; URL: https://doi.org/10.1021/jm100087s citeturn6search0 | Independent medicinal-chemistry review precedent for analyzing and engineering IMHBs as determinants of conformation and effective polarity. | abstract/figure examined | GMCT_020 | Mechanistic and example-based support; formation and benefit of a proposed IMHB require experimental validation in the relevant environment. |
| [S17] | Morizzo et al. “Scouting human A3 adenosine receptor antagonist binding…” 2007. URL: https://pubmed.ncbi.nlm.nih.gov/18047262/ citeturn26search22 | The examined primary-series abstract explicitly describes molecular simplification as a drug-design strategy for shortening/simplifying a lead while retaining or enhancing biological activity, supporting the directional simplification principle. | abstract/figure examined | GMCT_019 | One target/series cannot establish general property benefits; it supports the transformation strategy at series level only. |
| [S18] | Ritchie TJ, Macdonald SJF et al. “The impact of aromatic ring count on compound developability: further insights by examining carbo- and hetero-aromatic and -aliphatic ring types.” *Drug Discov Today.* 2011. URL: https://pubmed.ncbi.nlm.nih.gov/21129497/ citeturn26search3 | Large compound-level analysis provides complementary context that aromatic versus aliphatic ring character is associated with different developability distributions, reinforcing aromaticity/saturation as a meaningful design variable. | abstract/figure examined | GMCT_004 | Ring-count associations are not matched transformations and therefore do not establish the outcome of hydrogenating or aromatizing a specific ring. |
| [S19] | Langdon SR, Ertl P, Brown N. “Bioisosteric Replacement and Scaffold Hopping in Lead Generation and Optimization.” *Mol Inform.* 2010. DOI: 10.1002/minf.201000019; URL: https://doi.org/10.1002/minf.201000019 citeturn14search3turn14search7 | Treats bioisosteric replacement and scaffold hopping as related but distinguishable lead-optimization tactics, supporting local function-preserving replacements and larger topology/core changes as separate decision axes. | abstract/figure examined | GMCT_014, GMCT_018 | Review-level precedent does not imply that preservation of nominal pharmacophoric features guarantees preservation of binding mode or activity. |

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
      "strategy_name": "Ring-size modulation",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "ring_size_editing",
      "required_motif": [
        "A nonaromatic or heterocyclic ring whose attachment pattern can tolerate a one- or few-atom size change."
      ],
      "edit_instruction": "Vary ring size by homologous expansion or contraction while retaining the same ring attachment identities and, where practical, the same pharmacophoric substituents and relative connectivity.",
      "property_liability_or_mechanism": [
        "Ring size may be used to test cavity occupancy, substituent spacing, ring strain, and conformational preference; downstream potency and ADME effects are series-dependent."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "Neighboring ring sizes are synthetically accessible and the binding hypothesis does not require the original ring geometry exactly."
      ],
      "preserve_constraints": [
        "Keep key substituent identities and attachment order fixed; avoid simultaneous heteroatom or saturation changes when isolating ring-size effects."
      ],
      "expected_directional_changes": [
        "alter_ring_size",
        "alter_exit_vector_geometry",
        "alter_conformational_space",
        "alter_ring_strain"
      ],
      "tradeoff_watchlist": [
        "Changed exit vectors can disrupt binding; altered strain or conformer populations can reduce stability or potency."
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "N-substituted piperidine analogue",
          "to": "corresponding N-substituted azepane analogue"
        }
      ],
      "enumeration_variants": [
        "single-atom ring expansion",
        "single-atom ring contraction",
        "bounded 4- to 7-membered ring homolog scan"
      ]
    },
    {
      "strategy_id": "GMCT_002",
      "strategy_name": "Ring fusion and annulation",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "ring_fusion_annulation",
      "required_motif": [
        "A ring or ring-adjacent segment with two positions that can be joined to an added ring without deleting essential pharmacophoric atoms."
      ],
      "edit_instruction": "Add a fused or annulated ring across a defined pair of atoms to reorganize local shape and constrain geometry while preserving the original key attachment relationships.",
      "property_liability_or_mechanism": [
        "Annulation can be used to test preorganization, steric occupancy, and alternative three-dimensional shape."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "A more constrained local topology is compatible with the binding model and added ring atoms can be accommodated."
      ],
      "preserve_constraints": [
        "Preserve key pharmacophoric atoms, fusion endpoints, and essential substituent exit vectors; do not simultaneously change unrelated functional groups."
      ],
      "expected_directional_changes": [
        "increase_ring_connectivity",
        "increase_local_rigidity",
        "alter_molecular_shape",
        "alter_exit_vector_geometry"
      ],
      "tradeoff_watchlist": [
        "Added bulk can create clashes; fusion can overconstrain the bioactive conformation and increase synthetic complexity."
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "monocyclic cyclohexyl core bearing two adjacent substituent vectors",
          "to": "decalin-like fused bicyclic core retaining those substituent vectors"
        }
      ],
      "enumeration_variants": [
        "five-membered annulation",
        "six-membered annulation",
        "carbocyclic or heterocyclic fusion"
      ]
    },
    {
      "strategy_id": "GMCT_003",
      "strategy_name": "Ring closure and opening",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "ring_closure_opening",
      "required_motif": [
        "Acyclic or cyclic atoms connected through a path that can be closed into, or opened from, a ring without destroying essential pharmacophoric groups."
      ],
      "edit_instruction": "Interconvert an open segment and its cyclic counterpart by creating or cleaving one ring-defining bond while preserving the identities and order of the key pharmacophoric atoms.",
      "property_liability_or_mechanism": [
        "Cyclization or ring opening can probe whether a constrained versus more flexible topology better presents the pharmacophore."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "linker",
        "scaffold_core"
      ],
      "applicable_when": [
        "A plausible closure geometry exists or a ring bond can be opened without disconnecting required pharmacophoric elements."
      ],
      "preserve_constraints": [
        "Preserve key endpoint atoms and pharmacophore identities; keep other ring-system edits fixed when testing closure versus opening."
      ],
      "expected_directional_changes": [
        "alter_ring_connectivity",
        "alter_rotatable_bonds",
        "alter_conformational_space",
        "alter_molecular_shape"
      ],
      "tradeoff_watchlist": [
        "Closure may introduce strain or inaccessible stereochemistry; opening may increase conformational entropy and metabolic exposure."
      ],
      "risk_level": "high",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "ortho-substituted aryl-ethylamine chain",
          "to": "corresponding tetrahydroisoquinoline ring-closed analogue"
        }
      ],
      "enumeration_variants": [
        "five- to seven-membered closures",
        "reverse ring opening of a nonessential ring bond"
      ]
    },
    {
      "strategy_id": "GMCT_004",
      "strategy_name": "Ring saturation and aromaticity-state editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "ring_saturation_aromaticity_editing",
      "required_motif": [
        "An aromatic, partially unsaturated, or saturated ring whose atom count and attachment positions can be retained while bond saturation is changed."
      ],
      "edit_instruction": "Change the saturation/aromaticity state of a ring while holding ring size, principal attachment positions, and heteroatom identities constant as far as chemically possible.",
      "property_liability_or_mechanism": [
        "This edit directly changes aromaticity, hybridization, planarity, and Fsp3; reported downstream effects on developability are statistical or context-dependent rather than guaranteed."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "The target pocket can plausibly tolerate the resulting change in planarity and three-dimensional shape."
      ],
      "preserve_constraints": [
        "Preserve ring atom identities, ring size, and key attachment positions; avoid adding independent substituent changes."
      ],
      "expected_directional_changes": [
        "alter_saturation_state",
        "alter_aromaticity",
        "alter_Fsp3",
        "alter_molecular_shape",
        "alter_planarity"
      ],
      "tradeoff_watchlist": [
        "Loss of aromatic interactions or gain of new stereocenters can reduce potency; saturated analogues may introduce conformational multiplicity."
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
        "partial hydrogenation",
        "full saturation",
        "aromatization or dearomatization at fixed ring size"
      ]
    },
    {
      "strategy_id": "GMCT_005",
      "strategy_name": "Ring-atom and heteroatom identity editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "ring_atom_identity_editing",
      "required_motif": [
        "A carbocycle or heterocycle with at least one nonattachment ring position whose atom identity can be changed without altering ring size or topology."
      ],
      "edit_instruction": "Exchange a ring atom or heteroatom identity while preserving ring size, connectivity, and principal exit vectors; use systematic aza/heteroatom scans when appropriate.",
      "property_liability_or_mechanism": [
        "Ring-atom replacement can directly alter hydrogen-bonding, local electronics, polarity, aromatic electron distribution, and sometimes ionization."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "The changed atom does not remove an indispensable covalent attachment and the new valence/aromaticity pattern is chemically valid."
      ],
      "preserve_constraints": [
        "Preserve ring size, topology, attachment positions, and unrelated substituents; preserve essential hydrogen-bonding atoms unless they are the feature under test."
      ],
      "expected_directional_changes": [
        "alter_ring_heteroatom_pattern",
        "alter_hydrogen_bond_pattern",
        "alter_local_polarity",
        "alter_local_electronics"
      ],
      "tradeoff_watchlist": [
        "New heteroatoms can create unfavorable desolvation or off-target interactions; aromaticity and pKa may shift unexpectedly."
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "phenyl CH at one nonattachment position",
          "to": "pyridyl N at the corresponding position"
        }
      ],
      "enumeration_variants": [
        "CH-to-N aza scan",
        "N/O/S exchange in a bounded heterocycle family",
        "carbon-to-heteroatom ring scan"
      ]
    },
    {
      "strategy_id": "GMCT_006",
      "strategy_name": "Linker-length modulation",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "linker_length_editing",
      "required_motif": [
        "Two retained molecular fragments connected by a linker whose path length can be changed without changing fragment identities."
      ],
      "edit_instruction": "Lengthen or shorten the linker by a small number of atoms while keeping linker chemistry and endpoint attachment identities otherwise as constant as possible.",
      "property_liability_or_mechanism": [
        "Linker length directly changes interfragment distance and the accessible relative orientations of connected pharmacophores."
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "The binding hypothesis tolerates exploration of endpoint spacing and a homologous linker series is synthetically accessible."
      ],
      "preserve_constraints": [
        "Preserve both endpoint fragments, attachment atoms, and linker functional class while isolating path-length effects."
      ],
      "expected_directional_changes": [
        "modulate_linker_length",
        "alter_interfragment_distance",
        "alter_conformational_space"
      ],
      "tradeoff_watchlist": [
        "Longer linkers can add entropy and metabolic soft spots; shorter linkers can impose strain or prevent simultaneous contacts."
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CH2-Ar",
          "to": "Ar-CH2-CH2-Ar"
        }
      ],
      "enumeration_variants": [
        "plus or minus one methylene",
        "plus or minus two atoms within a short homologous series"
      ]
    },
    {
      "strategy_id": "GMCT_007",
      "strategy_name": "Linker-composition editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "linker_composition_editing",
      "required_motif": [
        "Two retained fragments connected by a linker for which one or more linker atoms can be replaced without intentionally changing endpoint identities."
      ],
      "edit_instruction": "Change linker atom composition or functional class while approximately preserving linker path length and endpoint connectivity.",
      "property_liability_or_mechanism": [
        "Linker composition can directly alter hydrogen-bonding, local polarity, electronics, chemical stability, and sometimes ionization."
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "Alternative linker atom types can maintain the required span and valence while testing a local physicochemical or interaction hypothesis."
      ],
      "preserve_constraints": [
        "Preserve endpoint fragments and attachment identities; keep path length and gross geometry as close as practical when isolating composition."
      ],
      "expected_directional_changes": [
        "alter_linker_composition",
        "alter_local_polarity",
        "alter_hydrogen_bond_pattern",
        "alter_local_electronics"
      ],
      "tradeoff_watchlist": [
        "Composition changes can introduce new liabilities such as hydrolysis, oxidation, or unintended donor/acceptor interactions."
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CH2-CH2-Ar",
          "to": "Ar-O-CH2-Ar"
        }
      ],
      "enumeration_variants": [
        "carbon-to-oxygen linker atom replacement",
        "carbon-to-nitrogen replacement",
        "bounded carbonyl-containing linker interconversions"
      ]
    },
    {
      "strategy_id": "GMCT_008",
      "strategy_name": "Linker bond-geometry editing",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "linker_geometry_editing",
      "required_motif": [
        "A linker containing a bond or atom sequence whose hybridization or geometric state can be changed while retaining the same connected fragments."
      ],
      "edit_instruction": "Alter linker bond order, hybridization, or geometric configuration to change the relative direction and spacing of the attached fragments without changing their identities.",
      "property_liability_or_mechanism": [
        "This edit directly changes linker geometry, preferred exit vectors, and often the conformational ensemble."
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A defined alternative geometry is synthetically accessible and the target interaction model suggests sensitivity to vector direction or distance."
      ],
      "preserve_constraints": [
        "Preserve endpoint fragments, attachment atoms, and linker atom count where feasible; avoid simultaneous linker-length changes."
      ],
      "expected_directional_changes": [
        "alter_linker_geometry",
        "alter_attachment_vectors",
        "alter_interfragment_distance",
        "alter_conformational_space"
      ],
      "tradeoff_watchlist": [
        "Geometry changes may overconstrain the ligand or create photo/chemical isomerization liabilities for unsaturated linkers."
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "Ar-CH2-CH2-Ar",
          "to": "Ar-C≡C-Ar"
        }
      ],
      "enumeration_variants": [
        "alkane-to-alkene",
        "alkene E/Z enumeration when stable",
        "alkene-to-alkyne at fixed endpoints"
      ]
    },
    {
      "strategy_id": "GMCT_009",
      "strategy_name": "Linker rigidity editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "linker_rigidity_editing",
      "required_motif": [
        "A flexible linker whose endpoints can be connected through a more constrained local motif without changing the attached pharmacophoric fragments."
      ],
      "edit_instruction": "Increase or decrease linker conformational freedom by introducing or removing a local cyclic or torsion-restricting element while preserving endpoint connectivity and approximate span.",
      "property_liability_or_mechanism": [
        "Linker rigidification directly changes rotatable-bond count, conformational entropy, and accessible relative fragment orientations."
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A preferred relative orientation is known or hypothesized, or excessive linker flexibility is obscuring structure-activity relationships."
      ],
      "preserve_constraints": [
        "Preserve endpoint fragments and key attachment vectors; avoid changing linker length more than required by the constraint."
      ],
      "expected_directional_changes": [
        "alter_linker_rigidity",
        "alter_rotatable_bonds",
        "alter_conformational_space",
        "alter_molecular_shape"
      ],
      "tradeoff_watchlist": [
        "A rigid linker can lock the wrong conformation; cyclic constraints can add stereochemical and synthetic complexity."
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "Ar-CH2-CH2-CH2-Ar",
          "to": "Ar-(1,2-cyclopropyl)-CH2-Ar constrained analogue"
        }
      ],
      "enumeration_variants": [
        "small-ring constrained linkers",
        "unsaturated torsion-restricted linkers",
        "reverse flexibilization of a nonessential constraint"
      ]
    },
    {
      "strategy_id": "GMCT_010",
      "strategy_name": "Substituent steric-envelope editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "substituent_steric_editing",
      "required_motif": [
        "A substituent attached at a retained position where local steric volume and branching can be varied without moving the attachment point."
      ],
      "edit_instruction": "Vary substituent size, shape, and branching at a fixed attachment point using a bounded homologous or isomeric series while preserving its principal functional role.",
      "property_liability_or_mechanism": [
        "This edit directly changes local steric occupancy, shape, atom count, and often lipophilic surface; potency or ADME direction is context-dependent."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "non_core_substituent"
      ],
      "applicable_when": [
        "The local pocket has uncertain volume or shape tolerance and a focused substituent series can isolate steric effects."
      ],
      "preserve_constraints": [
        "Preserve attachment position, core scaffold, and substituent functional class where possible."
      ],
      "expected_directional_changes": [
        "alter_substituent_size",
        "alter_substituent_shape",
        "alter_branching",
        "alter_steric_occupancy"
      ],
      "tradeoff_watchlist": [
        "Added bulk can cause clashes or increase lipophilicity; branching can alter metabolism and conformational preferences unpredictably."
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "n-propyl substituent",
          "to": "isopropyl substituent at the same attachment atom"
        }
      ],
      "enumeration_variants": [
        "methyl/ethyl/isopropyl homologs",
        "linear-to-branched alkyl isomers",
        "small cycloalkyl steric probes"
      ]
    },
    {
      "strategy_id": "GMCT_011",
      "strategy_name": "Substituent occupancy editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "substituent_addition_deletion",
      "required_motif": [
        "A noncore atom position at which a small substituent can be added or an existing nonessential substituent can be removed."
      ],
      "edit_instruction": "Add or delete one bounded noncore substituent while keeping its attachment position, the remaining scaffold, and all other substituents unchanged.",
      "property_liability_or_mechanism": [
        "This edit directly changes substitution density, local steric occupancy, atom count, and the properties introduced by the added or removed group."
      ],
      "allowed_modification_scope": [
        "non_core_substituent",
        "side_chain"
      ],
      "applicable_when": [
        "An unsubstituted/substituted matched pair is chemically accessible and the site is not an essential pharmacophoric atom."
      ],
      "preserve_constraints": [
        "Preserve scaffold, stereochemistry, and all other substituent identities and positions."
      ],
      "expected_directional_changes": [
        "alter_substituent_occupancy",
        "alter_local_steric_occupancy",
        "alter_molecular_size"
      ],
      "tradeoff_watchlist": [
        "Even a one-atom or one-carbon addition can trigger large target-specific potency or conformational changes; property direction is not universal."
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "aryl-H",
          "to": "aryl-CH3 at the same position"
        }
      ],
      "enumeration_variants": [
        "H-to-methyl and reverse deletion",
        "H-to-halogen as a small occupancy probe",
        "single nonessential substituent deletion"
      ]
    },
    {
      "strategy_id": "GMCT_012",
      "strategy_name": "Substituent positional scanning",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "substituent_repositioning",
      "required_motif": [
        "A ring or scaffold with two or more chemically valid positions for the same substituent or atom-type change."
      ],
      "edit_instruction": "Move the same substituent or atom-type edit among alternative positions while keeping its identity and the rest of the scaffold fixed.",
      "property_liability_or_mechanism": [
        "Position changes directly alter substituent exit vector, local electronics, steric environment, and proximity to binding-site features."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "non_core_substituent",
        "side_chain"
      ],
      "applicable_when": [
        "Multiple positional isomers are accessible and the binding mode or local structure-activity relationship leaves positional tolerance unresolved."
      ],
      "preserve_constraints": [
        "Preserve substituent identity, core connectivity, other substituents, and stereochemistry."
      ],
      "expected_directional_changes": [
        "alter_substituent_position",
        "alter_exit_vector_geometry",
        "alter_local_electronic_distribution"
      ],
      "tradeoff_watchlist": [
        "Positional isomers can have discontinuous potency, metabolism, or selectivity effects; synthesis may become regioselective or route-limiting."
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
        "fluorine walk",
        "methyl walk",
        "nitrogen walk in a heteroaromatic series"
      ]
    },
    {
      "strategy_id": "GMCT_013",
      "strategy_name": "Functional-group interconversion",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "functional_group_interconversion",
      "required_motif": [
        "A functional group that can be replaced by a chemically distinct interconvertible group without changing the surrounding carbon skeleton beyond the local center."
      ],
      "edit_instruction": "Interconvert a local functional group or oxidation state to test a different chemical function while preserving its attachment framework and unrelated pharmacophoric features.",
      "property_liability_or_mechanism": [
        "FGI can directly alter donor/acceptor status, polarity, electronics, reactivity, ionization, and chemical or metabolic stability; no functional equivalence is assumed."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "non_core_substituent",
        "scaffold_core"
      ],
      "applicable_when": [
        "The local group is not absolutely required in its current chemical form and an alternative function can test a mechanistic or property hypothesis."
      ],
      "preserve_constraints": [
        "Preserve surrounding connectivity and unrelated pharmacophoric groups; do not treat the replacement as a bioisostere unless key function is intentionally preserved."
      ],
      "expected_directional_changes": [
        "alter_functional_group_identity",
        "alter_local_polarity",
        "alter_hydrogen_bond_pattern",
        "alter_local_electronics"
      ],
      "tradeoff_watchlist": [
        "The new group may change binding mode, ionization, reactivity, or stability more than anticipated."
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "secondary alcohol",
          "to": "ketone at the same carbon skeleton"
        }
      ],
      "enumeration_variants": [
        "alcohol/carbonyl oxidation-state pair",
        "nitrile/amide interconversion where connectivity is retained",
        "amine/amide interconversion when function change is intended"
      ]
    },
    {
      "strategy_id": "GMCT_014",
      "strategy_name": "Bioisosteric replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "bioisosteric_replacement",
      "required_motif": [
        "An atom, functional group, ring, or compact fragment with a defined pharmacophoric role that can plausibly be mimicked by a nonidentical replacement."
      ],
      "edit_instruction": "Replace a local atom/group/fragment with a bioisostere selected to preserve the key interaction role or spatial relationship while deliberately varying secondary geometry, electronics, polarity, ionization, or metabolic susceptibility.",
      "property_liability_or_mechanism": [
        "Bioisosteric replacement is used to preserve a required pharmacophoric function while exploring alternative physicochemical or metabolic behavior; outcomes remain context-dependent."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "side_chain",
        "non_core_substituent"
      ],
      "applicable_when": [
        "The key interaction role is understood well enough to define what must be preserved and a credible classical or nonclassical isostere exists."
      ],
      "preserve_constraints": [
        "Preserve the essential pharmacophoric role and attachment vector(s); avoid simultaneous unrelated edits that obscure whether the isostere is responsible."
      ],
      "expected_directional_changes": [
        "alter_isosteric_fragment_identity",
        "alter_local_electronics",
        "alter_local_polarity",
        "alter_molecular_shape"
      ],
      "tradeoff_watchlist": [
        "Nominal bioisosteres can differ substantially in pKa, solvation, geometry, tautomerism, or target interactions; functional mimicry must be tested experimentally."
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "carboxylic acid",
          "to": "tetrazole at the same attachment point"
        },
        {
          "from": "para-disubstituted phenyl spacer",
          "to": "appropriately substituted bicyclo[1.1.1]pentane spacer preserving the two vectors"
        }
      ],
      "enumeration_variants": [
        "classical atom/group isosteres",
        "nonclassical functional-group isosteres",
        "compact ring or spacer bioisosteres"
      ]
    },
    {
      "strategy_id": "GMCT_015",
      "strategy_name": "Hydrogen-bond donor/acceptor pattern editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "hydrogen_bond_pattern_editing",
      "required_motif": [
        "A molecule containing a modifiable donor or acceptor, or a position where one can be introduced or removed without requiring a change in the intended ionization strategy."
      ],
      "edit_instruction": "Add, remove, mask, or switch a local hydrogen-bond donor/acceptor feature while keeping the surrounding scaffold and intended formal ionization class as constant as practical.",
      "property_liability_or_mechanism": [
        "This edit directly changes hydrogen-bond topology, exposed heteroatom pattern, and usually local polarity or polar surface area."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "non_core_substituent",
        "scaffold_core"
      ],
      "applicable_when": [
        "A specific donor/acceptor interaction is uncertain, excessive exposed hydrogen bonding is suspected, or an unoccupied polar interaction can be tested."
      ],
      "preserve_constraints": [
        "Preserve core topology and key non-H-bond pharmacophore features; separate deliberate pKa tuning and IMHB engineering into their own design questions."
      ],
      "expected_directional_changes": [
        "alter_hydrogen_bond_pattern",
        "alter_local_polarity",
        "alter_polar_surface_area"
      ],
      "tradeoff_watchlist": [
        "Removing a donor/acceptor can lose a critical interaction; adding one can increase desolvation cost or create off-target recognition."
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "secondary amide -CONH-",
          "to": "N-methyl tertiary amide -CON(CH3)- to remove the amide donor while retaining the carbonyl acceptor"
        }
      ],
      "enumeration_variants": [
        "donor masking by N-alkylation",
        "acceptor deletion by CH-for-N replacement when topology is retained",
        "bounded donor/acceptor introduction"
      ]
    },
    {
      "strategy_id": "GMCT_016",
      "strategy_name": "Ionization and pKa tuning",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_rationale",
      "primary_edit_type": "ionization_pka_editing",
      "required_motif": [
        "An ionizable center, or a neutral precursor that can be converted to a closely related ionizable analogue, with nearby electronic substituents available for tuning."
      ],
      "edit_instruction": "Tune acid/base strength by modifying the ionizable center or its local electronic environment while preserving the intended pharmacophoric geometry and avoiding unrelated polarity edits.",
      "property_liability_or_mechanism": [
        "pKa controls the population of charged versus neutral microspecies at a given pH and therefore can affect solvation, permeability, binding, and distribution in a context-dependent way."
      ],
      "allowed_modification_scope": [
        "side_chain",
        "scaffold_core",
        "non_core_substituent"
      ],
      "applicable_when": [
        "The relevant assay or exposure environment has a defined pH range and ionization is plausibly influencing binding or disposition."
      ],
      "preserve_constraints": [
        "Preserve key attachment geometry and pharmacophoric atoms not involved in the pKa hypothesis; track tautomer and microspecies changes explicitly."
      ],
      "expected_directional_changes": [
        "alter_pKa",
        "alter_ionization_state_distribution",
        "alter_charge_fraction_at_fixed_pH"
      ],
      "tradeoff_watchlist": [
        "pKa shifts can trade solubility against permeability, change target residence or off-target binding, and create different microspecies than intended."
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperidine basic center",
          "to": "morpholine analogue with the same two carbon attachment vectors"
        }
      ],
      "enumeration_variants": [
        "electron-withdrawing or -donating substituent scan near the ionizable center",
        "basic heterocycle series at conserved geometry",
        "acidic group electronics tuning"
      ]
    },
    {
      "strategy_id": "GMCT_017",
      "strategy_name": "Conformational restriction and preorganization",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "conformational_restriction",
      "required_motif": [
        "A flexible scaffold, side chain, or linker with one or more rotatable bonds and a plausible preferred bioactive conformation."
      ],
      "edit_instruction": "Reduce conformational freedom around a defined torsion or segment by introducing a local constraint that preserves the key pharmacophoric atoms and approximates the desired bioactive geometry.",
      "property_liability_or_mechanism": [
        "Restriction directly narrows the conformational ensemble and can reduce rotatable bonds; whether this improves affinity, selectivity, or ADME depends on whether the chosen conformation is productive."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "linker",
        "side_chain",
        "ring_system"
      ],
      "applicable_when": [
        "Structural, conformational, or SAR evidence suggests a preferred geometry and the constraint can reproduce it without deleting key interactions."
      ],
      "preserve_constraints": [
        "Preserve pharmacophoric atom identities and relative orientation targeted for preorganization; avoid constraining multiple independent torsions in one first-pass edit."
      ],
      "expected_directional_changes": [
        "reduce_conformational_freedom",
        "increase_preorganization",
        "alter_molecular_shape",
        "reduce_rotatable_bonds"
      ],
      "tradeoff_watchlist": [
        "Locking the wrong conformation can strongly reduce activity; constraints often increase synthesis burden and may create stereoisomers."
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "flexible aryl-O-CH2-CH2-NH side chain",
          "to": "ring-constrained benzoxazine-like analogue retaining the O and N interaction atoms"
        }
      ],
      "enumeration_variants": [
        "small-ring torsion locks",
        "ring closure around one flexible segment",
        "alkene or bicyclic conformational locks"
      ]
    },
    {
      "strategy_id": "GMCT_018",
      "strategy_name": "Scaffold hopping and topology replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "scaffold_topology_replacement",
      "required_motif": [
        "A lead with a recognizable pharmacophore whose key interaction points and exit vectors can be mapped independently of the exact core scaffold."
      ],
      "edit_instruction": "Replace the central scaffold or its topology with a chemically distinct core that reproduces the essential pharmacophore arrangement and required attachment vectors while allowing broader changes in ring system and connectivity.",
      "property_liability_or_mechanism": [
        "Scaffold hopping explores new chemical space and can alter shape, electronics, rigidity, novelty, and developability while attempting to preserve biological recognition."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "The binding pharmacophore is sufficiently understood to define spatial constraints and the current core has potency, selectivity, property, novelty, or synthetic limitations worth escaping."
      ],
      "preserve_constraints": [
        "Preserve essential interaction features and approximate relative exit vectors; do not require atom-by-atom similarity when the pharmacophore can be preserved by a new topology."
      ],
      "expected_directional_changes": [
        "alter_scaffold_topology",
        "alter_molecular_shape",
        "alter_exit_vector_geometry",
        "alter_ring_system"
      ],
      "tradeoff_watchlist": [
        "Large topology changes have high risk of losing binding mode, permeability, or synthetic tractability; new tautomeric or stereochemical behavior may emerge."
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "quinazoline core presenting two defined substituent vectors and ring nitrogens",
          "to": "imidazopyridazine core chosen to reproduce the corresponding interaction pattern and vectors"
        }
      ],
      "enumeration_variants": []
    },
    {
      "strategy_id": "GMCT_019",
      "strategy_name": "Molecular simplification",
      "strategy_tier": "core",
      "evidence_basis": "series_level_transformation_evidence",
      "primary_edit_type": "molecular_simplification",
      "required_motif": [
        "A structurally complex lead containing rings, substituents, stereocenters, or linker elements suspected to be nonessential to the minimum pharmacophore."
      ],
      "edit_instruction": "Delete or collapse nonessential structural elements to reduce molecular complexity while retaining the smallest experimentally defensible pharmacophore and its key spatial relationships.",
      "property_liability_or_mechanism": [
        "Simplification directly reduces structural complexity and may reduce atom count, ring count, stereochemical burden, or synthetic steps; biological and ADME consequences are case-specific."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "side_chain",
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "SAR or structural evidence indicates that part of the molecule is not required for key contacts or conformational organization."
      ],
      "preserve_constraints": [
        "Preserve validated pharmacophoric groups and their relative geometry; remove one complexity element at a time when possible."
      ],
      "expected_directional_changes": [
        "reduce_molecular_complexity",
        "reduce_atom_count",
        "reduce_synthetic_complexity"
      ],
      "tradeoff_watchlist": [
        "Deleted structure may have hidden roles in preorganization, selectivity, solubility, or metabolic shielding; oversimplification can flatten SAR."
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "tricyclic lead containing a peripheral fused ring not required for binding",
          "to": "bicyclic analogue retaining the two validated pharmacophoric substituents"
        }
      ],
      "enumeration_variants": [
        "nonessential ring deletion",
        "side-chain truncation",
        "removal of redundant stereochemical or decorative elements when SAR permits"
      ]
    },
    {
      "strategy_id": "GMCT_020",
      "strategy_name": "Intramolecular hydrogen-bond engineering",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "intramolecular_hydrogen_bond_engineering",
      "required_motif": [
        "A donor and acceptor that can be positioned at a compatible intramolecular distance and geometry without eliminating essential external interactions."
      ],
      "edit_instruction": "Create, strengthen, weaken, or remove a defined intramolecular hydrogen bond by adjusting donor/acceptor identity or relative placement while preserving the surrounding pharmacophore.",
      "property_liability_or_mechanism": [
        "IMHB formation can mask exposed polarity and alter conformational preference; effects on permeability, solubility, and potency are strongly environment- and geometry-dependent."
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "side_chain",
        "linker"
      ],
      "applicable_when": [
        "A low-strain donor-acceptor geometry is plausible and reversible polarity shielding or conformational organization is a useful hypothesis."
      ],
      "preserve_constraints": [
        "Preserve essential intermolecular hydrogen-bonding roles unless deliberate competition with an IMHB is being tested; keep formal ionization strategy fixed where possible."
      ],
      "expected_directional_changes": [
        "alter_intramolecular_hydrogen_bond_propensity",
        "alter_effective_polarity",
        "alter_conformational_preference"
      ],
      "tradeoff_watchlist": [
        "An IMHB may compete with target binding, reduce aqueous solvation, or fail to form in the relevant environment; protonation and tautomerism can switch it off."
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "4-hydroxybenzamide arrangement lacking a favorable six-membered IMHB",
          "to": "2-hydroxybenzamide arrangement capable of an O-H···O=C intramolecular hydrogen bond"
        }
      ],
      "enumeration_variants": [
        "ortho donor-acceptor placement",
        "donor or acceptor strength tuning at fixed geometry",
        "IMHB disruption control analogue"
      ]
    },
    {
      "strategy_id": "GMCT_021",
      "strategy_name": "Macrocyclization",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "macrocyclization",
      "required_motif": [
        "A linear or smaller-ring precursor with two connectable sites separated by a sufficiently long path to form a medium-to-macrocyclic ring without removing essential pharmacophoric atoms."
      ],
      "edit_instruction": "Join two predefined sites to form a macrocyclic ring that preorganizes the pharmacophore, selecting closure points and ring size to preserve required interaction geometry.",
      "property_liability_or_mechanism": [
        "Macrocyclization directly decreases topological freedom and can reorganize shape, intramolecular interactions, and exposed polarity; downstream permeability or potency is not inherently improved."
      ],
      "allowed_modification_scope": [
        "ring_system",
        "linker",
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "A macrocyclic conformation can plausibly present the pharmacophore and the synthetic route can access and resolve relevant ring conformers or stereoisomers."
      ],
      "preserve_constraints": [
        "Preserve essential pharmacophoric atoms and choose closure atoms outside indispensable interaction sites; avoid changing multiple peripheral groups during the first closure test."
      ],
      "expected_directional_changes": [
        "increase_cyclicity",
        "reduce_conformational_freedom",
        "alter_molecular_shape",
        "alter_intramolecular_interactions"
      ],
      "tradeoff_watchlist": [
        "High synthetic complexity, atropisomerism/conformer multiplicity, poor solubility, or loss of productive binding geometry can result."
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "linear 12-atom bifunctional tether connecting two retained pharmacophore fragments",
          "to": "corresponding 12- to 14-membered macrocyclic analogue formed by one closure bond"
        }
      ],
      "enumeration_variants": [
        "alternative closure pairs on the same pharmacophore",
        "neighboring macrocycle sizes",
        "amide, ether, or carbon-carbon closure when the same topology is preserved"
      ]
    }
  ]
}
```