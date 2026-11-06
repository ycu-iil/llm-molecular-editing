## 1. Compact research and strategy audit

search_scope: conventional small-molecule hit-to-lead and lead-optimization transformations spanning ring size/cyclicity/junction topology/saturation/ring-atom identity; linker length/composition/geometry; substituent occupancy and attachment position; functional-group interconversion; bioisosteres; hydrogen-bond pattern, ionization and intramolecular hydrogen bonding; stereochemistry and conformational organization; scaffold hopping; molecular simplification; macrocyclization; isotope editing; evidence types included medicinal-chemistry reviews, matched-pair/matched-series analyses, structural/conformational studies, and representative medicinal-chemistry literature

sources: sources_identified=not prospectively tracked; sources_screened=not prospectively tracked; sources_examined=26; sources_included=26; sources_used_directly=26; full_text_examined=18

discovery: open_discovery_completed=yes, seeded_gap_audit_completed=yes, open_ended_expansion_completed=yes

coverage_audit: areas_accounted=12/12, registered_seed_operations=28, registered_discovered_operations=8, all_gap_searches_completed=yes

retained: total_strategies=21, strategies_by_tier={core:16, exploratory:3, special_case:2}, strategies_by_evidence_basis={matched_molecular_pair_statistical_evidence:2, cross_series_medicinal_chemistry_evidence:0, series_level_transformation_evidence:0, structural_rationale:1, medicinal_chemistry_review_precedent:17, mechanistic_rationale:1}

disposition: operations_examined=36, retained_as_strategy=21, represented_as_implementation_of=5, merged_into=5, excluded_too_narrow_or_series_specific=0, excluded_too_vague=4, excluded_out_of_scope=1, excluded_evidence_unverified=0

compression: operations_mapped_to_final_strategies=26, final_strategy_count=21, multiple_operations_may_share_strategy=yes

final_expansion_new_strategies: 0

source_reconciliation: evidence_table_rows=26, supported_strategy_id_union_count=21, final_strategy_count=21, unsupported_final_strategy_ids=[], unknown_supported_strategy_ids=[]

evidence_coverage: grouped_strategies_with_full_text_scope_support=2/2, mapped_operations_with_qualifying_evidence=26/26, unsupported_mapped_operation_ids=[], contradictory_source_support_rows=[]

source_exclusion_audit: blocked_sources=0; overlaps_detected=0; blocked_sources_used=0

untracked_screening: early open-discovery search-result triage was not prospectively counted; identified/screened totals are therefore reported as not prospectively tracked rather than reconstructed

search_limitations: literature coverage was designed for transformation-principle saturation rather than exhaustive bibliographic retrieval; several publisher records were available only at abstract/figure depth, and property effects were retained only as conditional context rather than universal transformation outcomes

| operation_id | discovered_operation | disposition | final_ref |
| ------------ | -------------------- | ----------- | --------- |
| GMCT-SEED-01.01 | Ring expansion/contraction while retaining the same ring role and attachment pattern | retained_as_strategy | GMCT_001 |
| GMCT-SEED-02.01 | Local ring closure/opening: acyclic-to-cyclic and reverse decyclization | retained_as_strategy | GMCT_002 |
| GMCT-SEED-02.02 | Ring fusion/annulation and ring-junction topology editing, including fused, bridged, and spiro organization | retained_as_strategy | GMCT_003 |
| GMCT-SEED-02.03 | Macrocyclization of appropriately tetherable small-molecule frameworks | retained_as_strategy | GMCT_021 |
| GMCT-SEED-03.01 | Ring saturation, partial saturation, and aromatization-state editing | retained_as_strategy | GMCT_004 |
| GMCT-SEED-04.01 | Ring carbon-to-heteroatom substitution and aza-type scanning | retained_as_strategy | GMCT_005 |
| GMCT-SEED-04.02 | Ring heteroatom identity exchange, such as N/O/S changes in related heterocycles | represented_as_implementation_of | GMCT_005 |
| GMCT-SEED-04.03 | Single-atom ring insertion/deletion whose principal consequence is ring-size change | merged_into | GMCT-SEED-01.01 |
| GMCT-SEED-05.01 | Linker homologation and shortening | retained_as_strategy | GMCT_006 |
| GMCT-SEED-05.02 | Linker atom/group composition replacement at preserved endpoints | retained_as_strategy | GMCT_007 |
| GMCT-SEED-05.03 | Linker bond-geometry and rotational-freedom editing | retained_as_strategy | GMCT_008 |
| GMCT-SEED-06.01 | Local substituent occupancy, size, shape, branching, addition, and deletion scan | retained_as_strategy | GMCT_009 |
| GMCT-SEED-06.02 | Substituent repositioning and attachment-site/exit-vector walk | retained_as_strategy | GMCT_010 |
| GMCT-SEED-07.01 | Functional-group identity and oxidation-state interconversion on a retained skeleton | retained_as_strategy | GMCT_011 |
| GMCT-SEED-07.02 | Late-stage functional-group swap on an otherwise preserved molecular skeleton | merged_into | GMCT-SEED-07.01 |
| GMCT-SEED-08.01 | Carboxylic-acid bioisosteric replacement | retained_as_strategy | GMCT_012 |
| GMCT-SEED-08.02 | Amide and peptide-bond bioisosteric replacement | represented_as_implementation_of | GMCT_012 |
| GMCT-SEED-08.03 | Aromatic-ring bioisosteric replacement with preserved attachment geometry | represented_as_implementation_of | GMCT_012 |
| GMCT-SEED-08.04 | Heterocycle and functional-group bioisosteric replacement | represented_as_implementation_of | GMCT_012 |
| GMCT-SEED-09.01 | Intermolecular hydrogen-bond donor/acceptor pattern editing | retained_as_strategy | GMCT_013 |
| GMCT-SEED-09.02 | Ionization-state and pKa tuning | retained_as_strategy | GMCT_014 |
| GMCT-SEED-09.03 | Intramolecular-hydrogen-bond engineering | retained_as_strategy | GMCT_015 |
| GMCT-SEED-09.04 | Generic local-polarity modulation without a specified structural degree of freedom | excluded_too_vague | Polarity is an outcome/goal unless instantiated through atom, functional-group, H-bond, or ionization edits |
| GMCT-SEED-10.01 | Stereochemical-state editing at a configurationally meaningful stereogenic element | retained_as_strategy | GMCT_016 |
| GMCT-SEED-10.02 | Conformational-ensemble narrowing, biasing, or relaxation | retained_as_strategy | GMCT_017 |
| GMCT-SEED-11.01 | Scaffold/core topology replacement while preserving the intended pharmacophore | retained_as_strategy | GMCT_018 |
| GMCT-SEED-12.01 | Directional structural simplification and pruning of nonessential molecular complexity | retained_as_strategy | GMCT_019 |
| GMCT-SEED-12.02 | Ring/core truncation undertaken specifically as structural simplification | merged_into | GMCT-SEED-12.01 |
| GMCT-DISC-001 | Magic-methyl/local methyl scan as a recurring medicinal-chemistry tactic | merged_into | GMCT-SEED-06.01 |
| GMCT-DISC-002 | Hydrogen-to-fluorine micro-bioisosteric/electronic substitution | represented_as_implementation_of | GMCT_012 |
| GMCT-DISC-003 | Site-selective hydrogen-to-deuterium isotope substitution | retained_as_strategy | GMCT_020 |
| GMCT-DISC-004 | Saturated C(sp3)-rich three-dimensional bioisosteres of aromatic rings | merged_into | GMCT-SEED-08.03 |
| GMCT-DISC-005 | “Molecular skeletal editing” as an umbrella for atom insertion, deletion, and substitution | excluded_too_vague | Umbrella spans independent ring-size and atom-identity design axes |
| GMCT-DISC-006 | “Late-stage modification” as a general optimization technique | excluded_too_vague | Technique encompasses many independent molecular transformations |
| GMCT-DISC-007 | Matched molecular pair/series analysis as an optimization operation | excluded_out_of_scope | Cheminformatics analysis method rather than a molecular transformation |
| GMCT-DISC-008 | Chameleonicity/dynamic polarity as a standalone molecular edit | excluded_too_vague | Descriptor/mechanistic phenotype; actionable implementations are covered by IMHB and conformational editing |

## 2. Compact evidence

| source_id | citation | evidence_and_supported_principle | review_depth | supported_strategy_ids | limitation |
| --------- | -------- | -------------------------------- | ------------ | ---------------------- | ---------- |
| S01 | Meanwell NA. *The Influence of Bioisosteres in Drug Design*. 2014. PMCID: PMC7416817. https://pmc.ncbi.nlm.nih.gov/articles/PMC7416817/ citeturn18search23 | Broad medicinal-chemistry treatment of bioisosterism explicitly frames replacement around steric size/shape, electronics/dipole, polarity/lipophilicity, hydrogen bonding, and pKa, with examples including H→F, carboxylic-acid surrogates, heterocycles, and other functional-group replacements. This supplies full-scope review support for the grouped local-bioisostere principle and bounded mechanistic support for H-bond and ionization consequences. | full-text examined | GMCT_012, GMCT_013, GMCT_014 | Bioisosteric mimicry is explicitly context-dependent; preservation of activity or ADME behavior cannot be assumed from nominal isosterism alone. |
| S02 | Kumari S, Carmona AV, Tiwari AK, Trippier PC. *Amide Bond Bioisosteres: Strategies, Synthesis, and Successes*. 2020. PMCID: PMC7666045. https://pmc.ncbi.nlm.nih.gov/articles/PMC7666045/ citeturn12search0 | Full review of chemically distinct replacements for the amide bond, supporting amide replacement as a bounded implementation of local bioisosteric editing while retaining the intended recognition role as far as a series permits. | full-text examined | GMCT_012 | Amide surrogates differ substantially in geometry, H-bonding, polarity, stability, and electronics; the review does not imply interchangeability. |
| S03 | Tsien et al. *Three-dimensional saturated C(sp3)-rich bioisosteres for aromatic rings*. PMCID: PMC11823177. https://pmc.ncbi.nlm.nih.gov/articles/PMC11823177/ citeturn12search8 | Reviews saturated three-dimensional replacements for aromatic rings and the accompanying changes in shape, saturation/Fsp3, exit-vector geometry, and conformational behavior. It directly supports aromaticity/saturation editing, the aromatic-ring subset of bioisosterism, and representative shape/preorganization edits. | full-text examined | GMCT_004, GMCT_012, GMCT_017 | Evidence is strongest for designed arene replacements; direct hydrogenation of a retained aromatic ring can behave differently from scaffold replacement. |
| S04 | Lassalas P et al. *Structure Property Relationships of Carboxylic Acid Isosteres*. J Med Chem. 2016. PMCID: PMC4833640. https://pmc.ncbi.nlm.nih.gov/articles/PMC4833640/ citeturn12search18 | Systematic experimental comparison of carboxylic acids and common acid isosteres establishes that nominally equivalent motifs can differ in acidity, lipophilicity, permeability-related properties, and geometry. Supports acid-isostere implementation and its coupling to ionization design. | full-text examined | GMCT_012, GMCT_014 | Results concern acidic motifs and should not be generalized quantitatively to unrelated bioisosteres or ionizable groups. |
| S05 | Bauer MR et al. *Put a ring on it: application of small aliphatic rings in medicinal chemistry*. PMCID: PMC8083977. https://pmc.ncbi.nlm.nih.gov/articles/PMC8083977/ citeturn12search4 | Reviews medicinal-chemistry use of small aliphatic rings to impose cyclicity, alter three-dimensional arrangement and junction topology, constrain linkers, and change conformational freedom. Supports ring installation, ring-junction design, linker rigidification, and conformational preorganization as bounded operation families. | full-text examined | GMCT_002, GMCT_003, GMCT_008, GMCT_017 | Small-ring examples do not establish that greater rigidity or Fsp3 is universally beneficial, and they do not cover every macrocyclic or fused-ring regime. |
| S06 | Jurczyk J et al. *Single-atom logic for heterocycle editing*. PMCID: PMC9355079. https://pmc.ncbi.nlm.nih.gov/articles/PMC9355079/ citeturn21view5 | Explicitly classifies heterocycle skeletal editing by atom insertion, deletion, and substitution. Full text supports ring-size change through insertion/deletion and complete grouped support for ring-atom identity editing through carbon/heteroatom and heteroatom/heteroatom exchange while retaining surrounding substitution information. citeturn21view5 | full-text examined | GMCT_001, GMCT_005 | Review emphasis is synthetic enablement of heterocycle editing; medicinal-chemistry outcome after an edit remains series- and target-dependent. |
| S07 | Leach AR et al. *Matched Molecular Pairs as a Guide in the Optimization of Pharmaceutical Properties; A Study of Aqueous Solubility, Plasma Protein Binding and Oral Exposure*. J Med Chem. 2006. DOI: 10.1021/jm0605233. citeturn13search3 | Demonstrates empirical use of matched structural replacements to associate small local edits with property changes in pharmaceutical data. It supports treating homologation, local composition changes, and small substituent edits as enumerable design operations rather than universal property rules. | abstract/figure examined | GMCT_006, GMCT_007, GMCT_009 | Endpoint trends are dataset- and context-dependent; the source does not warrant a fixed sign of property change for any individual transformation. |
| S08 | O’Boyle NM et al. *Using Matched Molecular Series as a Predictive Tool to Optimize Biological Activity*. PMCID: PMC3968889. https://pmc.ncbi.nlm.nih.gov/articles/PMC3968889/ citeturn18search19 | Shows that ordered analogue series around a common molecular context can supply prospective guidance for small homologation and substituent changes. Supports systematic linker-length and substituent-occupancy enumeration as decision processes. | full-text examined | GMCT_006, GMCT_009 | Matched-series transfer depends on local chemical context and sufficient historical analogues; it does not imply broad SAR transfer across unrelated scaffolds. |
| S09 | *The Magic Methyl and Its Tricks in Drug Discovery and Development*. 2023. PMCID: PMC10457765. https://pmc.ncbi.nlm.nih.gov/articles/PMC10457765/ citeturn9search0 | Reviews methyl addition as a small substituent edit capable of changing steric occupancy, local conformation, and site-specific interactions; the strong dependence on where methyl is placed also supports attachment-position scanning as a distinct decision axis. | full-text examined | GMCT_009, GMCT_010, GMCT_017 | “Magic methyl” effects are exceptional and highly context-dependent; methylation is an implementation, not a guarantee of potency gain. |
| S10 | Caron G et al. *Intramolecular hydrogen bonding: An opportunity for improved design in medicinal chemistry*. Med Res Rev. 2019. DOI: 10.1002/med.21562. https://onlinelibrary.wiley.com/doi/10.1002/med.21562 citeturn21view10 | Reviews deliberate IMHB formation in medicinal chemistry, including effects on exposed polarity, conformational populations, membrane-related behavior, and examples where donor/acceptor arrangements were changed to create or disrupt an intramolecular interaction. It also distinguishes intramolecular H-bonding from simple HBD/HBA counts. citeturn21view10 | full-text examined | GMCT_013, GMCT_015 | Whether an IMHB forms depends on geometry, solvent, protonation state, and competition with intermolecular solvation or target interactions. |
| S11 | Manallack DT. *The pKa Distribution of Drugs: Application to Drug Discovery*. PMCID: PMC2754920. https://pmc.ncbi.nlm.nih.gov/articles/PMC2754920/ citeturn14search3 | Establishes pKa/ionization as a distinct molecular-design variable linked mechanistically to pH-dependent charge, lipophilicity/distribution, and solubility. Supports treating ionization tuning separately from generic polarity or H-bond editing. | full-text examined | GMCT_014 | Distributional observations on drugs do not prescribe an optimal pKa for a new target or series. |
| S12 | Wang S et al. *Structural simplification: an efficient strategy in lead optimization*. PMCID: PMC6804494. https://pmc.ncbi.nlm.nih.gov/articles/PMC6804494/ citeturn21view12 | Explicit review of structural simplification in lead optimization: pruning complex leads while seeking to retain essential pharmacophoric elements, often reducing structural/synthetic complexity. Representative ring deletion/opening and truncation examples also provide reverse-direction context for local cyclization/decyclization. citeturn21view12 | full-text examined | GMCT_002, GMCT_019 | Simplification can remove productive contacts or conformational control; favorable PK or synthetic outcomes are not automatic. |
| S13 | Abdelraheem EMM et al. *Macrocycles: MCR synthesis and applications in drug discovery*. PMCID: PMC6280654. https://pmc.ncbi.nlm.nih.gov/articles/PMC6280654/ citeturn15search18 | Reviews macrocycles as a medicinally relevant chemical-space class and macrocyclization approaches used to create them, supporting macrocyclization as a distinct, large topology edit rather than merely another small-ring closure. | full-text examined | GMCT_021 | Considerable emphasis is synthetic; successful macrocyclization does not ensure permeability, potency, or favorable conformational behavior. |
| S14 | Olanders G et al. *Conformational analysis of macrocycles: comparing general and specialized methods*. PMCID: PMC7036058. https://pmc.ncbi.nlm.nih.gov/articles/PMC7036058/ citeturn21view14 | Establishes that macrocycles can possess complex, design-relevant conformational ensembles and that conformational preferences are central to their medicinal-chemistry behavior. Supports conformational-ensemble editing and the special conformational consequences of macrocyclization. citeturn21view14 | full-text examined | GMCT_017, GMCT_021 | It is primarily a conformational-analysis study/review; it does not establish a universal biological advantage for cyclization. |
| S15 | Toenjes ST, Gustafson JL. *Atropisomerism in medicinal chemistry: challenges and opportunities*. Future Med Chem. 2018;10:409–422. DOI: 10.4155/fmc-2017-0152. https://pmc.ncbi.nlm.nih.gov/articles/PMC5967358/ citeturn22search21 | Reviews configurationally distinguishable atropisomers whose biological activities can differ strongly, demonstrating the decision value of explicitly enumerating and controlling stereochemical state rather than treating stereochemistry as a passive descriptor. | full-text examined | GMCT_016 | Direct examples center on axial/atropisomeric stereochemistry; quantitative effects cannot be transferred to other stereogenic elements. |
| S16 | Gillis EP et al. *Applications of Fluorine in Medicinal Chemistry*. J Med Chem. 2015;58:8315–8359. DOI: 10.1021/acs.jmedchem.5b00258. citeturn11search4 | Reviews H→F and other fluorine edits as small structural changes affecting electronics, acidity/basicity, conformation, and metabolic chemistry. Supports fluorination as a bounded bioisosteric implementation and as mechanistic precedent for pKa/conformational tuning. | abstract/figure examined | GMCT_012, GMCT_014, GMCT_017 | Fluorination can move several physicochemical variables simultaneously; no single directional ADME or potency effect is general. |
| S17 | Di Martino RMC, Maxwell BD, Pirali T. *Deuterium in drug discovery: progress, opportunities and challenges*. Nat Rev Drug Discov. 2023;22:562–584. DOI: 10.1038/s41573-023-00703-8. https://www.nature.com/articles/s41573-023-00703-8 citeturn21view17 | Reviews selective H→D substitution as a near-isosteric intervention exploiting kinetic isotope effects when C–H cleavage is kinetically relevant, establishing it as a distinct special-case editing axis. citeturn21view17 | abstract/figure examined | GMCT_020 | Deuteration is useful only when the labeled bond participates meaningfully in the rate-limiting or product-determining process; metabolic switching can negate benefit. |
| S18 | Ertl P et al. *Ring replacement recommender: Ring modifications for improving biological activity*. Eur J Med Chem. 2022; article 114483. DOI: 10.1016/j.ejmech.2022.114483. citeturn21view18 | Data-derived analysis identifies recurrent medicinal-chemistry ring substitutions and recommends diverse replacements for SAR exploration. It supports systematic ring-size, ring-junction, saturation/heterocycle, ring-atom, and substitution-pattern exploration as bounded ring-edit families. citeturn21view18 | abstract/figure examined | GMCT_001, GMCT_003, GMCT_004, GMCT_005, GMCT_010 | Recommendations are empirical and ring-focused; they do not imply causal improvement for a particular target or justify arbitrary topology changes. |
| S19 | Huo T et al. *Late-stage modification of bioactive compounds*. 2023. PMCID: PMC10935128. https://pmc.ncbi.nlm.nih.gov/articles/PMC10935128/ citeturn20search2 | Reviews late-stage transformations used to diversify bioactive molecules while retaining much of the parent skeleton, including functionalization and functional-group replacement. Supports FGI as an actionable identity/oxidation-state edit and small substituent diversification as an implementation family. | full-text examined | GMCT_009, GMCT_011 | Late-stage modification is a synthetic-enablement umbrella, not itself one medicinal-chemistry design principle; only bounded structural edit classes are credited here. |
| S20 | Berlin CB et al. *Quantification of Hydrogen Bond Donating Ability...* 2024. PMCID: PMC11305090. https://pmc.ncbi.nlm.nih.gov/articles/PMC11305090/ citeturn20search11 | Treats hydrogen-bond donating ability as a graded, medicinally relevant molecular property rather than a mere binary count, supporting explicit edits that add, remove, or attenuate donor behavior. | full-text examined | GMCT_013 | Property relationships vary with chemical environment and endpoint; donor attenuation is not universally beneficial. |
| S21 | Rafi SB et al. *Predicting and Improving the Membrane Permeability of Peptidic Small Molecules*. J Med Chem. 2012;55:3163–3169. PMCID: PMC3325374. https://pmc.ncbi.nlm.nih.gov/articles/PMC3325374/ citeturn20search7 | Experimental design work shows that introducing appropriately positioned donor–acceptor pairs capable of intramolecular hydrogen bonding can change conformationally exposed polarity and permeability. This directly supports bounded IMHB engineering and the underlying H-bond-pattern edit. | full-text examined | GMCT_013, GMCT_015 | The study is a bounded peptidic-small-molecule context; its permeability result is not a universal consequence of IMHB installation. |
| S22 | Brown N, Jacoby E. *On scaffolds and hopping in medicinal chemistry*. Mini Rev Med Chem. 2006;6:1217–1229. DOI: 10.2174/138955706778742768. citeturn22search0 | Explicitly reviews scaffold definitions and published scaffold-hopping examples, supporting replacement of a central framework while seeking to retain the pharmacophoric/functional relationship to the target as a distinct large-edit principle. citeturn22search0 | abstract/figure examined | GMCT_018 | Scaffold definitions and what qualifies as a hop are themselves representation-dependent; this is intentionally a high-level core-topology strategy. |
| S23 | Lovering F, Bikker J, Humblet C. *Escape from Flatland: Increasing Saturation as an Approach to Improving Clinical Success*. J Med Chem. 2009;52:6752–6756. DOI: 10.1021/jm901241e. citeturn1search6 | Large-set analysis links saturation/Fsp3 and three-dimensional character with differences across compound-development sets, providing statistical motivation for exploring saturation and shape/conformational changes. | abstract/figure examined | GMCT_004, GMCT_017 | Observational correlations do not prove that saturating an individual aromatic compound will improve clinical or ADME outcomes. |
| S24 | Sheridan RP. *The most common chemical replacements in drug-like compounds*. J Chem Inf Comput Sci. 2002. citeturn13search2 | Cheminformatics extraction of recurrent replacements from drug-like chemical space provides evidence that homologous, atom/group-composition, substituent, and functional-group replacements form reusable medicinal-chemistry operation families. | abstract/figure examined | GMCT_006, GMCT_007, GMCT_011 | Replacement frequency is not evidence of favorable property direction and does not capture all context-dependent structural constraints. |
| S25 | Manallack DT, Prankerd RJ, Yuriev E, Oprea TI, Chalmers DK. *The significance of acid/base properties in drug discovery*. Chem Soc Rev. 2013;42:485–496. DOI: 10.1039/C2CS35348B. https://pmc.ncbi.nlm.nih.gov/articles/PMC3641858/ citeturn22search2 | Reviews how structural/electronic changes alter acid/base behavior and how ionization propagates into pH-dependent physicochemical behavior, directly supporting pKa tuning as an independent optimization dimension rather than a synonym for polarity reduction. | full-text examined | GMCT_014 | Optimal ionization depends on target, compartment, route, and desired exposure; the source provides mechanism and design context rather than a universal pKa target. |
| S26 | Aldeghi M et al. *Two- and three-dimensional rings in drugs*. Chem Biol Drug Des. 2014;83:450–461. DOI: 10.1111/cbdd.12260. citeturn22search29 | Comparative analysis of planar and three-dimensional ring systems in drugs supports ring-junction/shape diversity, saturation-associated dimensionality, and ring-based conformational organization as meaningful structural degrees of freedom. | abstract/figure examined | GMCT_003, GMCT_004, GMCT_017 | Descriptive occurrence in drugs does not establish a directional benefit from making a molecule more three-dimensional. |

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
        "An existing nonmacrocyclic ring whose size can be changed while retaining its principal role in the molecule",
        "Key substituent attachments can be mapped onto the resized ring without destroying the intended pharmacophore"
      ],
      "edit_instruction": "Change the atom count of an existing ring by a small increment while preserving the identities and approximate relative orientation of pharmacophoric substituents as far as the new ring permits.",
      "property_liability_or_mechanism": [
        "Useful when ring size may be controlling substituent spacing, strain, conformational preference, or pocket occupancy",
        "Can probe whether the original ring geometry is overconstrained or underconstrained"
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "The ring is not itself an irreplaceable recognition motif",
        "Adjacent attachment points can be preserved after expansion or contraction"
      ],
      "preserve_constraints": [
        "Essential pharmacophoric substituent identities",
        "Ring attachment ordering",
        "Critical stereochemistry outside the edited ring"
      ],
      "expected_directional_changes": [
        "alter_ring_size",
        "alter_exit_vector_geometry",
        "alter_conformational_preference",
        "alter_ring_strain"
      ],
      "tradeoff_watchlist": [
        "Unwanted change in substituent vectors",
        "New conformational heterogeneity",
        "Ring strain or synthetic accessibility",
        "Loss of a preferred bound conformation"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "cyclopentyl core bearing two retained substituent vectors",
          "to": "cyclohexyl core bearing the corresponding substituent vectors"
        }
      ],
      "enumeration_variants": [
        "one-atom ring contraction",
        "one-atom ring expansion"
      ]
    },
    {
      "strategy_id": "GMCT_002",
      "strategy_name": "Local cyclization and decyclization",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "local_cyclicity_editing",
      "required_motif": [
        "A nonmacrocyclic local segment with two atoms that can be connected into a chemically reasonable ring, or an existing small/medium ring that can be opened while retaining the relevant attachment map"
      ],
      "edit_instruction": "Change local cyclicity by connecting two atoms within a nonmacrocyclic region, with the reverse decyclization treated as movement along the same structural axis while retaining the key pharmacophoric attachments.",
      "property_liability_or_mechanism": [
        "Useful for testing whether local flexibility, entropic preorganization, or cyclic presentation of substituents is important"
      ],
      "allowed_modification_scope": [
        "ring_system",
        "linker",
        "side_chain"
      ],
      "applicable_when": [
        "A plausible tether can be closed without crossing an essential pharmacophore",
        "The corresponding open form can preserve the same major connection pattern"
      ],
      "preserve_constraints": [
        "Identity of essential endpoint groups",
        "Overall pharmacophore connectivity",
        "Required formal charge"
      ],
      "expected_directional_changes": [
        "alter_cyclicity",
        "alter_rotatable_bond_count",
        "alter_molecular_shape",
        "alter_conformational_ensemble"
      ],
      "tradeoff_watchlist": [
        "Geometric mismatch after closure",
        "Strain",
        "Loss of productive flexibility",
        "Additional synthetic complexity"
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
        "small-ring closure",
        "reverse ring opening"
      ]
    },
    {
      "strategy_id": "GMCT_003",
      "strategy_name": "Ring-junction topology editing",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "ring_junction_topology_editing",
      "required_motif": [
        "A ring-containing core with available atoms or substituent-bearing positions from which an additional ring relationship can be constructed"
      ],
      "edit_instruction": "Reconfigure ring-junction topology through annulation around a retained core; enumerate fused, bridged, and spiro junction classes only where the original pharmacophoric vectors can be meaningfully mapped.",
      "property_liability_or_mechanism": [
        "Useful when the core is too flexible or planar, when a three-dimensional pocket volume is available, or when exit-vector organization needs to be changed"
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "The target-facing groups can survive substantial local topology change",
        "The series tolerates exploration of a new ring junction and molecular shape"
      ],
      "preserve_constraints": [
        "Essential target-interacting substituents",
        "Approximate pharmacophore-vector relationships",
        "Unedited stereochemical requirements"
      ],
      "expected_directional_changes": [
        "alter_ring_junction_topology",
        "alter_molecular_shape",
        "alter_rigidity",
        "alter_three_dimensionality"
      ],
      "tradeoff_watchlist": [
        "Large shape displacement",
        "Unintended stereochemical complexity",
        "Higher synthetic cost",
        "Loss of conformational adaptability"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "monocyclic cyclohexyl core",
          "to": "fused bicyclic decalin-like core retaining analogous outward substituent vectors"
        }
      ],
      "enumeration_variants": [
        "fused junction",
        "bridged junction",
        "spiro junction"
      ]
    },
    {
      "strategy_id": "GMCT_004",
      "strategy_name": "Ring saturation and aromaticity editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "ring_saturation_editing",
      "required_motif": [
        "An aromatic, partially saturated, or saturated ring whose substitution pattern can be retained across a change in saturation state"
      ],
      "edit_instruction": "Change the saturation and aromaticity state of a ring while preserving the intended attachment pattern and testing the resulting change in shape rather than assuming a preferred direction.",
      "property_liability_or_mechanism": [
        "Useful for interrogating planarity, aromatic interactions, Fsp3, three-dimensionality, and aromatic metabolic liabilities",
        "Can distinguish requirements for aromatic electronics from requirements for gross substituent geometry"
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "Aromaticity is not known to be an indispensable interaction feature",
        "A saturated or partially saturated analogue can reproduce relevant attachment vectors sufficiently well"
      ],
      "preserve_constraints": [
        "Substituent identities",
        "Connectivity of key pharmacophoric groups",
        "Required stereochemical relationships created by saturation"
      ],
      "expected_directional_changes": [
        "alter_saturation_state",
        "alter_aromaticity",
        "alter_Fsp3",
        "alter_molecular_shape",
        "alter_planarity"
      ],
      "tradeoff_watchlist": [
        "Loss of aromatic stacking or electronic complementarity",
        "New stereocenters",
        "Higher conformational complexity",
        "Different lipophilicity or metabolic behavior"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "1,4-disubstituted phenyl ring",
          "to": "correspondingly substituted cyclohexyl ring"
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
      "primary_edit_type": "ring_atom_identity_editing",
      "required_motif": [
        "A carbocycle or heterocycle in which one ring atom can be exchanged without changing ring size or the external substitution map"
      ],
      "edit_instruction": "Change the identity of one ring atom while retaining ring size, ring connectivity, substituent positions, and approximate exit vectors.",
      "property_liability_or_mechanism": [
        "Useful for probing local electronics, hydrogen-bond acceptance, dipole, polarity, basicity, and heteroatom-specific interactions"
      ],
      "allowed_modification_scope": [
        "ring_system",
        "scaffold_core"
      ],
      "applicable_when": [
        "The ring framework remains chemically viable after the atom exchange",
        "The desired analogue preserves the same external attachment topology"
      ],
      "preserve_constraints": [
        "Ring size",
        "External substituent map",
        "Essential stereochemistry",
        "Critical nonedited pharmacophoric groups"
      ],
      "expected_directional_changes": [
        "alter_ring_atom_identity",
        "alter_hydrogen_bond_pattern",
        "alter_local_polarity",
        "alter_electronics",
        "alter_ionization"
      ],
      "tradeoff_watchlist": [
        "Unexpected tautomerism",
        "Changed protonation state",
        "Loss or creation of a target-facing hydrogen bond",
        "Altered metabolic chemistry"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "phenyl ring",
          "to": "pyridyl ring with the same external substitution pattern"
        },
        {
          "from": "morpholine-like ring oxygen",
          "to": "corresponding aza analogue at the same ring position"
        }
      ],
      "enumeration_variants": [
        "carbon-to-nitrogen aza scan",
        "heteroatom-to-heteroatom exchange"
      ]
    },
    {
      "strategy_id": "GMCT_006",
      "strategy_name": "Linker-length modulation",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "linker_length_editing",
      "required_motif": [
        "Two retained molecular regions connected by a linker whose atom count can be changed without redefining the regions themselves"
      ],
      "edit_instruction": "Homologate or shorten the linker by a small number of atoms while preserving the identities of both linked regions and the linker attachment points.",
      "property_liability_or_mechanism": [
        "Useful when inter-pharmacophore distance, reach into a pocket, or linker entropy may be limiting"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "Both endpoint fragments are independently worth retaining",
        "Small changes in their separation can be synthesized and meaningfully compared"
      ],
      "preserve_constraints": [
        "Endpoint identities",
        "Endpoint attachment atoms",
        "Essential formal charges",
        "Linker composition unless length is the intended variable"
      ],
      "expected_directional_changes": [
        "modulate_linker_length",
        "alter_pharmacophore_spacing",
        "alter_rotatable_bond_count",
        "alter_conformational_reach"
      ],
      "tradeoff_watchlist": [
        "Loss of optimal endpoint geometry",
        "Added flexibility after homologation",
        "Steric compression after shortening",
        "Changed molecular size"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "pharmacophore-A–CH2–CH2–pharmacophore-B",
          "to": "pharmacophore-A–CH2–CH2–CH2–pharmacophore-B"
        }
      ],
      "enumeration_variants": [
        "one-atom homologation",
        "one-atom shortening"
      ]
    },
    {
      "strategy_id": "GMCT_007",
      "strategy_name": "Linker-composition editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "linker_composition_editing",
      "required_motif": [
        "A defined linker joining two retained regions with sufficient tolerance for atom or functional-unit replacement inside the linker"
      ],
      "edit_instruction": "Change the atom or functional-unit composition within an existing linker while maintaining endpoint identities and approximate linker span.",
      "property_liability_or_mechanism": [
        "Useful for altering local polarity, hydrogen bonding, electronics, metabolic susceptibility, and linker solvation without primarily changing endpoint spacing"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "Endpoint geometry can remain approximately comparable after the composition change",
        "The linker itself is not an indispensable target-recognition motif"
      ],
      "preserve_constraints": [
        "Endpoint identities",
        "Endpoint attachment positions",
        "Approximate linker length",
        "Essential pharmacophoric groups outside the linker"
      ],
      "expected_directional_changes": [
        "alter_linker_composition",
        "alter_local_polarity",
        "alter_hydrogen_bond_pattern",
        "alter_linker_electronics"
      ],
      "tradeoff_watchlist": [
        "Changed linker geometry",
        "New protonation or tautomerism",
        "Unexpected metabolic soft spots",
        "Changed permeability or solvation"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "A–CH2–CH2–B",
          "to": "A–CH2–O–B"
        }
      ],
      "enumeration_variants": [
        "carbon-to-heteroatom linker replacement",
        "neutral functional-unit replacement at similar span"
      ]
    },
    {
      "strategy_id": "GMCT_008",
      "strategy_name": "Linker geometry and rigidity editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "linker_geometry_rigidity_editing",
      "required_motif": [
        "A linker whose internal bond geometry or rotational freedom materially controls the relationship between two retained regions"
      ],
      "edit_instruction": "Change internal linker geometry and rotational freedom while preserving endpoint identities and approximate endpoint separation.",
      "property_liability_or_mechanism": [
        "Useful when a flexible linker samples many unproductive arrangements or when a particular relative vector relationship is hypothesized"
      ],
      "allowed_modification_scope": [
        "linker"
      ],
      "applicable_when": [
        "A plausible preferred endpoint geometry is known or can be tested",
        "The rigidified analogue does not obligatorily distort essential interactions"
      ],
      "preserve_constraints": [
        "Endpoint identities",
        "Endpoint attachment positions",
        "Approximate endpoint separation",
        "Required alkene stereochemistry when introduced"
      ],
      "expected_directional_changes": [
        "alter_linker_geometry",
        "alter_rotational_freedom",
        "alter_exit_vector_geometry",
        "alter_conformational_ensemble"
      ],
      "tradeoff_watchlist": [
        "Locking an incorrect conformation",
        "Loss of induced-fit flexibility",
        "Geometry changes larger than intended",
        "Synthetic difficulty"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "A–CH2–CH2–B",
          "to": "A–CH=CH–B with defined alkene geometry"
        }
      ],
      "enumeration_variants": [
        "alkane-to-alkene constraint",
        "alkane-to-alkyne constraint",
        "small-ring-constrained linker"
      ]
    },
    {
      "strategy_id": "GMCT_009",
      "strategy_name": "Substituent steric-occupancy editing",
      "strategy_tier": "core",
      "evidence_basis": "matched_molecular_pair_statistical_evidence",
      "primary_edit_type": "substituent_size_shape_editing",
      "required_motif": [
        "A defined substituent site on a retained core that can tolerate local addition, deletion, homologation, or branching changes"
      ],
      "edit_instruction": "Vary local substituent steric occupancy and shape at one attachment site while keeping the core and attachment position fixed.",
      "property_liability_or_mechanism": [
        "Useful for filling or vacating local pocket volume, shielding a metabolic site, probing hydrophobic contacts, or testing steric control of conformation"
      ],
      "allowed_modification_scope": [
        "side_chain",
        "non_core_substituent"
      ],
      "applicable_when": [
        "The substituent is not itself an invariant pharmacophoric group",
        "A local SAR scan can be interpreted without simultaneous core changes"
      ],
      "preserve_constraints": [
        "Core identity",
        "Substituent attachment position",
        "Other pharmacophoric substituents"
      ],
      "expected_directional_changes": [
        "alter_local_steric_occupancy",
        "alter_substituent_shape",
        "alter_local_hydrophobic_surface",
        "alter_local_conformational_bias"
      ],
      "tradeoff_watchlist": [
        "Steric clash",
        "Unproductive lipophilicity increase",
        "Loss of ligand efficiency",
        "New metabolic pathways"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "core–H",
          "to": "core–CH3 at the same attachment site"
        },
        {
          "from": "core–isopropyl",
          "to": "core–tert-butyl"
        }
      ],
      "enumeration_variants": [
        "hydrogen-to-small-alkyl scan",
        "branching scan",
        "substituent deletion",
        "shape-matched compact substituent scan"
      ]
    },
    {
      "strategy_id": "GMCT_010",
      "strategy_name": "Substituent-position and exit-vector editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "attachment_position_editing",
      "required_motif": [
        "A core possessing multiple constitutionally accessible attachment positions for the same retained substituent"
      ],
      "edit_instruction": "Move a retained substituent among chemically allowed attachment positions on the same core while keeping substituent identity and the remainder of the scaffold fixed.",
      "property_liability_or_mechanism": [
        "Useful when the correct exit vector, pocket trajectory, steric relationship, or intramolecular geometry is uncertain"
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "non_core_substituent"
      ],
      "applicable_when": [
        "Positional isomers can be made without changing the intended core identity",
        "The target-facing substituent is worth retaining while its vector is uncertain"
      ],
      "preserve_constraints": [
        "Substituent identity",
        "Core identity",
        "Other attachment positions",
        "Formal charge and stereochemistry unless directly affected"
      ],
      "expected_directional_changes": [
        "alter_attachment_geometry",
        "alter_exit_vector_orientation",
        "alter_intramolecular_distance_relationships"
      ],
      "tradeoff_watchlist": [
        "Loss of an essential vector",
        "Creation of steric clash",
        "Changed local electronics in heteroaromatic systems",
        "Different regioisomer synthesis burden"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "para-substituted phenyl analogue",
          "to": "meta-substituted phenyl analogue with the same substituent"
        }
      ],
      "enumeration_variants": [
        "ortho/meta/para walk on an aryl core",
        "heteroaryl positional scan"
      ]
    },
    {
      "strategy_id": "GMCT_011",
      "strategy_name": "Functional-group interconversion",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "functional_group_identity_editing",
      "required_motif": [
        "A local functional group whose chemical identity can be changed while leaving the surrounding carbon skeleton substantially intact"
      ],
      "edit_instruction": "Interconvert a local functional group while preserving the surrounding molecular skeleton and explicitly reassessing any pharmacophoric role that the original group served.",
      "property_liability_or_mechanism": [
        "Useful for probing oxidation state, reactivity, chemical stability, hydrogen bonding, polarity, and metabolic susceptibility"
      ],
      "allowed_modification_scope": [
        "side_chain",
        "non_core_substituent",
        "linker"
      ],
      "applicable_when": [
        "The local group is chemically editable without requiring a scaffold redesign",
        "Changing its interaction pattern is an intended experiment rather than an accidental consequence"
      ],
      "preserve_constraints": [
        "Surrounding skeletal connectivity",
        "Unedited pharmacophoric groups",
        "Attachment position"
      ],
      "expected_directional_changes": [
        "alter_functional_group_identity",
        "alter_oxidation_state",
        "alter_hydrogen_bond_pattern",
        "alter_local_polarity",
        "alter_chemical_reactivity"
      ],
      "tradeoff_watchlist": [
        "Loss of a required interaction",
        "New chemical instability",
        "Changed ionization",
        "Unintended covalent reactivity"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "primary alcohol, –CH2OH",
          "to": "aldehyde, –CHO"
        }
      ],
      "enumeration_variants": [
        "alcohol/carbonyl oxidation-state series",
        "ester/amide-type local functional-group series"
      ]
    },
    {
      "strategy_id": "GMCT_012",
      "strategy_name": "Local bioisosteric replacement",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "bioisosteric_replacement",
      "required_motif": [
        "A local atom, functional group, heterocycle, or ring motif with an identifiable recognition, spacing, electronic, or physicochemical role that can be mimicked by a nonidentical surrogate"
      ],
      "edit_instruction": "Replace one local motif with a nonidentical surrogate chosen to preserve its essential functional role and attachment geometry while deliberately allowing secondary properties to change.",
      "property_liability_or_mechanism": [
        "Useful for retaining a required pharmacophoric role while changing acidity, hydrogen bonding, electronics, shape, metabolic stability, or local physicochemical behavior"
      ],
      "allowed_modification_scope": [
        "ring_system",
        "linker",
        "side_chain",
        "non_core_substituent"
      ],
      "applicable_when": [
        "The original motif has a reasonably defined functional role",
        "A surrogate can reproduce the critical interaction or vector relationship closely enough to constitute a meaningful test"
      ],
      "preserve_constraints": [
        "Essential pharmacophoric role",
        "Required attachment count",
        "Approximate exit vectors",
        "Critical target-facing geometry"
      ],
      "expected_directional_changes": [
        "alter_local_isostere_identity",
        "alter_local_electronics",
        "alter_local_polarity",
        "alter_hydrogen_bond_pattern",
        "alter_shape_while_preserving_functional_role"
      ],
      "tradeoff_watchlist": [
        "False isosterism in the relevant environment",
        "Changed tautomerism or ionization",
        "Geometric mismatch",
        "Unexpected lipophilicity or solvation change"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "carboxylic acid, –CO2H",
          "to": "tetrazole acid surrogate"
        },
        {
          "from": "amide linkage, –CONH–",
          "to": "appropriately substituted 1,2,3-triazole amide surrogate"
        },
        {
          "from": "phenyl spacer",
          "to": "vector-matched saturated bicyclic arene surrogate"
        },
        {
          "from": "C–H at a selected local site",
          "to": "C–F at the same site"
        }
      ],
      "enumeration_variants": [
        "acid bioisostere series",
        "amide bioisostere series",
        "aromatic-ring bioisostere series",
        "heterocycle bioisostere series",
        "hydrogen-to-fluorine micro-bioisostere"
      ]
    },
    {
      "strategy_id": "GMCT_013",
      "strategy_name": "Hydrogen-bond donor/acceptor pattern editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "hydrogen_bond_pattern_editing",
      "required_motif": [
        "One or more local heteroatom-containing groups whose intermolecular donor/acceptor behavior can be changed without requiring a whole-scaffold replacement"
      ],
      "edit_instruction": "Change the presence, strength, or placement of intermolecular hydrogen-bond donors and acceptors while retaining the intended skeleton and separately tracking any induced ionization change.",
      "property_liability_or_mechanism": [
        "Useful when target recognition, desolvation, exposed polarity, permeability, or nonspecific polar interactions appear sensitive to hydrogen bonding"
      ],
      "allowed_modification_scope": [
        "side_chain",
        "linker",
        "ring_system",
        "non_core_substituent"
      ],
      "applicable_when": [
        "The relevant donor or acceptor is not already established as indispensable",
        "An edit can isolate hydrogen-bond-pattern changes with tolerable collateral structural change"
      ],
      "preserve_constraints": [
        "Core connectivity",
        "Essential nonedited pharmacophoric atoms",
        "Formal charge when ionization is not the intended variable"
      ],
      "expected_directional_changes": [
        "alter_hydrogen_bond_pattern",
        "alter_local_polarity",
        "alter_polar_surface_exposure"
      ],
      "tradeoff_watchlist": [
        "Loss of a required target hydrogen bond",
        "Compensating change in pKa",
        "Changed solvation penalty",
        "Unexpected intramolecular hydrogen bonding"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "secondary amide, –CONH–",
          "to": "N-methyl amide, –CONMe–, removing the amide N–H donor"
        }
      ],
      "enumeration_variants": [
        "donor deletion",
        "acceptor deletion",
        "donor/acceptor relocation",
        "hydrogen-bond-strength attenuation"
      ]
    },
    {
      "strategy_id": "GMCT_014",
      "strategy_name": "Ionization and pKa tuning",
      "strategy_tier": "core",
      "evidence_basis": "mechanistic_rationale",
      "primary_edit_type": "ionization_editing",
      "required_motif": [
        "An ionizable center, or a potential ionizable center whose protonation equilibrium can be shifted by a bounded structural/electronic modification"
      ],
      "edit_instruction": "Tune protonation equilibria by changing the electronic environment or chemical identity around an ionizable center while preserving the broader pharmacophore.",
      "property_liability_or_mechanism": [
        "Useful when charge state at assay, physiological, or compartmental pH is implicated in solubility, permeability, binding, distribution, or clearance",
        "Separates protonation-state design from generic polarity reduction"
      ],
      "allowed_modification_scope": [
        "ring_system",
        "linker",
        "side_chain",
        "non_core_substituent"
      ],
      "applicable_when": [
        "A relevant ionization site can be identified",
        "The desired pKa shift is compatible with retaining the target interaction mechanism"
      ],
      "preserve_constraints": [
        "Essential pharmacophoric geometry",
        "Required charge interaction when known",
        "Core connectivity unless the ionizable motif itself is being replaced"
      ],
      "expected_directional_changes": [
        "alter_ionization_state_distribution",
        "shift_pKa",
        "alter_pH_dependent_logD",
        "alter_pH_dependent_solubility"
      ],
      "tradeoff_watchlist": [
        "Loss of ionic target interaction",
        "Reduced permeability from excessive ionization",
        "Reduced solubility from excessive neutralization",
        "Changed transporter or off-target recognition"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "piperidine basic center",
          "to": "morpholine analogue with attenuated basicity"
        }
      ],
      "enumeration_variants": [
        "electron-withdrawing substitution near a base",
        "electron-donating substitution near an acid",
        "heteroatom substitution that shifts ring basicity"
      ]
    },
    {
      "strategy_id": "GMCT_015",
      "strategy_name": "Intramolecular hydrogen-bond engineering",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "intramolecular_hydrogen_bond_editing",
      "required_motif": [
        "A donor and acceptor that can be positioned at a geometrically plausible intramolecular hydrogen-bond distance, or an existing IMHB pair that can be disrupted"
      ],
      "edit_instruction": "Create, strengthen, weaken, or disrupt a geometrically plausible intramolecular hydrogen bond while preserving the external pharmacophore as far as possible.",
      "property_liability_or_mechanism": [
        "Useful for changing exposed polarity and conformational populations without simply deleting polar functionality",
        "May be relevant when dynamic polarity masking or preorganization is hypothesized"
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "linker",
        "side_chain"
      ],
      "applicable_when": [
        "Donor/acceptor geometry permits an intramolecular interaction in a relevant environment",
        "The internally paired groups are not both required to remain externally exposed for target binding"
      ],
      "preserve_constraints": [
        "Essential target-facing pharmacophore",
        "Required formal charge",
        "Overall connectivity outside the IMHB-forming region"
      ],
      "expected_directional_changes": [
        "alter_intramolecular_hydrogen_bond_propensity",
        "alter_exposed_polarity",
        "alter_conformational_population"
      ],
      "tradeoff_watchlist": [
        "IMHB absent in the relevant solvent or protonation state",
        "Masking of a required target interaction",
        "Reduced aqueous solvation",
        "Alternative conformers that defeat the intended interaction"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "para-hydroxybenzamide arrangement lacking a local OH···O=C closure",
          "to": "ortho-hydroxybenzamide arrangement capable of an intramolecular OH···O=C hydrogen bond"
        }
      ],
      "enumeration_variants": [
        "donor/acceptor positional relocation",
        "IMHB donor attenuation",
        "IMHB acceptor attenuation"
      ]
    },
    {
      "strategy_id": "GMCT_016",
      "strategy_name": "Stereochemical-state editing",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "stereochemical_configuration_editing",
      "required_motif": [
        "A configurationally meaningful stereogenic element whose alternative state can be synthesized, isolated, or otherwise experimentally controlled"
      ],
      "edit_instruction": "Change the configuration of a defined stereogenic element while preserving constitutional connectivity so that three-dimensional presentation is the principal edited variable.",
      "property_liability_or_mechanism": [
        "Useful when target or off-target recognition is stereodiscriminating or when stereochemistry controls the accessible conformational ensemble"
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "side_chain"
      ],
      "applicable_when": [
        "Alternative stereochemical states are configurationally stable on the relevant timescale",
        "Constitutionally identical or closely controlled stereoisomer comparisons are feasible"
      ],
      "preserve_constraints": [
        "Constitutional connectivity",
        "Functional-group identities",
        "Other stereogenic elements unless part of the intended stereochemical scan"
      ],
      "expected_directional_changes": [
        "alter_stereochemical_configuration",
        "alter_three_dimensional_presentation",
        "alter_conformational_population"
      ],
      "tradeoff_watchlist": [
        "Stereochemical interconversion",
        "Synthetic or separation difficulty",
        "Different off-target profiles",
        "Misassignment of absolute or axial configuration"
      ],
      "risk_level": "medium",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "(Sa)-configured stable biaryl atropisomer",
          "to": "(Ra)-configured atropisomer with identical constitution"
        }
      ],
      "enumeration_variants": [
        "configurational inversion at a stable stereogenic element",
        "diastereomeric scan when multiple stereogenic elements are present"
      ]
    },
    {
      "strategy_id": "GMCT_017",
      "strategy_name": "Conformational-ensemble editing",
      "strategy_tier": "core",
      "evidence_basis": "structural_rationale",
      "primary_edit_type": "conformational_preorganization_editing",
      "required_motif": [
        "A molecule containing a flexible torsional or ring-conformational degree of freedom for which alternative conformational populations can be deliberately biased"
      ],
      "edit_instruction": "Bias the width or population of the conformational ensemble toward or away from selected geometries while preserving the essential pharmacophore and avoiding an unrelated scaffold replacement.",
      "property_liability_or_mechanism": [
        "Useful when binding requires a particular conformation, when unproductive flexibility is large, or when conformation controls exposed polarity",
        "Can test preorganization without assuming that greater rigidity is intrinsically favorable"
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "ring_system",
        "linker",
        "side_chain"
      ],
      "applicable_when": [
        "A meaningful flexible degree of freedom has been identified",
        "A bounded edit can shift its conformational population without destroying the pharmacophore"
      ],
      "preserve_constraints": [
        "Essential pharmacophore identities",
        "Key attachment relationships",
        "Required stereochemistry outside the conformationally edited region"
      ],
      "expected_directional_changes": [
        "alter_conformational_ensemble",
        "alter_rigidity",
        "alter_effective_rotational_freedom",
        "alter_molecular_shape"
      ],
      "tradeoff_watchlist": [
        "Preorganization into the wrong geometry",
        "Loss of adaptive binding",
        "Changed solubility from altered crystal packing",
        "Added synthetic complexity"
      ],
      "risk_level": "medium",
      "edit_size": "medium",
      "example_edits": [
        {
          "from": "freely rotating biaryl system",
          "to": "ortho-substituted biaryl analogue with a deliberately biased torsional ensemble"
        }
      ],
      "enumeration_variants": [
        "torsional biasing",
        "local rigidification",
        "controlled conformational relaxation"
      ]
    },
    {
      "strategy_id": "GMCT_018",
      "strategy_name": "Scaffold hopping and core-topology replacement",
      "strategy_tier": "exploratory",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "scaffold_topology_replacement",
      "required_motif": [
        "A recognizable central scaffold carrying a pharmacophore whose key interaction features and vectors can be abstracted independently of the original core"
      ],
      "edit_instruction": "Replace the central scaffold with a topologically distinct framework that reproduces the essential pharmacophore geometry and attachment-vector relationships closely enough to preserve the intended mode of recognition.",
      "property_liability_or_mechanism": [
        "Useful when the original core creates liabilities that cannot be removed by local editing, or when new chemical space and differentiated topology are needed"
      ],
      "allowed_modification_scope": [
        "scaffold_core",
        "whole_molecule_when_pharmacophore_allows"
      ],
      "applicable_when": [
        "Essential interaction features are known or can be represented as a pharmacophore",
        "Large core replacement is acceptable within the project risk budget"
      ],
      "preserve_constraints": [
        "Essential pharmacophoric features",
        "Approximate three-dimensional feature geometry",
        "Required substituent vectors",
        "Known charge requirements"
      ],
      "expected_directional_changes": [
        "alter_scaffold_topology",
        "alter_molecular_shape",
        "alter_core_electronics",
        "preserve_pharmacophore_geometry_approximately"
      ],
      "tradeoff_watchlist": [
        "Loss of binding mode",
        "Unrecognized scaffold-dependent interactions",
        "Large ADME shift",
        "Substantial synthetic redevelopment"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "flat bicyclic core presenting three defined pharmacophore vectors",
          "to": "topologically distinct heterobicyclic core reproducing those three vectors"
        }
      ],
      "enumeration_variants": [
        "topology-based core hop",
        "shape/pharmacophore-matched core hop"
      ]
    },
    {
      "strategy_id": "GMCT_019",
      "strategy_name": "Molecular simplification",
      "strategy_tier": "core",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "structural_simplification",
      "required_motif": [
        "A lead containing atoms, rings, substituents, or stereochemical complexity that may not be required for the minimum functional pharmacophore"
      ],
      "edit_instruction": "Remove nonessential structural complexity in a directional pruning process while retaining the smallest set of features required for the intended pharmacology.",
      "property_liability_or_mechanism": [
        "Useful when molecular size, lipophilic burden, synthetic complexity, or poorly justified structural features have accumulated during optimization",
        "Can identify the minimum pharmacophore and expose unnecessary complexity"
      ],
      "allowed_modification_scope": [
        "whole_molecule_when_pharmacophore_allows",
        "scaffold_core",
        "ring_system",
        "side_chain",
        "non_core_substituent"
      ],
      "applicable_when": [
        "There is evidence or uncertainty that portions of the molecule are nonessential",
        "A simpler analogue can retain the critical interaction features"
      ],
      "preserve_constraints": [
        "Validated pharmacophoric groups",
        "Essential attachment vectors",
        "Required stereochemistry",
        "Known target-binding interactions"
      ],
      "expected_directional_changes": [
        "reduce_heavy_atom_count",
        "reduce_ring_or_substituent_complexity",
        "reduce_synthetic_complexity"
      ],
      "tradeoff_watchlist": [
        "Loss of potency or selectivity",
        "Loss of conformational organization",
        "Exposure of metabolic sites",
        "Removal of a seemingly silent but important interaction"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "fused bicyclic hydrophobic appendage with one target-facing substituent",
          "to": "single monocyclic ring retaining the target-facing substituent"
        }
      ],
      "enumeration_variants": [
        "substituent pruning",
        "ring deletion",
        "core truncation",
        "stereochemical-complexity reduction"
      ]
    },
    {
      "strategy_id": "GMCT_020",
      "strategy_name": "Site-selective hydrogen-to-deuterium substitution",
      "strategy_tier": "special_case",
      "evidence_basis": "medicinal_chemistry_review_precedent",
      "primary_edit_type": "isotopic_substitution",
      "required_motif": [
        "A C–H bond at a site where cleavage is plausibly involved in a kinetically important metabolic or chemical step"
      ],
      "edit_instruction": "Replace selected hydrogen atoms with deuterium at a mechanistically justified site while preserving molecular constitution and pharmacophore.",
      "property_liability_or_mechanism": [
        "Applicable when a primary kinetic isotope effect could slow a relevant C–H bond-cleavage step",
        "Most useful when the labeled step materially contributes to clearance or formation of an undesired metabolite"
      ],
      "allowed_modification_scope": [
        "side_chain",
        "non_core_substituent",
        "scaffold_core"
      ],
      "applicable_when": [
        "The metabolic or chemical pathway and likely bond-cleavage step are sufficiently characterized",
        "Isotopic substitution does not disrupt a required exchangeable proton"
      ],
      "preserve_constraints": [
        "Constitutional structure",
        "Stereochemistry",
        "Pharmacophoric atom identities",
        "Label placement at the intended nonexchangeable site"
      ],
      "expected_directional_changes": [
        "increase_deuterium_content_at_selected_C_H_sites",
        "alter_C_H_bond_cleavage_kinetics"
      ],
      "tradeoff_watchlist": [
        "Metabolic switching",
        "No effect when C–H cleavage is not rate-limiting",
        "Isotopic exchange",
        "Manufacturing and analytical complexity"
      ],
      "risk_level": "low",
      "edit_size": "small",
      "example_edits": [
        {
          "from": "metabolically oxidized –CH3 group",
          "to": "corresponding –CD3 group"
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
        "A molecule containing two tetherable sites that can be connected into a medicinally relevant macrocycle without deleting indispensable pharmacophoric elements"
      ],
      "edit_instruction": "Close a suitably tethered molecule into a macrocycle while preserving the intended target-facing pharmacophore and treating ring size and closure position as coupled conformational variables.",
      "property_liability_or_mechanism": [
        "Useful when extended or difficult binding surfaces require preorganized presentation of multiple features",
        "Can reorganize conformational populations and exposed polarity in ways not captured by ordinary small-ring closure"
      ],
      "allowed_modification_scope": [
        "whole_molecule_when_pharmacophore_allows",
        "linker",
        "scaffold_core"
      ],
      "applicable_when": [
        "Two synthetically and geometrically plausible closure sites exist",
        "The expected bound geometry is compatible with a macrocyclic path",
        "The project can tolerate beyond-rule-of-five-like conformational and permeability uncertainty when relevant"
      ],
      "preserve_constraints": [
        "Essential target-facing groups",
        "Required stereochemistry",
        "Pharmacophore ordering along the molecular framework"
      ],
      "expected_directional_changes": [
        "increase_cyclicity",
        "reduce_terminal_freedom",
        "alter_conformational_ensemble",
        "alter_exposed_polarity"
      ],
      "tradeoff_watchlist": [
        "Difficult conformational sampling",
        "Poor permeability or solubility",
        "Synthetic macrocyclization difficulty",
        "Incorrect preorganization",
        "Large molecular-weight and complexity burden"
      ],
      "risk_level": "high",
      "edit_size": "large",
      "example_edits": [
        {
          "from": "linear bifunctional molecule with two tetherable termini",
          "to": "12–16-membered macrocyclic analogue formed by connecting those termini"
        }
      ],
      "enumeration_variants": [
        "closure-site scan",
        "macrocycle-size scan",
        "tether-composition scan within the same macrocyclization design"
      ]
    }
  ]
}
```