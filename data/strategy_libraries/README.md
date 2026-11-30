# Literature sources for the final merged editing idea libraries

## Overview

This document records provenance for the five molecular editing idea
libraries under `data/strategy_libraries/`. General construction records are
listed first. For the four property-focused libraries, the editing idea–source
mappings retain the `supported_strategy_ids` assignments recorded in their
merge evidence tables. Editing idea names come from the final JSON libraries.

Bibliographic identities are checked against DOI registration metadata,
publisher records, and PubMed/Europe PMC records. Journal references use
`Authors. Full title. Journal. Year;Volume(Issue):Pages or article number.
Identifier.` Journal names are written in full; up to three authors are listed,
followed by `et al.` when there are additional authors. Preprints and book
chapters are identified and formatted for their publication type. Missing issue
numbers are omitted rather than inferred. One STAB source remains unidentified
and is explicitly marked as unresolved in its citation.

The evidence descriptions, review depths, and scientific limitations below
come from the retained merge records; bibliographic verification does not
constitute a new full-text assessment of support for every mapped operation.
The final editing idea in each of the four property-focused libraries was added
from model-internal knowledge and has no assigned literature source. Each
numbered footnote identifies a source. The Editing idea ID and Editing idea name cells span all source rows for each
editing idea. Literature citations branch into separate rows with source-specific
evidence, review depth, and limitations.

<table>
<thead>
<tr>
<th scope="col">Property key</th>
<th scope="col">Target property</th>
<th scope="col">Total editing ideas</th>
<th scope="col">Sources</th>
<th scope="col">Merge conversation</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>General</code></td>
<td>General medicinal-chemistry transformations</td>
<td>21</td>
<td>54</td>
<td><a href="https://chatgpt.com/share/6ab9cee3-7ca4-83e8-a228-72256eae493a">ChatGPT</a></td>
</tr>
<tr>
<td><code>EGFR</code></td>
<td>Wild-type EGFR inhibitory activity</td>
<td>88</td>
<td>27</td>
<td><a href="https://chatgpt.com/share/6a8273cc-2d24-83ee-b263-b94a788b2bd6">ChatGPT</a></td>
</tr>
<tr>
<td><code>TK</code></td>
<td>Tyrosine kinase inhibitory activity</td>
<td>178</td>
<td>57</td>
<td><a href="https://chatgpt.com/share/6a82747b-647c-83e8-8819-596969b4cddd">ChatGPT</a></td>
</tr>
<tr>
<td><code>STAB</code></td>
<td>Human liver microsomal metabolic stability</td>
<td>153</td>
<td>50</td>
<td><a href="https://chatgpt.com/share/6a827432-31e0-83ee-aeb9-d11cfc8dab7e">ChatGPT</a></td>
</tr>
<tr>
<td><code>PERM</code></td>
<td>Caco-2 A-to-B apparent permeability</td>
<td>174</td>
<td>36</td>
<td><a href="https://chatgpt.com/share/6a82740d-0610-83ee-a792-d253024f0c01">ChatGPT</a></td>
</tr>
</tbody>
</table>


## General

The General library was constructed from literature searches and the merging
of three independently generated research outputs. It contains 21
principle-level editing ideas in [`General.json`](General.json). Its construction
materials are available in
[`../deep_research/General/`](../deep_research/General/):

- [Research output, run 00](../deep_research/General/runs/run_00.md)
- [Research output, run 01](../deep_research/General/runs/run_01.md)
- [Research output, run 02](../deep_research/General/runs/run_02.md)
- [Research prompt](../deep_research/General/prompt.md)
- [Merge prompt](../deep_research/General/merge_prompt.md)
- [Recorded merge conversation](https://chatgpt.com/share/6ab9cee3-7ca4-83e8-a228-72256eae493a)

The final merge output assigns **54 distinct literature sources** to the
21 final editing ideas. All 54 have verified DOI-linked bibliographic records.
Only sources assigned to an editing idea are listed here. The merge records label
19 of these sources as `full-text examined`; these labels describe the merge
process rather than a new full-text review during repository preparation.

The source assignments were checked against the supplied final merge output.
Their editing idea ID union matches all 21 entries in `General.json`, with no
unknown or missing IDs. The assignments use the final merge IDs rather than
the differently numbered IDs in the individual research runs.

### Editing idea–source mapping

Each row records one final editing idea–source relationship. Evidence, review
depth, and limitations are taken from the final merge output; the editing idea
names follow `General.json`.

<table>
<thead>
<tr>
<th scope="col">Editing idea ID</th>
<th scope="col">Editing idea name</th>
<th scope="col">Literature citation</th>
<th scope="col">Evidence and support</th>
<th scope="col">Review depth</th>
<th scope="col">Limitations / notes</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="7" valign="top"><code>GMCT_001</code></td>
<td rowspan="7" valign="top">Ring-size editing</td>
<td><a href="#reference-1">[1]</a></td>
<td>The medicinal-chemistry-oriented hit-expansion rule set explicitly recognizes expansion and contraction of ring assemblies while retaining substituent context.</td>
<td>abstract/figure examined</td>
<td>Computational design-operation precedent; no universal biological or ADME outcome.</td>
</tr>
<tr>
<td><a href="#reference-2">[2]</a></td>
<td>Direct experimental contraction of saturated heterocycles supports feasibility of ring-member-count reduction on drug-relevant cyclic frameworks.</td>
<td>abstract/figure examined</td>
<td>Primarily synthetic-access evidence rather than medicinal-property direction evidence.</td>
</tr>
<tr>
<td><a href="#reference-3">[3]</a></td>
<td>Direct pyridine-to-pyrrolidine editing supplies an additional experimentally demonstrated ring-contraction implementation.</td>
<td>abstract/figure examined</td>
<td>Simultaneously changes saturation and ring size, so it does not isolate a property effect of size alone.</td>
</tr>
<tr>
<td><a href="#reference-4">[4]</a></td>
<td>Full-text review of small aliphatic rings covers ring-size variation, local cyclization, fused/bridged/spiro organization, linker constraints, and conformational preorganization.</td>
<td>full-text examined</td>
<td>Small-ring examples do not cover every macrocyclic regime and do not make rigidity or Fsp3 universally favorable.</td>
</tr>
<tr>
<td><a href="#reference-5">[5]</a></td>
<td>Full text classifies heterocycle skeletal editing by atom insertion, deletion, and substitution, supporting ring-size implementations and both carbon/heteroatom and heteroatom/heteroatom ring-atom editing.</td>
<td>full-text examined</td>
<td>Emphasis is synthetic enablement; medicinal outcomes remain series- and target-dependent.</td>
</tr>
<tr>
<td><a href="#reference-6">[6]</a></td>
<td>Ring-replacement analysis supports bounded exploration of ring size, junction topology, saturation, ring-atom identity, and substitution position.</td>
<td>abstract/figure examined</td>
<td>Empirical recommendations are ring-focused and do not imply causal improvement for a particular target.</td>
</tr>
<tr>
<td><a href="#reference-7">[7]</a></td>
<td>Review of medicinally relevant ring expansion supports the expansion direction of ring-size editing.</td>
<td>abstract/figure examined</td>
<td>Primarily synthetic-access precedent; no general optimization outcome.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>GMCT_002</code></td>
<td rowspan="4" valign="top">Local ring closure and opening</td>
<td><a href="#reference-4">[4]</a></td>
<td>Full-text review of small aliphatic rings covers ring-size variation, local cyclization, fused/bridged/spiro organization, linker constraints, and conformational preorganization.</td>
<td>full-text examined</td>
<td>Small-ring examples do not cover every macrocyclic regime and do not make rigidity or Fsp3 universally favorable.</td>
</tr>
<tr>
<td><a href="#reference-8">[8]</a></td>
<td>Full-text review supports directional molecular simplification, including ring deletion/opening and core truncation while retaining essential pharmacophoric elements.</td>
<td>full-text examined</td>
<td>Pruning can remove productive contacts or conformational control; favorable outcomes are not automatic.</td>
</tr>
<tr>
<td><a href="#reference-9">[9]</a></td>
<td>Review recognizes ordinary cyclization, annulation, and macrocyclization as distinct bounded implementations of cyclic topology design.</td>
<td>abstract/figure examined</td>
<td>Cyclization is heterogeneous and does not imply that every closure improves affinity or disposition.</td>
</tr>
<tr>
<td><a href="#reference-10">[10]</a></td>
<td>Scaffold-hopping classification recognizes ring opening/closure, heterocycle replacement, and larger topology changes as medicinal-chemistry operations.</td>
<td>abstract/figure examined</td>
<td>Classification precedent does not guarantee preservation of binding mode or activity.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>GMCT_003</code></td>
<td rowspan="5" valign="top">Ring-junction topology editing</td>
<td><a href="#reference-4">[4]</a></td>
<td>Full-text review of small aliphatic rings covers ring-size variation, local cyclization, fused/bridged/spiro organization, linker constraints, and conformational preorganization.</td>
<td>full-text examined</td>
<td>Small-ring examples do not cover every macrocyclic regime and do not make rigidity or Fsp3 universally favorable.</td>
</tr>
<tr>
<td><a href="#reference-6">[6]</a></td>
<td>Ring-replacement analysis supports bounded exploration of ring size, junction topology, saturation, ring-atom identity, and substitution position.</td>
<td>abstract/figure examined</td>
<td>Empirical recommendations are ring-focused and do not imply causal improvement for a particular target.</td>
</tr>
<tr>
<td><a href="#reference-11">[11]</a></td>
<td>Comparative analysis of planar and three-dimensional rings supports ring-junction shape diversity, saturation-associated dimensionality, and ring-based conformational organization.</td>
<td>abstract/figure examined</td>
<td>Descriptive occurrence in drugs does not establish directional benefit.</td>
</tr>
<tr>
<td><a href="#reference-9">[9]</a></td>
<td>Review recognizes ordinary cyclization, annulation, and macrocyclization as distinct bounded implementations of cyclic topology design.</td>
<td>abstract/figure examined</td>
<td>Cyclization is heterogeneous and does not imply that every closure improves affinity or disposition.</td>
</tr>
<tr>
<td><a href="#reference-12">[12]</a></td>
<td>Cheminformatics analysis supports ring-junction/topology exploration and ring-atom/heteroatom identity as meaningful ring-design variables.</td>
<td>abstract/figure examined</td>
<td>Does not predict the activity direction of a specific topology or atom edit.</td>
</tr>
<tr>
<td rowspan="7" valign="top"><code>GMCT_004</code></td>
<td rowspan="7" valign="top">Ring saturation and aromaticity editing</td>
<td><a href="#reference-13">[13]</a></td>
<td>Matched-pair analysis and direct late-stage arene saturation support aromatic-to-saturated ring-state editing and its direct effects on Fsp3, shape, and, for heteroarenes, hydrogen bonding or ionization.</td>
<td>abstract/figure examined</td>
<td>Does not establish a universally favorable direction for potency, solubility, or stability.</td>
</tr>
<tr>
<td><a href="#reference-14">[14]</a></td>
<td>Selective late-stage hydrogenation supports controlled aromatic-to-saturated ring editing and the direct increase in sp3 character.</td>
<td>abstract/figure examined</td>
<td>Primarily feasibility evidence; property improvement is not assumed.</td>
</tr>
<tr>
<td><a href="#reference-15">[15]</a></td>
<td>Full-text review of saturated C(sp3)-rich aromatic-ring surrogates supports arene bioisosterism, associated saturation/shape changes, and conformational-ensemble consequences.</td>
<td>full-text examined</td>
<td>Direct hydrogenation of a retained ring can behave differently from replacing it with a new surrogate.</td>
</tr>
<tr>
<td><a href="#reference-6">[6]</a></td>
<td>Ring-replacement analysis supports bounded exploration of ring size, junction topology, saturation, ring-atom identity, and substitution position.</td>
<td>abstract/figure examined</td>
<td>Empirical recommendations are ring-focused and do not imply causal improvement for a particular target.</td>
</tr>
<tr>
<td><a href="#reference-16">[16]</a></td>
<td>Large-set analysis supports saturation/Fsp3 and three-dimensionality as meaningful ring-state and conformational design variables.</td>
<td>abstract/figure examined</td>
<td>Observational association is not proof that saturating an individual molecule will improve development outcomes.</td>
</tr>
<tr>
<td><a href="#reference-11">[11]</a></td>
<td>Comparative analysis of planar and three-dimensional rings supports ring-junction shape diversity, saturation-associated dimensionality, and ring-based conformational organization.</td>
<td>abstract/figure examined</td>
<td>Descriptive occurrence in drugs does not establish directional benefit.</td>
</tr>
<tr>
<td><a href="#reference-17">[17]</a></td>
<td>Compound-level analysis reinforces aromatic versus aliphatic ring character as a meaningful saturation/design variable.</td>
<td>abstract/figure examined</td>
<td>Not a matched transformation and cannot establish the outcome of editing a specific ring.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>GMCT_005</code></td>
<td rowspan="5" valign="top">Ring-atom identity editing</td>
<td><a href="#reference-18">[18]</a></td>
<td>Full text constructs ChEMBL matched molecular pairs and separates one-attachment side chains, two-attachment linkers, and three-attachment scaffolds. The replacement space supports bounded ring-atom variants, linker length/composition/geometry changes, local bioisosteric replacements, and scaffold alternatives.</td>
<td>full-text examined</td>
<td>Supports enumeration and precedent for replacement families, not a universal favorable property direction for any specific replacement.</td>
</tr>
<tr>
<td><a href="#reference-5">[5]</a></td>
<td>Full text classifies heterocycle skeletal editing by atom insertion, deletion, and substitution, supporting ring-size implementations and both carbon/heteroatom and heteroatom/heteroatom ring-atom editing.</td>
<td>full-text examined</td>
<td>Emphasis is synthetic enablement; medicinal outcomes remain series- and target-dependent.</td>
</tr>
<tr>
<td><a href="#reference-6">[6]</a></td>
<td>Ring-replacement analysis supports bounded exploration of ring size, junction topology, saturation, ring-atom identity, and substitution position.</td>
<td>abstract/figure examined</td>
<td>Empirical recommendations are ring-focused and do not imply causal improvement for a particular target.</td>
</tr>
<tr>
<td><a href="#reference-12">[12]</a></td>
<td>Cheminformatics analysis supports ring-junction/topology exploration and ring-atom/heteroatom identity as meaningful ring-design variables.</td>
<td>abstract/figure examined</td>
<td>Does not predict the activity direction of a specific topology or atom edit.</td>
</tr>
<tr>
<td><a href="#reference-10">[10]</a></td>
<td>Scaffold-hopping classification recognizes ring opening/closure, heterocycle replacement, and larger topology changes as medicinal-chemistry operations.</td>
<td>abstract/figure examined</td>
<td>Classification precedent does not guarantee preservation of binding mode or activity.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>GMCT_006</code></td>
<td rowspan="5" valign="top">Linker-length editing</td>
<td><a href="#reference-18">[18]</a></td>
<td>Full text constructs ChEMBL matched molecular pairs and separates one-attachment side chains, two-attachment linkers, and three-attachment scaffolds. The replacement space supports bounded ring-atom variants, linker length/composition/geometry changes, local bioisosteric replacements, and scaffold alternatives.</td>
<td>full-text examined</td>
<td>Supports enumeration and precedent for replacement families, not a universal favorable property direction for any specific replacement.</td>
</tr>
<tr>
<td><a href="#reference-19">[19]</a></td>
<td>Matched-pair pharmaceutical data support short linker homologation, linker composition replacement, and small fixed-site substituent edits as enumerable medicinal-chemistry operations.</td>
<td>abstract/figure examined</td>
<td>Dataset trends do not prescribe the direction of any individual property response.</td>
</tr>
<tr>
<td><a href="#reference-20">[20]</a></td>
<td>Full-text matched-series analysis supports systematic small linker-length and fixed-site substituent-occupancy enumeration around a retained molecular context.</td>
<td>full-text examined</td>
<td>Transfer depends on local context and sufficient analogue history.</td>
</tr>
<tr>
<td><a href="#reference-21">[21]</a></td>
<td>Cheminformatics extraction of common replacements supports reusable linker-length, linker-composition, and functional-group-interconversion families.</td>
<td>abstract/figure examined</td>
<td>Replacement frequency is not evidence of favorable property direction.</td>
</tr>
<tr>
<td><a href="#reference-22">[22]</a></td>
<td>Linker review distinguishes length, composition, bond geometry, and conformational organization, supporting these as separate linker or ensemble-editing decisions.</td>
<td>abstract/figure examined</td>
<td>Fragment-based focus; no universal property consequences across all small-molecule programs.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>GMCT_007</code></td>
<td rowspan="4" valign="top">Linker-composition editing</td>
<td><a href="#reference-18">[18]</a></td>
<td>Full text constructs ChEMBL matched molecular pairs and separates one-attachment side chains, two-attachment linkers, and three-attachment scaffolds. The replacement space supports bounded ring-atom variants, linker length/composition/geometry changes, local bioisosteric replacements, and scaffold alternatives.</td>
<td>full-text examined</td>
<td>Supports enumeration and precedent for replacement families, not a universal favorable property direction for any specific replacement.</td>
</tr>
<tr>
<td><a href="#reference-19">[19]</a></td>
<td>Matched-pair pharmaceutical data support short linker homologation, linker composition replacement, and small fixed-site substituent edits as enumerable medicinal-chemistry operations.</td>
<td>abstract/figure examined</td>
<td>Dataset trends do not prescribe the direction of any individual property response.</td>
</tr>
<tr>
<td><a href="#reference-21">[21]</a></td>
<td>Cheminformatics extraction of common replacements supports reusable linker-length, linker-composition, and functional-group-interconversion families.</td>
<td>abstract/figure examined</td>
<td>Replacement frequency is not evidence of favorable property direction.</td>
</tr>
<tr>
<td><a href="#reference-22">[22]</a></td>
<td>Linker review distinguishes length, composition, bond geometry, and conformational organization, supporting these as separate linker or ensemble-editing decisions.</td>
<td>abstract/figure examined</td>
<td>Fragment-based focus; no universal property consequences across all small-molecule programs.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>GMCT_008</code></td>
<td rowspan="2" valign="top">Linker bond-geometry editing</td>
<td><a href="#reference-18">[18]</a></td>
<td>Full text constructs ChEMBL matched molecular pairs and separates one-attachment side chains, two-attachment linkers, and three-attachment scaffolds. The replacement space supports bounded ring-atom variants, linker length/composition/geometry changes, local bioisosteric replacements, and scaffold alternatives.</td>
<td>full-text examined</td>
<td>Supports enumeration and precedent for replacement families, not a universal favorable property direction for any specific replacement.</td>
</tr>
<tr>
<td><a href="#reference-22">[22]</a></td>
<td>Linker review distinguishes length, composition, bond geometry, and conformational organization, supporting these as separate linker or ensemble-editing decisions.</td>
<td>abstract/figure examined</td>
<td>Fragment-based focus; no universal property consequences across all small-molecule programs.</td>
</tr>
<tr>
<td rowspan="7" valign="top"><code>GMCT_009</code></td>
<td rowspan="7" valign="top">Fixed-site substituent steric-occupancy editing</td>
<td><a href="#reference-23">[23]</a></td>
<td>Analogue-series analysis supports systematic fixed-site substituent addition, deletion, size, shape, and branching exploration as one recurrent local-occupancy decision axis.</td>
<td>abstract/figure examined</td>
<td>Substituent effects remain position-, scaffold-, and endpoint-dependent.</td>
</tr>
<tr>
<td><a href="#reference-19">[19]</a></td>
<td>Matched-pair pharmaceutical data support short linker homologation, linker composition replacement, and small fixed-site substituent edits as enumerable medicinal-chemistry operations.</td>
<td>abstract/figure examined</td>
<td>Dataset trends do not prescribe the direction of any individual property response.</td>
</tr>
<tr>
<td><a href="#reference-20">[20]</a></td>
<td>Full-text matched-series analysis supports systematic small linker-length and fixed-site substituent-occupancy enumeration around a retained molecular context.</td>
<td>full-text examined</td>
<td>Transfer depends on local context and sufficient analogue history.</td>
</tr>
<tr>
<td><a href="#reference-24">[24]</a></td>
<td>Full text reviews site-dependent methyl addition as a fixed-site occupancy edit that can also reveal exit-vector/position effects and conformational bias.</td>
<td>full-text examined</td>
<td>Large “magic methyl” effects are exceptional and highly context-dependent.</td>
</tr>
<tr>
<td><a href="#reference-25">[25]</a></td>
<td>Full-text review of late-stage diversification supports local functional-group interconversion and small substituent diversification on an otherwise preserved skeleton.</td>
<td>full-text examined</td>
<td>Late-stage modification is an enablement umbrella; only the bounded edit families are credited.</td>
</tr>
<tr>
<td><a href="#reference-26">[26]</a></td>
<td>Statistical analysis of common substituent changes supports fixed-site size/shape/branching and addition/deletion scans.</td>
<td>abstract/figure examined</td>
<td>Aggregate effects are strongly context-dependent.</td>
</tr>
<tr>
<td><a href="#reference-27">[27]</a></td>
<td>Review of H-to-methyl substitution supplies a concrete fixed-site substituent-occupancy implementation.</td>
<td>abstract/figure examined</td>
<td>Methyl effects are unusually site- and series-dependent.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>GMCT_010</code></td>
<td rowspan="3" valign="top">Substituent-position and exit-vector editing</td>
<td><a href="#reference-24">[24]</a></td>
<td>Full text reviews site-dependent methyl addition as a fixed-site occupancy edit that can also reveal exit-vector/position effects and conformational bias.</td>
<td>full-text examined</td>
<td>Large “magic methyl” effects are exceptional and highly context-dependent.</td>
</tr>
<tr>
<td><a href="#reference-6">[6]</a></td>
<td>Ring-replacement analysis supports bounded exploration of ring size, junction topology, saturation, ring-atom identity, and substitution position.</td>
<td>abstract/figure examined</td>
<td>Empirical recommendations are ring-focused and do not imply causal improvement for a particular target.</td>
</tr>
<tr>
<td><a href="#reference-28">[28]</a></td>
<td>Perspective explicitly recognizes positional analogue scanning as systematic relocation of retained substituents or atom edits around a scaffold.</td>
<td>abstract/figure examined</td>
<td>Positional walks can show discontinuous, series-specific SAR.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>GMCT_011</code></td>
<td rowspan="4" valign="top">Functional-group interconversion</td>
<td><a href="#reference-29">[29]</a></td>
<td>Matched molecular pair analysis supports localized functional-group changes and accessible donor/acceptor pattern changes as interpretable molecular edits.</td>
<td>abstract/figure examined</td>
<td>The measured endpoint is binding kinetics; it does not establish a universal potency or permeability direction.</td>
</tr>
<tr>
<td><a href="#reference-25">[25]</a></td>
<td>Full-text review of late-stage diversification supports local functional-group interconversion and small substituent diversification on an otherwise preserved skeleton.</td>
<td>full-text examined</td>
<td>Late-stage modification is an enablement umbrella; only the bounded edit families are credited.</td>
</tr>
<tr>
<td><a href="#reference-21">[21]</a></td>
<td>Cheminformatics extraction of common replacements supports reusable linker-length, linker-composition, and functional-group-interconversion families.</td>
<td>abstract/figure examined</td>
<td>Replacement frequency is not evidence of favorable property direction.</td>
</tr>
<tr>
<td><a href="#reference-30">[30]</a></td>
<td>Matched-molecular-pair review supports local functional-group changes and donor/acceptor-changing edits as interpretable medicinal-chemistry operations.</td>
<td>abstract/figure examined</td>
<td>MMP effects depend on chemical context and do not set a universal property direction.</td>
</tr>
<tr>
<td rowspan="9" valign="top"><code>GMCT_012</code></td>
<td rowspan="9" valign="top">Local bioisosteric replacement</td>
<td><a href="#reference-18">[18]</a></td>
<td>Full text constructs ChEMBL matched molecular pairs and separates one-attachment side chains, two-attachment linkers, and three-attachment scaffolds. The replacement space supports bounded ring-atom variants, linker length/composition/geometry changes, local bioisosteric replacements, and scaffold alternatives.</td>
<td>full-text examined</td>
<td>Supports enumeration and precedent for replacement families, not a universal favorable property direction for any specific replacement.</td>
</tr>
<tr>
<td><a href="#reference-31">[31]</a></td>
<td>Controlled 3,3-diaryloxetane matched pairs provide bounded primary evidence for function- and geometry-seeking bioisosteric motif replacement.</td>
<td>abstract/figure examined</td>
<td>Specific to the diaryloxetane replacement family.</td>
</tr>
<tr>
<td><a href="#reference-32">[32]</a></td>
<td>The original SwissBioisostere database supplies data-driven precedent for local bioisosteric replacement and pharmacophore-aware scaffold replacement.</td>
<td>abstract/figure examined</td>
<td>Replacement occurrence does not guarantee retained activity or favorable properties.</td>
</tr>
<tr>
<td><a href="#reference-33">[33]</a></td>
<td>Full-text review explicitly treats atom, functional-group, ring, and higher-order bioisosteres, including H-to-F, and explains associated hydrogen-bond and pKa effects. It supports the complete local-bioisostere principle and bounded H-bond/pKa mechanisms.</td>
<td>full-text examined</td>
<td>Nominal isosterism is context-dependent; activity and ADME preservation cannot be assumed.</td>
</tr>
<tr>
<td><a href="#reference-34">[34]</a></td>
<td>Full-text review supports amide and peptide-bond surrogate families as bounded implementations of local bioisosteric replacement.</td>
<td>full-text examined</td>
<td>Surrogates differ materially in geometry, hydrogen bonding, polarity, stability, and electronics.</td>
</tr>
<tr>
<td><a href="#reference-15">[15]</a></td>
<td>Full-text review of saturated C(sp3)-rich aromatic-ring surrogates supports arene bioisosterism, associated saturation/shape changes, and conformational-ensemble consequences.</td>
<td>full-text examined</td>
<td>Direct hydrogenation of a retained ring can behave differently from replacing it with a new surrogate.</td>
</tr>
<tr>
<td><a href="#reference-35">[35]</a></td>
<td>Systematic experimental comparison of carboxylic acids and acid isosteres supports acid-surrogate replacement and its coupling to acidity and ionization design.</td>
<td>full-text examined</td>
<td>Acidic-motif results should not be generalized quantitatively to unrelated bioisosteres.</td>
</tr>
<tr>
<td><a href="#reference-36">[36]</a></td>
<td>Review evidence supports H-to-F as a bounded bioisosteric implementation and documents fluorine-driven changes in electronics and acid/base behavior.</td>
<td>abstract/figure examined</td>
<td>Fluorination changes several variables simultaneously and has no universal ADME or potency direction.</td>
</tr>
<tr>
<td><a href="#reference-37">[37]</a></td>
<td>Review distinguishes local bioisosteric replacement from larger scaffold hopping and supports both as separate lead-optimization decisions.</td>
<td>abstract/figure examined</td>
<td>Nominal pharmacophore preservation does not guarantee the same binding mode or activity.</td>
</tr>
<tr>
<td rowspan="6" valign="top"><code>GMCT_013</code></td>
<td rowspan="6" valign="top">Hydrogen-bond donor/acceptor pattern editing</td>
<td><a href="#reference-29">[29]</a></td>
<td>Matched molecular pair analysis supports localized functional-group changes and accessible donor/acceptor pattern changes as interpretable molecular edits.</td>
<td>abstract/figure examined</td>
<td>The measured endpoint is binding kinetics; it does not establish a universal potency or permeability direction.</td>
</tr>
<tr>
<td><a href="#reference-33">[33]</a></td>
<td>Full-text review explicitly treats atom, functional-group, ring, and higher-order bioisosteres, including H-to-F, and explains associated hydrogen-bond and pKa effects. It supports the complete local-bioisostere principle and bounded H-bond/pKa mechanisms.</td>
<td>full-text examined</td>
<td>Nominal isosterism is context-dependent; activity and ADME preservation cannot be assumed.</td>
</tr>
<tr>
<td><a href="#reference-38">[38]</a></td>
<td>Full-text review distinguishes deliberate IMHB creation/disruption from simple HBD/HBA counts and supports geometry-dependent editing of accessible hydrogen-bond patterns and internal H bonds.</td>
<td>full-text examined</td>
<td>IMHB formation depends on geometry, solvent, protonation, and competition with external interactions.</td>
</tr>
<tr>
<td><a href="#reference-39">[39]</a></td>
<td>Full-text treatment of graded hydrogen-bond donating ability supports addition, deletion, masking, or attenuation of donor behavior as an explicit edit.</td>
<td>full-text examined</td>
<td>Relationships vary with chemical environment and endpoint.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>Full-text experimental design work supports donor/acceptor pattern editing and positioned donor-acceptor pairs used to create IMHBs that change exposed polarity.</td>
<td>full-text examined</td>
<td>Bounded peptidic-small-molecule context; permeability results are not universal.</td>
</tr>
<tr>
<td><a href="#reference-30">[30]</a></td>
<td>Matched-molecular-pair review supports local functional-group changes and donor/acceptor-changing edits as interpretable medicinal-chemistry operations.</td>
<td>abstract/figure examined</td>
<td>MMP effects depend on chemical context and do not set a universal property direction.</td>
</tr>
<tr>
<td rowspan="7" valign="top"><code>GMCT_014</code></td>
<td rowspan="7" valign="top">Ionization and pKa editing</td>
<td><a href="#reference-41">[41]</a></td>
<td>Experimental stereoisomer profiling with NMR supports configurational stereochemistry editing, ionization/pKa consequences, and geometry-dependent intramolecular hydrogen bonding.</td>
<td>abstract/figure examined</td>
<td>One chemical system; used for structural and mechanistic support rather than broad quantitative generalization.</td>
</tr>
<tr>
<td><a href="#reference-33">[33]</a></td>
<td>Full-text review explicitly treats atom, functional-group, ring, and higher-order bioisosteres, including H-to-F, and explains associated hydrogen-bond and pKa effects. It supports the complete local-bioisostere principle and bounded H-bond/pKa mechanisms.</td>
<td>full-text examined</td>
<td>Nominal isosterism is context-dependent; activity and ADME preservation cannot be assumed.</td>
</tr>
<tr>
<td><a href="#reference-35">[35]</a></td>
<td>Systematic experimental comparison of carboxylic acids and acid isosteres supports acid-surrogate replacement and its coupling to acidity and ionization design.</td>
<td>full-text examined</td>
<td>Acidic-motif results should not be generalized quantitatively to unrelated bioisosteres.</td>
</tr>
<tr>
<td><a href="#reference-42">[42]</a></td>
<td>Full-text analysis establishes pKa and charge-state distribution as a distinct molecular-design variable connected to pH-dependent physicochemical behavior.</td>
<td>full-text examined</td>
<td>Does not prescribe an optimal pKa for a particular target or series.</td>
</tr>
<tr>
<td><a href="#reference-36">[36]</a></td>
<td>Review evidence supports H-to-F as a bounded bioisosteric implementation and documents fluorine-driven changes in electronics and acid/base behavior.</td>
<td>abstract/figure examined</td>
<td>Fluorination changes several variables simultaneously and has no universal ADME or potency direction.</td>
</tr>
<tr>
<td><a href="#reference-43">[43]</a></td>
<td>Full-text review supports structural/electronic tuning of acid/base behavior as an independent ionization and pKa design axis.</td>
<td>full-text examined</td>
<td>Optimal ionization depends on target, compartment, route, and exposure objective.</td>
</tr>
<tr>
<td><a href="#reference-44">[44]</a></td>
<td>Acid/base profile analysis provides mechanistic support for deliberate structural tuning of ionization.</td>
<td>abstract/figure examined</td>
<td>Supports importance and mechanism rather than a statistically general outcome for any one edit.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>GMCT_015</code></td>
<td rowspan="5" valign="top">Intramolecular hydrogen-bond engineering</td>
<td><a href="#reference-41">[41]</a></td>
<td>Experimental stereoisomer profiling with NMR supports configurational stereochemistry editing, ionization/pKa consequences, and geometry-dependent intramolecular hydrogen bonding.</td>
<td>abstract/figure examined</td>
<td>One chemical system; used for structural and mechanistic support rather than broad quantitative generalization.</td>
</tr>
<tr>
<td><a href="#reference-45">[45]</a></td>
<td>NMR measurements across OH- and NH-containing compounds support intramolecular-hydrogen-bond propensity as an experimentally measurable editable feature distinct from nominal HBD/HBA counts.</td>
<td>abstract/figure examined</td>
<td>Mechanistic physicochemical evidence, not a hit-to-lead analogue campaign or universal optimization benefit.</td>
</tr>
<tr>
<td><a href="#reference-38">[38]</a></td>
<td>Full-text review distinguishes deliberate IMHB creation/disruption from simple HBD/HBA counts and supports geometry-dependent editing of accessible hydrogen-bond patterns and internal H bonds.</td>
<td>full-text examined</td>
<td>IMHB formation depends on geometry, solvent, protonation, and competition with external interactions.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>Full-text experimental design work supports donor/acceptor pattern editing and positioned donor-acceptor pairs used to create IMHBs that change exposed polarity.</td>
<td>full-text examined</td>
<td>Bounded peptidic-small-molecule context; permeability results are not universal.</td>
</tr>
<tr>
<td><a href="#reference-46">[46]</a></td>
<td>Independent review precedent supports analysis and deliberate engineering of intramolecular hydrogen bonds as determinants of conformation and effective polarity.</td>
<td>abstract/figure examined</td>
<td>Formation and benefit require validation in the relevant environment.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>GMCT_016</code></td>
<td rowspan="2" valign="top">Configurational stereochemistry editing</td>
<td><a href="#reference-41">[41]</a></td>
<td>Experimental stereoisomer profiling with NMR supports configurational stereochemistry editing, ionization/pKa consequences, and geometry-dependent intramolecular hydrogen bonding.</td>
<td>abstract/figure examined</td>
<td>One chemical system; used for structural and mechanistic support rather than broad quantitative generalization.</td>
</tr>
<tr>
<td><a href="#reference-47">[47]</a></td>
<td>Full-text review of atropisomerism supports explicit control and enumeration of configurationally stable stereochemical states.</td>
<td>full-text examined</td>
<td>Examples center on axial stereochemistry; quantitative effects do not transfer automatically to other stereogenic elements.</td>
</tr>
<tr>
<td rowspan="8" valign="top"><code>GMCT_017</code></td>
<td rowspan="8" valign="top">Conformational-ensemble editing</td>
<td><a href="#reference-15">[15]</a></td>
<td>Full-text review of saturated C(sp3)-rich aromatic-ring surrogates supports arene bioisosterism, associated saturation/shape changes, and conformational-ensemble consequences.</td>
<td>full-text examined</td>
<td>Direct hydrogenation of a retained ring can behave differently from replacing it with a new surrogate.</td>
</tr>
<tr>
<td><a href="#reference-4">[4]</a></td>
<td>Full-text review of small aliphatic rings covers ring-size variation, local cyclization, fused/bridged/spiro organization, linker constraints, and conformational preorganization.</td>
<td>full-text examined</td>
<td>Small-ring examples do not cover every macrocyclic regime and do not make rigidity or Fsp3 universally favorable.</td>
</tr>
<tr>
<td><a href="#reference-24">[24]</a></td>
<td>Full text reviews site-dependent methyl addition as a fixed-site occupancy edit that can also reveal exit-vector/position effects and conformational bias.</td>
<td>full-text examined</td>
<td>Large “magic methyl” effects are exceptional and highly context-dependent.</td>
</tr>
<tr>
<td><a href="#reference-48">[48]</a></td>
<td>Full-text conformational analysis supports deliberate conformational-ensemble editing and the special conformational complexity of macrocycles.</td>
<td>full-text examined</td>
<td>Does not establish a universal biological advantage for macrocyclization or rigidification.</td>
</tr>
<tr>
<td><a href="#reference-16">[16]</a></td>
<td>Large-set analysis supports saturation/Fsp3 and three-dimensionality as meaningful ring-state and conformational design variables.</td>
<td>abstract/figure examined</td>
<td>Observational association is not proof that saturating an individual molecule will improve development outcomes.</td>
</tr>
<tr>
<td><a href="#reference-11">[11]</a></td>
<td>Comparative analysis of planar and three-dimensional rings supports ring-junction shape diversity, saturation-associated dimensionality, and ring-based conformational organization.</td>
<td>abstract/figure examined</td>
<td>Descriptive occurrence in drugs does not establish directional benefit.</td>
</tr>
<tr>
<td><a href="#reference-22">[22]</a></td>
<td>Linker review distinguishes length, composition, bond geometry, and conformational organization, supporting these as separate linker or ensemble-editing decisions.</td>
<td>abstract/figure examined</td>
<td>Fragment-based focus; no universal property consequences across all small-molecule programs.</td>
</tr>
<tr>
<td><a href="#reference-49">[49]</a></td>
<td>Medicinal-chemistry review explicitly supports conformational restriction and preorganization around identified flexible degrees of freedom.</td>
<td>abstract/figure examined</td>
<td>Benefit requires overlap with productive conformations.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>GMCT_018</code></td>
<td rowspan="5" valign="top">Scaffold hopping and core-topology replacement</td>
<td><a href="#reference-18">[18]</a></td>
<td>Full text constructs ChEMBL matched molecular pairs and separates one-attachment side chains, two-attachment linkers, and three-attachment scaffolds. The replacement space supports bounded ring-atom variants, linker length/composition/geometry changes, local bioisosteric replacements, and scaffold alternatives.</td>
<td>full-text examined</td>
<td>Supports enumeration and precedent for replacement families, not a universal favorable property direction for any specific replacement.</td>
</tr>
<tr>
<td><a href="#reference-32">[32]</a></td>
<td>The original SwissBioisostere database supplies data-driven precedent for local bioisosteric replacement and pharmacophore-aware scaffold replacement.</td>
<td>abstract/figure examined</td>
<td>Replacement occurrence does not guarantee retained activity or favorable properties.</td>
</tr>
<tr>
<td><a href="#reference-50">[50]</a></td>
<td>Review explicitly recognizes scaffold hopping as replacement of a central framework while seeking to retain pharmacophoric relationships.</td>
<td>abstract/figure examined</td>
<td>Scaffold definitions are representation-dependent and activity preservation is not guaranteed.</td>
</tr>
<tr>
<td><a href="#reference-10">[10]</a></td>
<td>Scaffold-hopping classification recognizes ring opening/closure, heterocycle replacement, and larger topology changes as medicinal-chemistry operations.</td>
<td>abstract/figure examined</td>
<td>Classification precedent does not guarantee preservation of binding mode or activity.</td>
</tr>
<tr>
<td><a href="#reference-37">[37]</a></td>
<td>Review distinguishes local bioisosteric replacement from larger scaffold hopping and supports both as separate lead-optimization decisions.</td>
<td>abstract/figure examined</td>
<td>Nominal pharmacophore preservation does not guarantee the same binding mode or activity.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>GMCT_019</code></td>
<td rowspan="2" valign="top">Molecular simplification</td>
<td><a href="#reference-8">[8]</a></td>
<td>Full-text review supports directional molecular simplification, including ring deletion/opening and core truncation while retaining essential pharmacophoric elements.</td>
<td>full-text examined</td>
<td>Pruning can remove productive contacts or conformational control; favorable outcomes are not automatic.</td>
</tr>
<tr>
<td><a href="#reference-51">[51]</a></td>
<td>A primary medicinal-chemistry series explicitly applies molecular simplification to shorten and simplify a lead while retaining or improving activity.</td>
<td>abstract/figure examined</td>
<td>One target and series do not establish broad property benefits.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>GMCT_020</code></td>
<td rowspan="1" valign="top">Site-selective hydrogen-to-deuterium substitution</td>
<td><a href="#reference-52">[52]</a></td>
<td>Review supports site-selective H-to-D substitution as a distinct isotope-editing axis based on kinetic isotope effects at mechanistically relevant C-H cleavage sites.</td>
<td>abstract/figure examined</td>
<td>Benefit requires the labeled cleavage to be kinetically relevant; metabolic switching can negate it.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>GMCT_021</code></td>
<td rowspan="4" valign="top">Macrocyclization</td>
<td><a href="#reference-53">[53]</a></td>
<td>A medicinal-chemistry optimization series uses macrocyclization for conformational organization, supporting macrocyclization as a lead-optimization operation.</td>
<td>abstract/figure examined</td>
<td>Series-specific and does not support ordinary local ring opening or a universal macrocycle benefit.</td>
</tr>
<tr>
<td><a href="#reference-54">[54]</a></td>
<td>Full-text review supports macrocyclization as a distinct large topology edit used in drug discovery.</td>
<td>full-text examined</td>
<td>Substantial synthetic emphasis; successful closure does not ensure favorable permeability, potency, or conformation.</td>
</tr>
<tr>
<td><a href="#reference-48">[48]</a></td>
<td>Full-text conformational analysis supports deliberate conformational-ensemble editing and the special conformational complexity of macrocycles.</td>
<td>full-text examined</td>
<td>Does not establish a universal biological advantage for macrocyclization or rigidification.</td>
</tr>
<tr>
<td><a href="#reference-9">[9]</a></td>
<td>Review recognizes ordinary cyclization, annulation, and macrocyclization as distinct bounded implementations of cyclic topology design.</td>
<td>abstract/figure examined</td>
<td>Cyclization is heterogeneous and does not imply that every closure improves affinity or disposition.</td>
</tr>
</tbody>
</table>

## EGFR

Target property: Wild-type EGFR inhibitory activity

### Editing idea–source mapping

<table>
<thead>
<tr>
<th scope="col">Editing idea ID</th>
<th scope="col">Editing idea name</th>
<th scope="col">Literature citation</th>
<th scope="col">Evidence and support</th>
<th scope="col">Review depth</th>
<th scope="col">Limitations / notes</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="4" valign="top"><code>EGFR_WT_INHIB_001</code></td>
<td rowspan="4" valign="top">Preserve Met793 hinge geometry during ATP-site core redesign</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td><a href="#reference-58">[58]</a></td>
<td>Primary medicinal-chemistry article; biochemical wild-type EGFR inhibition and a modeled Met793-compatible pose support alternate hinge chemotypes and the 2-aminopyrimidine hypothesis.</td>
<td>abstract/figure examined</td>
<td>Pose is modeled and no exact C2-H-to-C2-NH2 matched pair was verified; mutant results were not used as wild-type evidence.</td>
</tr>
<tr>
<td rowspan="6" valign="top"><code>EGFR_WT_INHIB_002</code></td>
<td rowspan="6" valign="top">Optimize the wild-type Thr790-adjacent hydrophobic vector</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-60">[60]</a></td>
<td>Primary structural article; experimental wild-type EGFR-lapatinib inactive-state complex supports alpha-C-out back-pocket accommodation and the extended benzyloxy vector.</td>
<td>abstract/figure examined</td>
<td>Structure and conformational rationale only; back-pocket growth or contraction remains series- and conformation-dependent.</td>
</tr>
<tr>
<td><a href="#reference-61">[61]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports C6 arylurea extension and pocket-facing aniline halogen installation/growth families.</td>
<td>full-text examined</td>
<td>Binding mode was modeled rather than experimentally resolved; exact matched edits were not assigned direct evidence.</td>
</tr>
<tr>
<td><a href="#reference-62">[62]</a></td>
<td>Primary structural/SAR article; purine-like inhibitor structures support a conserved Leu718/Val726/Leu844 hydrophobic-clamp size preference, including isopropyl-to-cyclopentyl growth.</td>
<td>full-text examined</td>
<td>Structures are mutant EGFR; only demonstrably conserved geometry is transferred, and mutant potency is not used as wild-type potency evidence.</td>
</tr>
<tr>
<td rowspan="9" valign="top"><code>EGFR_WT_INHIB_003</code></td>
<td rowspan="9" valign="top">Tune validated quinazoline C6 and C7 peripheral exit vectors</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-64">[64]</a></td>
<td>Primary medicinal-chemistry article; human EGFR enzyme SAR supports salicyl ortho-hydroxyl, para-CF3 placement, halogen replacement, and meta-to-para CF3 relocation.</td>
<td>full-text examined</td>
<td>Series-specific SAR; full strict matched-pair construct, ATP, and condition fields were not all available for direct-evidence assignment, and docking claims were not treated as experimental structures.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td><a href="#reference-61">[61]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports C6 arylurea extension and pocket-facing aniline halogen installation/growth families.</td>
<td>full-text examined</td>
<td>Binding mode was modeled rather than experimentally resolved; exact matched edits were not assigned direct evidence.</td>
</tr>
<tr>
<td><a href="#reference-65">[65]</a></td>
<td>Primary medicinal-chemistry article; wild-type EGFR biochemical activity supports the C6-benzamide quinazoline family.</td>
<td>abstract/figure examined</td>
<td>No verified isogenic C6-H-to-C6-benzamide matched pair with all assay conditions.</td>
</tr>
<tr>
<td><a href="#reference-66">[66]</a></td>
<td>Primary medicinal-chemistry article; low-nanomolar wild-type EGFR inhibition supports bounded C6 phenyl, thienyl, and pyridyl installation families.</td>
<td>abstract/figure examined</td>
<td>Family-level support; exact C6-H matched pairs and linkage effects were not fully verified.</td>
</tr>
<tr>
<td><a href="#reference-67">[67]</a></td>
<td>Primary medicinal-chemistry article; EGFR-active fused dioxygenated quinazoline series supports C6/C7 alkylenedioxy annulation.</td>
<td>abstract/figure examined</td>
<td>No exact open-chain-to-annulated wild-type biochemical matched pair was verified.</td>
</tr>
<tr>
<td><a href="#reference-68">[68]</a></td>
<td>Primary medicinal-chemistry article; EGFR-active morpholin-3-one-fused quinazoline series supports the bounded C6/C7 annulation operation.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; no isolated unannulated-to-annulated matched pair was verified.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_004</code></td>
<td rowspan="3" valign="top">Exploit a supported inactive-state wild-type EGFR back pocket</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-60">[60]</a></td>
<td>Primary structural article; experimental wild-type EGFR-lapatinib inactive-state complex supports alpha-C-out back-pocket accommodation and the extended benzyloxy vector.</td>
<td>abstract/figure examined</td>
<td>Structure and conformational rationale only; back-pocket growth or contraction remains series- and conformation-dependent.</td>
</tr>
<tr>
<td><a href="#reference-69">[69]</a></td>
<td>Primary structural/binding article; EGFR active/inactive conformational compatibility and hinge-region water geometry support conformation-aware polar-network editing.</td>
<td>abstract/figure examined</td>
<td>Some structures use C797S; geometry is treated as transferable, not direct wild-type inhibition evidence.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>EGFR_WT_INHIB_005</code></td>
<td rowspan="5" valign="top">Preserve productive direct and water-mediated polar networks</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-69">[69]</a></td>
<td>Primary structural/binding article; EGFR active/inactive conformational compatibility and hinge-region water geometry support conformation-aware polar-network editing.</td>
<td>abstract/figure examined</td>
<td>Some structures use C797S; geometry is treated as transferable, not direct wild-type inhibition evidence.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td><a href="#reference-70">[70]</a></td>
<td>Primary computational mechanistic article; molecular dynamics and free-energy analysis identify a defined lapatinib/ErbB binding-site water network relevant to preserving or reorganizing productive water-mediated polarity.</td>
<td>abstract/figure examined</td>
<td>Does not establish an energetically unfavorable water or a direct matched-edit potency gain.</td>
</tr>
<tr>
<td rowspan="8" valign="top"><code>EGFR_WT_INHIB_006</code></td>
<td rowspan="8" valign="top">Preorganize the EGFR-bound conformation</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-69">[69]</a></td>
<td>Primary structural/binding article; EGFR active/inactive conformational compatibility and hinge-region water geometry support conformation-aware polar-network editing.</td>
<td>abstract/figure examined</td>
<td>Some structures use C797S; geometry is treated as transferable, not direct wild-type inhibition evidence.</td>
</tr>
<tr>
<td><a href="#reference-71">[71]</a></td>
<td>Primary medicinal-chemistry article; biochemical EGFR SAR and subnanomolar examples support the thieno[2,3-d]pyrimidine ring-fusion/scaffold family and stereochemistry-sensitive preorganization.</td>
<td>abstract/figure examined</td>
<td>No exact pyrimidine-to-thienopyrimidine matched ring-fusion pair with all strict wild-type assay fields was verified.</td>
</tr>
<tr>
<td><a href="#reference-67">[67]</a></td>
<td>Primary medicinal-chemistry article; EGFR-active fused dioxygenated quinazoline series supports C6/C7 alkylenedioxy annulation.</td>
<td>abstract/figure examined</td>
<td>No exact open-chain-to-annulated wild-type biochemical matched pair was verified.</td>
</tr>
<tr>
<td><a href="#reference-68">[68]</a></td>
<td>Primary medicinal-chemistry article; EGFR-active morpholin-3-one-fused quinazoline series supports the bounded C6/C7 annulation operation.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; no isolated unannulated-to-annulated matched pair was verified.</td>
</tr>
<tr>
<td><a href="#reference-72">[72]</a></td>
<td>Primary medicinal-chemistry article; conformationally constrained EGFR inhibitor series supports linker cyclization and bounded linker-geometry optimization.</td>
<td>abstract/figure examined</td>
<td>Family-level support; exact wild-type potency deltas were not verified for every linker edit.</td>
</tr>
<tr>
<td><a href="#reference-73">[73]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports stereochemistry-sensitive side-chain preorganization and Michael-acceptor installation.</td>
<td>abstract/figure examined</td>
<td>Exact wild-type construct/conditions and isolated transformations were not fully verified; used at family level.</td>
</tr>
<tr>
<td rowspan="7" valign="top"><code>EGFR_WT_INHIB_007</code></td>
<td rowspan="7" valign="top">Scaffold-hop while preserving hinge and exit-vector geometry</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-74">[74]</a></td>
<td>Primary medicinal-chemistry article; enzymatically potent EGFR 4,6-disubstituted pyrimidines support the bounded vector-preserving pyrimidine scaffold-hop family.</td>
<td>abstract/figure examined</td>
<td>Family-level support; no exact vector-matched quinazoline-to-pyrimidine matched pair was verified.</td>
</tr>
<tr>
<td><a href="#reference-71">[71]</a></td>
<td>Primary medicinal-chemistry article; biochemical EGFR SAR and subnanomolar examples support the thieno[2,3-d]pyrimidine ring-fusion/scaffold family and stereochemistry-sensitive preorganization.</td>
<td>abstract/figure examined</td>
<td>No exact pyrimidine-to-thienopyrimidine matched ring-fusion pair with all strict wild-type assay fields was verified.</td>
</tr>
<tr>
<td><a href="#reference-75">[75]</a></td>
<td>Primary medicinal-chemistry article; biochemical wild-type EGFR inhibition supports the imidazo[1,2-a]quinoxaline bounded scaffold family.</td>
<td>abstract/figure examined</td>
<td>No matched quinazoline-to-imidazoquinoxaline pair; scaffold hopping remains a family-level heuristic.</td>
</tr>
<tr>
<td><a href="#reference-76">[76]</a></td>
<td>Primary medicinal-chemistry article; wild-type-EGFR-active hexahydroquinoline series supports partial core saturation as a bounded scaffold family.</td>
<td>abstract/figure examined</td>
<td>No exact aromatic-core-to-hexahydroquinoline biochemical matched pair was verified.</td>
</tr>
<tr>
<td><a href="#reference-58">[58]</a></td>
<td>Primary medicinal-chemistry article; biochemical wild-type EGFR inhibition and a modeled Met793-compatible pose support alternate hinge chemotypes and the 2-aminopyrimidine hypothesis.</td>
<td>abstract/figure examined</td>
<td>Pose is modeled and no exact C2-H-to-C2-NH2 matched pair was verified; mutant results were not used as wild-type evidence.</td>
</tr>
<tr>
<td rowspan="8" valign="top"><code>EGFR_WT_INHIB_008</code></td>
<td rowspan="8" valign="top">Co-optimize reversible recognition and wild-type Cys797 covalency</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-77">[77]</a></td>
<td>Primary article; wild-type EGFR TR-FRET inhibition and intact-protein adducts support acrylamide/acrylate classes and cyclic or length-tuned Cys797-linker geometry.</td>
<td>full-text examined</td>
<td>Payload-release/prodrug aspects were excluded; only direct EGFR-binding-relevant warhead and linker observations were used.</td>
</tr>
<tr>
<td><a href="#reference-78">[78]</a></td>
<td>Primary medicinal-chemistry article; experimental C797-targeting establishes vinylpyridine as a bounded alternative covalent-warhead class.</td>
<td>abstract/figure examined</td>
<td>No exact acrylamide-to-vinylpyridine wild-type biochemical matched pair was verified; use is mechanistic.</td>
</tr>
<tr>
<td><a href="#reference-79">[79]</a></td>
<td>Primary medicinal-chemistry article; fluoro-substituted olefins support alpha- and beta-fluoro tuning of EGFR-directed Michael acceptors.</td>
<td>abstract/figure examined</td>
<td>Exact wild-type parent-child biochemical comparisons were not independently verified; mapped as a warhead-family heuristic.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td><a href="#reference-73">[73]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports stereochemistry-sensitive side-chain preorganization and Michael-acceptor installation.</td>
<td>abstract/figure examined</td>
<td>Exact wild-type construct/conditions and isolated transformations were not fully verified; used at family level.</td>
</tr>
<tr>
<td><a href="#reference-81">[81]</a></td>
<td>Primary medicinal-chemistry article; defines the 3-aminopropanamide irreversible-EGFR inhibitor family.</td>
<td>abstract/figure examined</td>
<td>Available evidence is not an exact wild-type acrylamide-to-3-aminopropanamide biochemical matched edit; mechanism remains a hypothesis.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_009</code></td>
<td rowspan="3" valign="top">Tune solvent-front tails at validated EGFR exit vectors</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_010</code></td>
<td rowspan="3" valign="top">Insert quinazoline N3 into a 4-anilinoquinoline core</td>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-69">[69]</a></td>
<td>Primary structural/binding article; EGFR active/inactive conformational compatibility and hinge-region water geometry support conformation-aware polar-network editing.</td>
<td>abstract/figure examined</td>
<td>Some structures use C797S; geometry is treated as transferable, not direct wild-type inhibition evidence.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_011</code></td>
<td rowspan="2" valign="top">Relocate a hinge-core nitrogen toward Met793</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_012</code></td>
<td rowspan="1" valign="top">Install a C2 amino donor on a pyrimidine hinge core</td>
<td><a href="#reference-58">[58]</a></td>
<td>Primary medicinal-chemistry article; biochemical wild-type EGFR inhibition and a modeled Met793-compatible pose support alternate hinge chemotypes and the 2-aminopyrimidine hypothesis.</td>
<td>abstract/figure examined</td>
<td>Pose is modeled and no exact C2-H-to-C2-NH2 matched pair was verified; mutant results were not used as wild-type evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_013</code></td>
<td rowspan="1" valign="top">Replace a 4-anilinoquinazoline core with pyrrolo[3,2-d]pyrimidine</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_014</code></td>
<td rowspan="1" valign="top">Replace a 4-anilinoquinazoline core with a 4,6-disubstituted pyrimidine</td>
<td><a href="#reference-74">[74]</a></td>
<td>Primary medicinal-chemistry article; enzymatically potent EGFR 4,6-disubstituted pyrimidines support the bounded vector-preserving pyrimidine scaffold-hop family.</td>
<td>abstract/figure examined</td>
<td>Family-level support; no exact vector-matched quinazoline-to-pyrimidine matched pair was verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_015</code></td>
<td rowspan="1" valign="top">Fuse thiophene onto a pyrimidine hinge core</td>
<td><a href="#reference-71">[71]</a></td>
<td>Primary medicinal-chemistry article; biochemical EGFR SAR and subnanomolar examples support the thieno[2,3-d]pyrimidine ring-fusion/scaffold family and stereochemistry-sensitive preorganization.</td>
<td>abstract/figure examined</td>
<td>No exact pyrimidine-to-thienopyrimidine matched ring-fusion pair with all strict wild-type assay fields was verified.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_016</code></td>
<td rowspan="2" valign="top">Remove a nonproductive 3-pyridyl nitrogen from the anilino vector</td>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_017</code></td>
<td rowspan="1" valign="top">Replace quinazoline with imidazo[1,2-a]quinoxaline</td>
<td><a href="#reference-75">[75]</a></td>
<td>Primary medicinal-chemistry article; biochemical wild-type EGFR inhibition supports the imidazo[1,2-a]quinoxaline bounded scaffold family.</td>
<td>abstract/figure examined</td>
<td>No matched quinazoline-to-imidazoquinoxaline pair; scaffold hopping remains a family-level heuristic.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_018</code></td>
<td rowspan="2" valign="top">Partially saturate a quinoline-like EGFR core</td>
<td><a href="#reference-76">[76]</a></td>
<td>Primary medicinal-chemistry article; wild-type-EGFR-active hexahydroquinoline series supports partial core saturation as a bounded scaffold family.</td>
<td>abstract/figure examined</td>
<td>No exact aromatic-core-to-hexahydroquinoline biochemical matched pair was verified.</td>
</tr>
<tr>
<td><a href="#reference-58">[58]</a></td>
<td>Primary medicinal-chemistry article; biochemical wild-type EGFR inhibition and a modeled Met793-compatible pose support alternate hinge chemotypes and the 2-aminopyrimidine hypothesis.</td>
<td>abstract/figure examined</td>
<td>Pose is modeled and no exact C2-H-to-C2-NH2 matched pair was verified; mutant results were not used as wild-type evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_019</code></td>
<td rowspan="1" valign="top">Insert a distal ring nitrogen at the Thr854 water vector</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_020</code></td>
<td rowspan="1" valign="top">Relocate an aniline chlorine from C5 to C3</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_021</code></td>
<td rowspan="1" valign="top">Relocate a 3-chloro-4-fluoro pattern to 2-fluoro-3-chloro</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_022</code></td>
<td rowspan="1" valign="top">Install a second chlorine on 2-fluoro-3-chloroaniline</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_023</code></td>
<td rowspan="2" valign="top">Install chlorine at an aniline C3 pocket vector</td>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-61">[61]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports C6 arylurea extension and pocket-facing aniline halogen installation/growth families.</td>
<td>full-text examined</td>
<td>Binding mode was modeled rather than experimentally resolved; exact matched edits were not assigned direct evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_024</code></td>
<td rowspan="1" valign="top">Replace an aniline C3 chlorine with bromine</td>
<td><a href="#reference-61">[61]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports C6 arylurea extension and pocket-facing aniline halogen installation/growth families.</td>
<td>full-text examined</td>
<td>Binding mode was modeled rather than experimentally resolved; exact matched edits were not assigned direct evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_025</code></td>
<td rowspan="1" valign="top">Delete a crowded pocket-facing aniline chlorine</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_026</code></td>
<td rowspan="1" valign="top">Replace a pocket-facing aniline chlorine with ethynyl</td>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_027</code></td>
<td rowspan="2" valign="top">Install ethynyl at a gatekeeper-facing aryl carbon</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_028</code></td>
<td rowspan="2" valign="top">Contract a gatekeeper-facing ethynyl group to methyl</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-56">[56]</a></td>
<td>Primary structural article; experimental wild-type EGFR-erlotinib complex supports the canonical quinazoline hinge orientation and the aniline/ethynyl pocket vectors.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure-level examination; structural support does not prove the direction of every atom or substituent edit.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_029</code></td>
<td rowspan="1" valign="top">Branch a pocket-facing ethyl group to isopropyl</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_030</code></td>
<td rowspan="2" valign="top">Replace an N9 isopropyl hydrophobe with cyclopentyl</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-62">[62]</a></td>
<td>Primary structural/SAR article; purine-like inhibitor structures support a conserved Leu718/Val726/Leu844 hydrophobic-clamp size preference, including isopropyl-to-cyclopentyl growth.</td>
<td>full-text examined</td>
<td>Structures are mutant EGFR; only demonstrably conserved geometry is transferred, and mutant potency is not used as wild-type potency evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_031</code></td>
<td rowspan="1" valign="top">Install a 3-fluorobenzyloxy inactive-pocket extension</td>
<td><a href="#reference-60">[60]</a></td>
<td>Primary structural article; experimental wild-type EGFR-lapatinib inactive-state complex supports alpha-C-out back-pocket accommodation and the extended benzyloxy vector.</td>
<td>abstract/figure examined</td>
<td>Structure and conformational rationale only; back-pocket growth or contraction remains series- and conformation-dependent.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_032</code></td>
<td rowspan="1" valign="top">Grow a para alkoxy group to benzyloxy in the inactive back pocket</td>
<td><a href="#reference-60">[60]</a></td>
<td>Primary structural article; experimental wild-type EGFR-lapatinib inactive-state complex supports alpha-C-out back-pocket accommodation and the extended benzyloxy vector.</td>
<td>abstract/figure examined</td>
<td>Structure and conformational rationale only; back-pocket growth or contraction remains series- and conformation-dependent.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_033</code></td>
<td rowspan="1" valign="top">Contract a crowded back-pocket benzyloxy group to alkoxy</td>
<td><a href="#reference-60">[60]</a></td>
<td>Primary structural article; experimental wild-type EGFR-lapatinib inactive-state complex supports alpha-C-out back-pocket accommodation and the extended benzyloxy vector.</td>
<td>abstract/figure examined</td>
<td>Structure and conformational rationale only; back-pocket growth or contraction remains series- and conformation-dependent.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_034</code></td>
<td rowspan="1" valign="top">Install ortho hydroxyl on a 6-salicyl quinazoline substituent</td>
<td><a href="#reference-64">[64]</a></td>
<td>Primary medicinal-chemistry article; human EGFR enzyme SAR supports salicyl ortho-hydroxyl, para-CF3 placement, halogen replacement, and meta-to-para CF3 relocation.</td>
<td>full-text examined</td>
<td>Series-specific SAR; full strict matched-pair construct, ATP, and condition fields were not all available for direct-evidence assignment, and docking claims were not treated as experimental structures.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_035</code></td>
<td rowspan="1" valign="top">Install para trifluoromethyl on the 6-salicyl aryl ring</td>
<td><a href="#reference-64">[64]</a></td>
<td>Primary medicinal-chemistry article; human EGFR enzyme SAR supports salicyl ortho-hydroxyl, para-CF3 placement, halogen replacement, and meta-to-para CF3 relocation.</td>
<td>full-text examined</td>
<td>Series-specific SAR; full strict matched-pair construct, ATP, and condition fields were not all available for direct-evidence assignment, and docking claims were not treated as experimental structures.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_036</code></td>
<td rowspan="1" valign="top">Replace salicyl aryl bromine with chlorine</td>
<td><a href="#reference-64">[64]</a></td>
<td>Primary medicinal-chemistry article; human EGFR enzyme SAR supports salicyl ortho-hydroxyl, para-CF3 placement, halogen replacement, and meta-to-para CF3 relocation.</td>
<td>full-text examined</td>
<td>Series-specific SAR; full strict matched-pair construct, ATP, and condition fields were not all available for direct-evidence assignment, and docking claims were not treated as experimental structures.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_037</code></td>
<td rowspan="1" valign="top">Relocate salicyl trifluoromethyl from meta to para</td>
<td><a href="#reference-64">[64]</a></td>
<td>Primary medicinal-chemistry article; human EGFR enzyme SAR supports salicyl ortho-hydroxyl, para-CF3 placement, halogen replacement, and meta-to-para CF3 relocation.</td>
<td>full-text examined</td>
<td>Series-specific SAR; full strict matched-pair construct, ATP, and condition fields were not all available for direct-evidence assignment, and docking claims were not treated as experimental structures.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_038</code></td>
<td rowspan="2" valign="top">Install methoxy at quinazoline C7</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_039</code></td>
<td rowspan="3" valign="top">Install a matched C6 alkoxy group beside a C7 alkoxy group</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_040</code></td>
<td rowspan="1" valign="top">Extend a C6 alkoxy group to a secondary-aminoalkoxy tail</td>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_041</code></td>
<td rowspan="1" valign="top">Convert a quinazoline C6 amino group to an arylurea</td>
<td><a href="#reference-61">[61]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports C6 arylurea extension and pocket-facing aniline halogen installation/growth families.</td>
<td>full-text examined</td>
<td>Binding mode was modeled rather than experimentally resolved; exact matched edits were not assigned direct evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_042</code></td>
<td rowspan="1" valign="top">Install phenyl at quinazoline C6</td>
<td><a href="#reference-66">[66]</a></td>
<td>Primary medicinal-chemistry article; low-nanomolar wild-type EGFR inhibition supports bounded C6 phenyl, thienyl, and pyridyl installation families.</td>
<td>abstract/figure examined</td>
<td>Family-level support; exact C6-H matched pairs and linkage effects were not fully verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_043</code></td>
<td rowspan="1" valign="top">Install thienyl at quinazoline C6</td>
<td><a href="#reference-66">[66]</a></td>
<td>Primary medicinal-chemistry article; low-nanomolar wild-type EGFR inhibition supports bounded C6 phenyl, thienyl, and pyridyl installation families.</td>
<td>abstract/figure examined</td>
<td>Family-level support; exact C6-H matched pairs and linkage effects were not fully verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_044</code></td>
<td rowspan="1" valign="top">Install pyridyl at quinazoline C6</td>
<td><a href="#reference-66">[66]</a></td>
<td>Primary medicinal-chemistry article; low-nanomolar wild-type EGFR inhibition supports bounded C6 phenyl, thienyl, and pyridyl installation families.</td>
<td>abstract/figure examined</td>
<td>Family-level support; exact C6-H matched pairs and linkage effects were not fully verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_045</code></td>
<td rowspan="1" valign="top">Install benzamide at quinazoline C6</td>
<td><a href="#reference-65">[65]</a></td>
<td>Primary medicinal-chemistry article; wild-type EGFR biochemical activity supports the C6-benzamide quinazoline family.</td>
<td>abstract/figure examined</td>
<td>No verified isogenic C6-H-to-C6-benzamide matched pair with all assay conditions.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_046</code></td>
<td rowspan="1" valign="top">Install 2-methoxyethoxy at quinazoline C6</td>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_047</code></td>
<td rowspan="1" valign="top">Install 2-methoxyethoxy at quinazoline C7</td>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_048</code></td>
<td rowspan="1" valign="top">Annulate quinazoline C6 and C7 oxygen substituents into a dioxino ring</td>
<td><a href="#reference-67">[67]</a></td>
<td>Primary medicinal-chemistry article; EGFR-active fused dioxygenated quinazoline series supports C6/C7 alkylenedioxy annulation.</td>
<td>abstract/figure examined</td>
<td>No exact open-chain-to-annulated wild-type biochemical matched pair was verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_049</code></td>
<td rowspan="1" valign="top">Annulate morpholin-3-one across the quinazoline C6 and C7 edge</td>
<td><a href="#reference-68">[68]</a></td>
<td>Primary medicinal-chemistry article; EGFR-active morpholin-3-one-fused quinazoline series supports the bounded C6/C7 annulation operation.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; no isolated unannulated-to-annulated matched pair was verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_050</code></td>
<td rowspan="1" valign="top">Extend a quinazoline C7 alkoxy tail by one ethylene unit</td>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_051</code></td>
<td rowspan="1" valign="top">Shorten a quinazoline C7 alkoxy tail by one ethylene unit</td>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_052</code></td>
<td rowspan="3" valign="top">Replace a solvent-front morpholine with piperazine</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_053</code></td>
<td rowspan="3" valign="top">Install a tertiary amine on a neutral solvent-front tail</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_054</code></td>
<td rowspan="3" valign="top">Remove a tertiary amine from a solvent-front tail</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_055</code></td>
<td rowspan="3" valign="top">Replace a tertiary aminoalkyl terminus with morpholine</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_056</code></td>
<td rowspan="2" valign="top">Install terminal morpholine on a quinazoline C6 propoxy tail</td>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-57">[57]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports quinoline-to-quinazoline polarity, pyridyl-to-phenyl anilino replacement, and C6 alkoxy/aminoalkoxy extension families.</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; the assay construct and exact isolated edit conditions were not verified for every operation, and docking is not an experimental pose.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_057</code></td>
<td rowspan="2" valign="top">Install amino at quinazoline C6</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_058</code></td>
<td rowspan="2" valign="top">Replace quinazoline C6 alkoxy with amino</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_059</code></td>
<td rowspan="2" valign="top">Relocate a quinazoline alkoxy group from C6 to C7</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_060</code></td>
<td rowspan="2" valign="top">Relocate a quinazoline solvent tail from C6 to C7</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_061</code></td>
<td rowspan="1" valign="top">Branch a linear solvent-front tail</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_062</code></td>
<td rowspan="2" valign="top">Extend a quinazoline C6 alkoxy tail by one ethylene unit</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_063</code></td>
<td rowspan="2" valign="top">Shorten a quinazoline C6 alkoxy tail by one ethylene unit</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_064</code></td>
<td rowspan="3" valign="top">Delete a nonessential water-bridging ring nitrogen</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-69">[69]</a></td>
<td>Primary structural/binding article; EGFR active/inactive conformational compatibility and hinge-region water geometry support conformation-aware polar-network editing.</td>
<td>abstract/figure examined</td>
<td>Some structures use C797S; geometry is treated as transferable, not direct wild-type inhibition evidence.</td>
</tr>
<tr>
<td><a href="#reference-70">[70]</a></td>
<td>Primary computational mechanistic article; molecular dynamics and free-energy analysis identify a defined lapatinib/ErbB binding-site water network relevant to preserving or reorganizing productive water-mediated polarity.</td>
<td>abstract/figure examined</td>
<td>Does not establish an energetically unfavorable water or a direct matched-edit potency gain.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_065</code></td>
<td rowspan="3" valign="top">Relocate a water-bridging ring nitrogen to an adjacent aza position</td>
<td><a href="#reference-55">[55]</a></td>
<td>Primary structural article; experimental wild-type EGFR-TAK-285 complex defines the Met793 hinge contact, Thr854-associated water network, Thr790-adjacent pocket, and an inactive DFG-in/alpha-C-out pose.</td>
<td>full-text examined</td>
<td>Structural rationale only; it does not establish isolated matched-edit biochemical improvements, and the article also discusses HER2.</td>
</tr>
<tr>
<td><a href="#reference-69">[69]</a></td>
<td>Primary structural/binding article; EGFR active/inactive conformational compatibility and hinge-region water geometry support conformation-aware polar-network editing.</td>
<td>abstract/figure examined</td>
<td>Some structures use C797S; geometry is treated as transferable, not direct wild-type inhibition evidence.</td>
</tr>
<tr>
<td><a href="#reference-70">[70]</a></td>
<td>Primary computational mechanistic article; molecular dynamics and free-energy analysis identify a defined lapatinib/ErbB binding-site water network relevant to preserving or reorganizing productive water-mediated polarity.</td>
<td>abstract/figure examined</td>
<td>Does not establish an energetically unfavorable water or a direct matched-edit potency gain.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_066</code></td>
<td rowspan="1" valign="top">Cyclize a flexible noncovalent linker</td>
<td><a href="#reference-72">[72]</a></td>
<td>Primary medicinal-chemistry article; conformationally constrained EGFR inhibitor series supports linker cyclization and bounded linker-geometry optimization.</td>
<td>abstract/figure examined</td>
<td>Family-level support; exact wild-type potency deltas were not verified for every linker edit.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_067</code></td>
<td rowspan="1" valign="top">Shorten a noncovalent linker by one atom</td>
<td><a href="#reference-72">[72]</a></td>
<td>Primary medicinal-chemistry article; conformationally constrained EGFR inhibitor series supports linker cyclization and bounded linker-geometry optimization.</td>
<td>abstract/figure examined</td>
<td>Family-level support; exact wild-type potency deltas were not verified for every linker edit.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_068</code></td>
<td rowspan="1" valign="top">Lengthen a noncovalent linker by one atom</td>
<td><a href="#reference-72">[72]</a></td>
<td>Primary medicinal-chemistry article; conformationally constrained EGFR inhibitor series supports linker cyclization and bounded linker-geometry optimization.</td>
<td>abstract/figure examined</td>
<td>Family-level support; exact wild-type potency deltas were not verified for every linker edit.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_069</code></td>
<td rowspan="1" valign="top">Replace a nonessential linker ether oxygen with methylene</td>
<td><a href="#reference-72">[72]</a></td>
<td>Primary medicinal-chemistry article; conformationally constrained EGFR inhibitor series supports linker cyclization and bounded linker-geometry optimization.</td>
<td>abstract/figure examined</td>
<td>Family-level support; exact wild-type potency deltas were not verified for every linker edit.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_070</code></td>
<td rowspan="1" valign="top">Replace a rotatable linker bond with an E-alkene</td>
<td><a href="#reference-72">[72]</a></td>
<td>Primary medicinal-chemistry article; conformationally constrained EGFR inhibitor series supports linker cyclization and bounded linker-geometry optimization.</td>
<td>abstract/figure examined</td>
<td>Family-level support; exact wild-type potency deltas were not verified for every linker edit.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_071</code></td>
<td rowspan="1" valign="top">Invert a Cys797-warhead pyrrolidine spacer from R to S</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_072</code></td>
<td rowspan="3" valign="top">Install an S stereocenter in a geometry-controlling side chain</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-71">[71]</a></td>
<td>Primary medicinal-chemistry article; biochemical EGFR SAR and subnanomolar examples support the thieno[2,3-d]pyrimidine ring-fusion/scaffold family and stereochemistry-sensitive preorganization.</td>
<td>abstract/figure examined</td>
<td>No exact pyrimidine-to-thienopyrimidine matched ring-fusion pair with all strict wild-type assay fields was verified.</td>
</tr>
<tr>
<td><a href="#reference-73">[73]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports stereochemistry-sensitive side-chain preorganization and Michael-acceptor installation.</td>
<td>abstract/figure examined</td>
<td>Exact wild-type construct/conditions and isolated transformations were not fully verified; used at family level.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_073</code></td>
<td rowspan="1" valign="top">Contract a Cys797-warhead piperidine spacer to S-pyrrolidine</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>EGFR_WT_INHIB_074</code></td>
<td rowspan="5" valign="top">Install an E-acrylamide at a validated Cys797-facing amide vector</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-77">[77]</a></td>
<td>Primary article; wild-type EGFR TR-FRET inhibition and intact-protein adducts support acrylamide/acrylate classes and cyclic or length-tuned Cys797-linker geometry.</td>
<td>full-text examined</td>
<td>Payload-release/prodrug aspects were excluded; only direct EGFR-binding-relevant warhead and linker observations were used.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td><a href="#reference-73">[73]</a></td>
<td>Primary medicinal-chemistry article; EGFR enzyme SAR supports stereochemistry-sensitive side-chain preorganization and Michael-acceptor installation.</td>
<td>abstract/figure examined</td>
<td>Exact wild-type construct/conditions and isolated transformations were not fully verified; used at family level.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>EGFR_WT_INHIB_075</code></td>
<td rowspan="4" valign="top">Deactivate a Cys797 acrylamide to a saturated amide</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-77">[77]</a></td>
<td>Primary article; wild-type EGFR TR-FRET inhibition and intact-protein adducts support acrylamide/acrylate classes and cyclic or length-tuned Cys797-linker geometry.</td>
<td>full-text examined</td>
<td>Payload-release/prodrug aspects were excluded; only direct EGFR-binding-relevant warhead and linker observations were used.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_076</code></td>
<td rowspan="2" valign="top">Replace a Cys797-directed acrylamide with propiolamide</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_077</code></td>
<td rowspan="2" valign="top">Replace a Cys797-directed propiolamide with E-acrylamide</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_078</code></td>
<td rowspan="2" valign="top">Replace a Cys797-directed acrylamide with vinylpyridine</td>
<td><a href="#reference-78">[78]</a></td>
<td>Primary medicinal-chemistry article; experimental C797-targeting establishes vinylpyridine as a bounded alternative covalent-warhead class.</td>
<td>abstract/figure examined</td>
<td>No exact acrylamide-to-vinylpyridine wild-type biochemical matched pair was verified; use is mechanistic.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_079</code></td>
<td rowspan="2" valign="top">Alpha-fluorinate a Cys797-directed acrylamide</td>
<td><a href="#reference-79">[79]</a></td>
<td>Primary medicinal-chemistry article; fluoro-substituted olefins support alpha- and beta-fluoro tuning of EGFR-directed Michael acceptors.</td>
<td>abstract/figure examined</td>
<td>Exact wild-type parent-child biochemical comparisons were not independently verified; mapped as a warhead-family heuristic.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_080</code></td>
<td rowspan="2" valign="top">Beta-fluorinate a Cys797-directed acrylamide</td>
<td><a href="#reference-79">[79]</a></td>
<td>Primary medicinal-chemistry article; fluoro-substituted olefins support alpha- and beta-fluoro tuning of EGFR-directed Michael acceptors.</td>
<td>abstract/figure examined</td>
<td>Exact wild-type parent-child biochemical comparisons were not independently verified; mapped as a warhead-family heuristic.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>EGFR_WT_INHIB_081</code></td>
<td rowspan="2" valign="top">Replace a Cys797-directed acrylamide with 3-aminopropanamide</td>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td><a href="#reference-81">[81]</a></td>
<td>Primary medicinal-chemistry article; defines the 3-aminopropanamide irreversible-EGFR inhibitor family.</td>
<td>abstract/figure examined</td>
<td>Available evidence is not an exact wild-type acrylamide-to-3-aminopropanamide biochemical matched edit; mechanism remains a hypothesis.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>EGFR_WT_INHIB_082</code></td>
<td rowspan="4" valign="top">Replace a Cys797-directed acrylamide with acrylate</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-63">[63]</a></td>
<td>Primary article; wild-type EGFR-afatinib structure and covalent-engagement evidence support C6/C7 solvent-front vectors, Cys797-directed acrylamide geometry, and a saturated-amide comparator.</td>
<td>abstract/figure examined</td>
<td>Wild-type structure/engagement support; exact comparable parent-child biochemical values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-77">[77]</a></td>
<td>Primary article; wild-type EGFR TR-FRET inhibition and intact-protein adducts support acrylamide/acrylate classes and cyclic or length-tuned Cys797-linker geometry.</td>
<td>full-text examined</td>
<td>Payload-release/prodrug aspects were excluded; only direct EGFR-binding-relevant warhead and linker observations were used.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_083</code></td>
<td rowspan="3" valign="top">Shorten a Cys797-directed warhead linker by one atom</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-77">[77]</a></td>
<td>Primary article; wild-type EGFR TR-FRET inhibition and intact-protein adducts support acrylamide/acrylate classes and cyclic or length-tuned Cys797-linker geometry.</td>
<td>full-text examined</td>
<td>Payload-release/prodrug aspects were excluded; only direct EGFR-binding-relevant warhead and linker observations were used.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_084</code></td>
<td rowspan="3" valign="top">Lengthen a Cys797-directed warhead linker by one atom</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-77">[77]</a></td>
<td>Primary article; wild-type EGFR TR-FRET inhibition and intact-protein adducts support acrylamide/acrylate classes and cyclic or length-tuned Cys797-linker geometry.</td>
<td>full-text examined</td>
<td>Payload-release/prodrug aspects were excluded; only direct EGFR-binding-relevant warhead and linker observations were used.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_085</code></td>
<td rowspan="3" valign="top">Replace a Cys797-warhead linker ether oxygen with methylene</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-77">[77]</a></td>
<td>Primary article; wild-type EGFR TR-FRET inhibition and intact-protein adducts support acrylamide/acrylate classes and cyclic or length-tuned Cys797-linker geometry.</td>
<td>full-text examined</td>
<td>Payload-release/prodrug aspects were excluded; only direct EGFR-binding-relevant warhead and linker observations were used.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_086</code></td>
<td rowspan="3" valign="top">Branch a linear Cys797-directed warhead linker</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-77">[77]</a></td>
<td>Primary article; wild-type EGFR TR-FRET inhibition and intact-protein adducts support acrylamide/acrylate classes and cyclic or length-tuned Cys797-linker geometry.</td>
<td>full-text examined</td>
<td>Payload-release/prodrug aspects were excluded; only direct EGFR-binding-relevant warhead and linker observations were used.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>EGFR_WT_INHIB_087</code></td>
<td rowspan="3" valign="top">Cyclize a flexible Cys797-directed warhead linker</td>
<td><a href="#reference-59">[59]</a></td>
<td>Primary article; wild-type EGFR TR-FRET probe-displacement SAR, intact-protein adduct MS, covalent kinetics, and WT structures; supports aniline regiochemistry, C7 methoxy, cyclic-spacer stereochemistry/topology, and acrylamide/propiolamide/acrylate geometry.</td>
<td>full-text examined</td>
<td>TR-FRET is a binding/probe-displacement format rather than catalytic turnover; exact matched-pair values and all conditions were not complete for every mapped operation, so no direct-inhibition label was assigned.</td>
</tr>
<tr>
<td><a href="#reference-77">[77]</a></td>
<td>Primary article; wild-type EGFR TR-FRET inhibition and intact-protein adducts support acrylamide/acrylate classes and cyclic or length-tuned Cys797-linker geometry.</td>
<td>full-text examined</td>
<td>Payload-release/prodrug aspects were excluded; only direct EGFR-binding-relevant warhead and linker observations were used.</td>
</tr>
<tr>
<td><a href="#reference-80">[80]</a></td>
<td>Primary mechanistic article; establishes that reversible encounter-complex interactions and geometry materially govern useful EGFR covalent-inhibitor potency.</td>
<td>abstract/figure examined</td>
<td>Mechanistic support for bounded warhead/linker operations; not exact support for every molecular transformation.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>EGFR_WT_INHIB_088</code></td>
<td rowspan="1" valign="top">Propose a wild-type EGFR activity edit using model-internal knowledge</td>
<td>—</td>
<td>Model-internal knowledge added during the merge.</td>
<td>Not applicable</td>
<td>No literature source was assigned.</td>
</tr>
</tbody>
</table>

## TK

Target property: Tyrosine kinase inhibitory activity

### Editing idea–source mapping

<table>
<thead>
<tr>
<th scope="col">Editing idea ID</th>
<th scope="col">Editing idea name</th>
<th scope="col">Literature citation</th>
<th scope="col">Evidence and support</th>
<th scope="col">Review depth</th>
<th scope="col">Limitations / notes</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_001</code></td>
<td rowspan="3" valign="top">Rebuild hinge recognition geometry</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-84">[84]</a></td>
<td>primary article; c-MET/ALK structure-based design; 2-aminopyridine hinge/core-vector redesign and scaffold geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact parent-to-child biochemical verification was not completed for these cards</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_002</code></td>
<td rowspan="4" valign="top">Control core orientation and exit vectors</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-84">[84]</a></td>
<td>primary article; c-MET/ALK structure-based design; 2-aminopyridine hinge/core-vector redesign and scaffold geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact parent-to-child biochemical verification was not completed for these cards</td>
</tr>
<tr>
<td><a href="#reference-86">[86]</a></td>
<td>primary structural article; FGFR crystal-guided pocket and vector optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; individual small-hydrophobe transformations are supported at family/vector level</td>
</tr>
<tr>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="8" valign="top"><code>TK_INHIB_003</code></td>
<td rowspan="8" valign="top">Optimize defined pocket-facing hydrophobes</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-86">[86]</a></td>
<td>primary structural article; FGFR crystal-guided pocket and vector optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; individual small-hydrophobe transformations are supported at family/vector level</td>
</tr>
<tr>
<td><a href="#reference-92">[92]</a></td>
<td>primary full article; EphB4 biochemical SAR and X-ray binding-mode validation; pocket hydrophobe, polar-group, and solvent-facing edits</td>
<td>full-text examined</td>
<td>several SAR comparisons change more than one feature; no single-edit card was promoted to direct evidence</td>
</tr>
<tr>
<td><a href="#reference-93">[93]</a></td>
<td>primary study; kinase panel and structural interaction analysis; gatekeeper-adjacent halogen–aromatic interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; halogen effects are geometry- and kinase-dependent</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_004</code></td>
<td rowspan="5" valign="top">Balance polar interactions against desolvation</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="6" valign="top"><code>TK_INHIB_005</code></td>
<td rowspan="6" valign="top">Preorganize the ligand for its bound conformation</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-99">[99]</a></td>
<td>primary structural medicinal chemistry; seven-membered cyclization locking a BTK-bound conformation</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports cyclization/stereochemical preorganization, not every generic stereo edit.</td>
</tr>
<tr>
<td><a href="#reference-100">[100]</a></td>
<td>primary article; ALK/ROS1 structure-based macrocycle design; conformational restriction and stereodefined presentation</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; macrocyclization and stereochemical mappings are series-level rather than universal exact edits</td>
</tr>
<tr>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td><a href="#reference-101">[101]</a></td>
<td>primary article; AXL medicinal chemistry; 1,3,4-oxadiazole-containing linker/bioisostere design</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; interaction geometry is partly modeled rather than established by an experimental complex for each edit</td>
</tr>
<tr>
<td rowspan="7" valign="top"><code>TK_INHIB_006</code></td>
<td rowspan="7" valign="top">Preserve type-II DFG-out architecture while optimizing the back pocket</td>
<td><a href="#reference-102">[102]</a></td>
<td>review/structural survey; type-II head-linker-tail architecture and DFG-out pocket recognition</td>
<td>abstract/figure examined</td>
<td>Kinase-wide family support; exact back-pocket substitutions remain series- and conformation-dependent.</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-103">[103]</a></td>
<td>primary article; DFG-out tyrosine-kinase design; extended back-pocket pharmacophore and linker/pocket occupancy</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports the bounded type-II/back-pocket family rather than every exact chemical replacement</td>
</tr>
<tr>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-104">[104]</a></td>
<td>primary article; VEGFR2/RAF structure-guided DFG-out design; fused bicyclic cores and extended pocket pharmacophore</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact back-pocket replacement chemistry varies across the reported series</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_007</code></td>
<td rowspan="1" valign="top">Exploit a supported type I-half back cavity</td>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td rowspan="6" valign="top"><code>TK_INHIB_008</code></td>
<td rowspan="6" valign="top">Retain or reorganize a productive water network</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-105">[105]</a></td>
<td>primary experimental structures/binding; nitrile-engaged structured-water network in Src-family kinases</td>
<td>abstract/figure examined</td>
<td>water-network mechanism is highly context-specific; loss of a favorable water contact can reduce affinity</td>
</tr>
<tr>
<td><a href="#reference-106">[106]</a></td>
<td>primary article; Trk inhibitor water-mediated hydrogen bond to catalytic Asp</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports retention/reorganization of a structurally observed water bridge, not arbitrary water edits.</td>
</tr>
<tr>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_009</code></td>
<td rowspan="1" valign="top">Displace a structurally unfavorable bound water</td>
<td><a href="#reference-107">[107]</a></td>
<td>computational/medicinal-chemistry study; hydration-site energetics and water-displacement rationale in SRC inhibitors</td>
<td>abstract/figure examined</td>
<td>hydration energetics are model-dependent; computational support only for the directional mechanism</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_010</code></td>
<td rowspan="5" valign="top">Preserve pharmacophore vectors during scaffold hopping</td>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-84">[84]</a></td>
<td>primary article; c-MET/ALK structure-based design; 2-aminopyridine hinge/core-vector redesign and scaffold geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact parent-to-child biochemical verification was not completed for these cards</td>
</tr>
<tr>
<td><a href="#reference-104">[104]</a></td>
<td>primary article; VEGFR2/RAF structure-guided DFG-out design; fused bicyclic cores and extended pocket pharmacophore</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact back-pocket replacement chemistry varies across the reported series</td>
</tr>
<tr>
<td><a href="#reference-109">[109]</a></td>
<td>primary article; AXL scaffold design; fused-ring topology, torsional control, and rigidification</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact topology changes differ across the reported series</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_011</code></td>
<td rowspan="4" valign="top">Tune solvent-front substituents without perturbing the core pose</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-110">[110]</a></td>
<td>review; solvent-front steric and polarity design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level family support; solvent-exposed edits can affect ADME without improving biochemical binding.</td>
</tr>
<tr>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-92">[92]</a></td>
<td>primary full article; EphB4 biochemical SAR and X-ray binding-mode validation; pocket hydrophobe, polar-group, and solvent-facing edits</td>
<td>full-text examined</td>
<td>several SAR comparisons change more than one feature; no single-edit card was promoted to direct evidence</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_012</code></td>
<td rowspan="1" valign="top">Bias the hinge binder toward a binding-competent microstate</td>
<td><a href="#reference-111">[111]</a></td>
<td>primary preprint; computational kinase-inhibitor microstate analysis; binding-induced protonation/tautomer redistribution</td>
<td>abstract/figure examined</td>
<td>preprint and computational mechanism; no exact medicinal-chemistry matched pairs for the listed microstate edits</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_013</code></td>
<td rowspan="3" valign="top">Use stereochemistry to preorganize pocket-facing groups</td>
<td><a href="#reference-100">[100]</a></td>
<td>primary article; ALK/ROS1 structure-based macrocycle design; conformational restriction and stereodefined presentation</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; macrocyclization and stereochemical mappings are series-level rather than universal exact edits</td>
</tr>
<tr>
<td><a href="#reference-112">[112]</a></td>
<td>primary article; reversible BTK inhibition; cyclopropyl-amide isosteres and stereochemistry-dependent H2-pocket activity</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; stereochemical effects are pocket- and scaffold-specific</td>
</tr>
<tr>
<td><a href="#reference-109">[109]</a></td>
<td>primary article; AXL scaffold design; fused-ring topology, torsional control, and rigidification</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact topology changes differ across the reported series</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_014</code></td>
<td rowspan="3" valign="top">Hinge-core CH-to-N replacement</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-113">[113]</a></td>
<td>primary article; EGFR heterocycle SAR; 4,6-pyrimidine versus 2,4-pyrimidine/pyridine core changes</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; activity/regioisomer evidence does not prove a common binding mode for every transformation</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_015</code></td>
<td rowspan="3" valign="top">Hinge-core N-to-CH replacement</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td><a href="#reference-113">[113]</a></td>
<td>primary article; EGFR heterocycle SAR; 4,6-pyrimidine versus 2,4-pyrimidine/pyridine core changes</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; activity/regioisomer evidence does not prove a common binding mode for every transformation</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_016</code></td>
<td rowspan="2" valign="top">Hinge ring-N repositioning</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_017</code></td>
<td rowspan="2" valign="top">Reposition a heteroaryl ring nitrogen</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_018</code></td>
<td rowspan="3" valign="top">Exocyclic hinge-donor installation</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-114">[114]</a></td>
<td>primary article; reversible BTK hinge interactions involving an exocyclic amino heteroaryl motif</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports exocyclic-donor geometry as a bounded motif family.</td>
</tr>
<tr>
<td><a href="#reference-84">[84]</a></td>
<td>primary article; c-MET/ALK structure-based design; 2-aminopyridine hinge/core-vector redesign and scaffold geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact parent-to-child biochemical verification was not completed for these cards</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_019</code></td>
<td rowspan="5" valign="top">Install a 2-amino donor on a pyridine hinge core</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-114">[114]</a></td>
<td>primary article; reversible BTK hinge interactions involving an exocyclic amino heteroaryl motif</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports exocyclic-donor geometry as a bounded motif family.</td>
</tr>
<tr>
<td><a href="#reference-84">[84]</a></td>
<td>primary article; c-MET/ALK structure-based design; 2-aminopyridine hinge/core-vector redesign and scaffold geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact parent-to-child biochemical verification was not completed for these cards</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_020</code></td>
<td rowspan="3" valign="top">Exocyclic hinge-donor deletion</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_021</code></td>
<td rowspan="3" valign="top">Exocyclic hinge-donor masking</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_022</code></td>
<td rowspan="4" valign="top">Replace 7-azaindole with pyrazolo[3,4-b]pyridine</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-115">[115]</a></td>
<td>primary article; FGFR-active pyrazolo[3,4-b]pyridine hinge-core family</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; does not establish the exact 7-azaindole→pyrazolopyridine matched pair.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_023</code></td>
<td rowspan="3" valign="top">Replace 7-azaindole with indole to remove the ring acceptor</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_024</code></td>
<td rowspan="3" valign="top">Reposition aminopyridine hinge donor geometry</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_025</code></td>
<td rowspan="1" valign="top">Whole-core scaffold replacement preserving hinge vectors</td>
<td><a href="#reference-116">[116]</a></td>
<td>primary medicinal chemistry; TrkA scaffold hopping between fused hinge-binding cores</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact matched-pair assay conditions not verified</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_026</code></td>
<td rowspan="1" valign="top">Whole-core replacement</td>
<td><a href="#reference-113">[113]</a></td>
<td>primary article; EGFR heterocycle SAR; 4,6-pyrimidine versus 2,4-pyrimidine/pyridine core changes</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; activity/regioisomer evidence does not prove a common binding mode for every transformation</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_027</code></td>
<td rowspan="2" valign="top">Core ring annulation</td>
<td><a href="#reference-104">[104]</a></td>
<td>primary article; VEGFR2/RAF structure-guided DFG-out design; fused bicyclic cores and extended pocket pharmacophore</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact back-pocket replacement chemistry varies across the reported series</td>
</tr>
<tr>
<td><a href="#reference-117">[117]</a></td>
<td>primary article; AXL pyrrolo[2,3-d]pyrimidine medicinal chemistry; fused hinge-core family</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports the fused-core family, not an exact pyrimidine-to-pyrrolopyrimidine matched pair</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_028</code></td>
<td rowspan="1" valign="top">Regioisomeric core replacement</td>
<td><a href="#reference-113">[113]</a></td>
<td>primary article; EGFR heterocycle SAR; 4,6-pyrimidine versus 2,4-pyrimidine/pyridine core changes</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; activity/regioisomer evidence does not prove a common binding mode for every transformation</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_029</code></td>
<td rowspan="2" valign="top">Replace a fused imidazopyridazine with aminopyrimidine</td>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td><a href="#reference-118">[118]</a></td>
<td>primary article; BCR-ABL hinge-core scaffold replacement and ethynyl gatekeeper trajectory</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; exact parent/child assay conditions were not independently verified.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_030</code></td>
<td rowspan="2" valign="top">Scaffold hop preserving hinge pharmacophore geometry</td>
<td><a href="#reference-84">[84]</a></td>
<td>primary article; c-MET/ALK structure-based design; 2-aminopyridine hinge/core-vector redesign and scaffold geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact parent-to-child biochemical verification was not completed for these cards</td>
</tr>
<tr>
<td><a href="#reference-119">[119]</a></td>
<td>primary article; EphB4 chemotype discovery; pharmacophore-preserving scaffold replacement mechanism</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; binding mode is modeled/docking-supported rather than an exact experimental scaffold-pair structure</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_031</code></td>
<td rowspan="2" valign="top">Whole-core scaffold replacement</td>
<td><a href="#reference-84">[84]</a></td>
<td>primary article; c-MET/ALK structure-based design; 2-aminopyridine hinge/core-vector redesign and scaffold geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact parent-to-child biochemical verification was not completed for these cards</td>
</tr>
<tr>
<td><a href="#reference-119">[119]</a></td>
<td>primary article; EphB4 chemotype discovery; pharmacophore-preserving scaffold replacement mechanism</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; binding mode is modeled/docking-supported rather than an exact experimental scaffold-pair structure</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_032</code></td>
<td rowspan="1" valign="top">Core ring annulation</td>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_033</code></td>
<td rowspan="1" valign="top">Annulate a monocyclic hinge core into a fused bicyclic core</td>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_034</code></td>
<td rowspan="3" valign="top">C4-to-C5 exit-vector relocation</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_035</code></td>
<td rowspan="3" valign="top">C4-to-C6 exit-vector relocation</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_036</code></td>
<td rowspan="3" valign="top">C5-to-C6 exit-vector relocation</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_037</code></td>
<td rowspan="3" valign="top">C4 methyl installation</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_038</code></td>
<td rowspan="3" valign="top">C5 methyl installation</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_039</code></td>
<td rowspan="3" valign="top">C6 methyl installation</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_040</code></td>
<td rowspan="1" valign="top">New substituent installation at C5</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_041</code></td>
<td rowspan="1" valign="top">New substituent installation at C6</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_042</code></td>
<td rowspan="1" valign="top">New substituent installation at C7</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_043</code></td>
<td rowspan="1" valign="top">New substituent installation at C8</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_044</code></td>
<td rowspan="2" valign="top">Small-hydrophobe repositioning</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-86">[86]</a></td>
<td>primary structural article; FGFR crystal-guided pocket and vector optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; individual small-hydrophobe transformations are supported at family/vector level</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_045</code></td>
<td rowspan="2" valign="top">Existing substituent relocation C5-to-C7</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_046</code></td>
<td rowspan="2" valign="top">Existing substituent relocation C5-to-C8</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_047</code></td>
<td rowspan="2" valign="top">Existing substituent relocation C6-to-C5</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_048</code></td>
<td rowspan="1" valign="top">Existing substituent relocation C6-to-C7</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_049</code></td>
<td rowspan="1" valign="top">Existing substituent relocation C6-to-C8</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_050</code></td>
<td rowspan="1" valign="top">Existing substituent relocation C7-to-C5</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_051</code></td>
<td rowspan="1" valign="top">Existing substituent relocation C7-to-C6</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_052</code></td>
<td rowspan="1" valign="top">Existing substituent relocation C7-to-C8</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_053</code></td>
<td rowspan="1" valign="top">Existing substituent relocation C8-to-C5</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_054</code></td>
<td rowspan="1" valign="top">Existing substituent relocation C8-to-C6</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_055</code></td>
<td rowspan="1" valign="top">Existing substituent relocation C8-to-C7</td>
<td><a href="#reference-87">[87]</a></td>
<td>primary article; EGFR docking/ATP-overlay-guided positional substitution on an anilinoquinazoline core</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; C6-C8 and directed relocation cards are family-level positional-scanning heuristics rather than exact matched-pair claims</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_056</code></td>
<td rowspan="5" valign="top">Small-hydrophobe installation</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-86">[86]</a></td>
<td>primary structural article; FGFR crystal-guided pocket and vector optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; individual small-hydrophobe transformations are supported at family/vector level</td>
</tr>
<tr>
<td><a href="#reference-92">[92]</a></td>
<td>primary full article; EphB4 biochemical SAR and X-ray binding-mode validation; pocket hydrophobe, polar-group, and solvent-facing edits</td>
<td>full-text examined</td>
<td>several SAR comparisons change more than one feature; no single-edit card was promoted to direct evidence</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_057</code></td>
<td rowspan="5" valign="top">Small-hydrophobe deletion</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-86">[86]</a></td>
<td>primary structural article; FGFR crystal-guided pocket and vector optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; individual small-hydrophobe transformations are supported at family/vector level</td>
</tr>
<tr>
<td><a href="#reference-92">[92]</a></td>
<td>primary full article; EphB4 biochemical SAR and X-ray binding-mode validation; pocket hydrophobe, polar-group, and solvent-facing edits</td>
<td>full-text examined</td>
<td>several SAR comparisons change more than one feature; no single-edit card was promoted to direct evidence</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_058</code></td>
<td rowspan="1" valign="top">Hydrophobe repositioning</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_059</code></td>
<td rowspan="2" valign="top">Reposition a methyl around the core</td>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td rowspan="6" valign="top"><code>TK_INHIB_060</code></td>
<td rowspan="6" valign="top">Hydrophobe growth</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-86">[86]</a></td>
<td>primary structural article; FGFR crystal-guided pocket and vector optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; individual small-hydrophobe transformations are supported at family/vector level</td>
</tr>
<tr>
<td><a href="#reference-92">[92]</a></td>
<td>primary full article; EphB4 biochemical SAR and X-ray binding-mode validation; pocket hydrophobe, polar-group, and solvent-facing edits</td>
<td>full-text examined</td>
<td>several SAR comparisons change more than one feature; no single-edit card was promoted to direct evidence</td>
</tr>
<tr>
<td><a href="#reference-120">[120]</a></td>
<td>primary article; AXL biochemical SAR; methyl-to-larger-branched hydrophobe optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports bounded growth/branching chemistry, not a universal gatekeeper assignment</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_061</code></td>
<td rowspan="4" valign="top">Small-hydrophobe contraction</td>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-86">[86]</a></td>
<td>primary structural article; FGFR crystal-guided pocket and vector optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; individual small-hydrophobe transformations are supported at family/vector level</td>
</tr>
<tr>
<td><a href="#reference-92">[92]</a></td>
<td>primary full article; EphB4 biochemical SAR and X-ray binding-mode validation; pocket hydrophobe, polar-group, and solvent-facing edits</td>
<td>full-text examined</td>
<td>several SAR comparisons change more than one feature; no single-edit card was promoted to direct evidence</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_062</code></td>
<td rowspan="1" valign="top">Hydrophobe contraction</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_063</code></td>
<td rowspan="5" valign="top">Small-hydrophobe replacement</td>
<td><a href="#reference-83">[83]</a></td>
<td>full-text review with cocrystal survey; bidentate hinge binding, binding-mode flips, pocket-vector optimization</td>
<td>full-text examined</td>
<td>Review-level and mixed-kinase evidence; some concrete positional operations are transferable heuristics rather than exact TK matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-86">[86]</a></td>
<td>primary structural article; FGFR crystal-guided pocket and vector optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; individual small-hydrophobe transformations are supported at family/vector level</td>
</tr>
<tr>
<td><a href="#reference-92">[92]</a></td>
<td>primary full article; EphB4 biochemical SAR and X-ray binding-mode validation; pocket hydrophobe, polar-group, and solvent-facing edits</td>
<td>full-text examined</td>
<td>several SAR comparisons change more than one feature; no single-edit card was promoted to direct evidence</td>
</tr>
<tr>
<td><a href="#reference-121">[121]</a></td>
<td>primary article; EGFR SAR; increased affinity with changes in an aniline halogen series</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports a bounded hydrophobe/halogen replacement heuristic, not universal halogenation</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_064</code></td>
<td rowspan="1" valign="top">Hydrophobe replacement</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_065</code></td>
<td rowspan="3" valign="top">Phenyl-to-heteroaryl replacement</td>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_066</code></td>
<td rowspan="4" valign="top">Partial-saturation scaffold replacement</td>
<td><a href="#reference-122">[122]</a></td>
<td>kinome-focused review; stereochemistry, chiral scaffold design, and three-dimensional kinase-ligand recognition</td>
<td>abstract/figure examined</td>
<td>review/family-level evidence; potency effects require series-specific testing</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-123">[123]</a></td>
<td>review; Lck SAR including pocket-ring size and heterocycle changes</td>
<td>abstract/figure examined</td>
<td>Review-level Lck evidence; inverse ring contraction is mechanistic transfer from ring-size SAR, not an exact reported potency-improving pair.</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_067</code></td>
<td rowspan="2" valign="top">Fused-ring replacement</td>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_068</code></td>
<td rowspan="3" valign="top">Bridged-bicyclic replacement</td>
<td><a href="#reference-124">[124]</a></td>
<td>medicinal-chemistry analysis; phenyl-to-saturated bridged-bicyclic vector replacement</td>
<td>abstract/figure examined</td>
<td>general medicinal-chemistry precedent; not kinase-specific</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-4">[4]</a></td>
<td>medicinal-chemistry review; cyclopropane, bicyclo[1.1.1]pentane and small-ring topology/preorganization</td>
<td>abstract/figure examined</td>
<td>General medicinal chemistry rather than tyrosine-kinase-specific evidence; used only with kinase structural mechanisms.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_069</code></td>
<td rowspan="3" valign="top">Spiro-ring replacement</td>
<td><a href="#reference-125">[125]</a></td>
<td>primary medicinal-chemistry precedent; spirocyclic scaffold placement in kinase inhibitor space</td>
<td>abstract/figure examined</td>
<td>kinase-space precedent rather than a tyrosine-kinase matched-pair rule</td>
</tr>
<tr>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-4">[4]</a></td>
<td>medicinal-chemistry review; cyclopropane, bicyclo[1.1.1]pentane and small-ring topology/preorganization</td>
<td>abstract/figure examined</td>
<td>General medicinal chemistry rather than tyrosine-kinase-specific evidence; used only with kinase structural mechanisms.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_070</code></td>
<td rowspan="2" valign="top">Core ring fusion</td>
<td><a href="#reference-108">[108]</a></td>
<td>structural/database study; hinge-scaffold diversity and vector-preserving scaffold replacement</td>
<td>abstract/figure examined</td>
<td>Database-level scaffold-family support; no exact tyrosine-kinase matched pair for every mapped hop.</td>
</tr>
<tr>
<td><a href="#reference-109">[109]</a></td>
<td>primary article; AXL scaffold design; fused-ring topology, torsional control, and rigidification</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact topology changes differ across the reported series</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_071</code></td>
<td rowspan="2" valign="top">Fuse a phenyl and cyclopentyl pocket motif into indane</td>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-4">[4]</a></td>
<td>medicinal-chemistry review; cyclopropane, bicyclo[1.1.1]pentane and small-ring topology/preorganization</td>
<td>abstract/figure examined</td>
<td>General medicinal chemistry rather than tyrosine-kinase-specific evidence; used only with kinase structural mechanisms.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_072</code></td>
<td rowspan="3" valign="top">Contract a six-membered pocket ring to five members</td>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-4">[4]</a></td>
<td>medicinal-chemistry review; cyclopropane, bicyclo[1.1.1]pentane and small-ring topology/preorganization</td>
<td>abstract/figure examined</td>
<td>General medicinal chemistry rather than tyrosine-kinase-specific evidence; used only with kinase structural mechanisms.</td>
</tr>
<tr>
<td><a href="#reference-123">[123]</a></td>
<td>review; Lck SAR including pocket-ring size and heterocycle changes</td>
<td>abstract/figure examined</td>
<td>Review-level Lck evidence; inverse ring contraction is mechanistic transfer from ring-size SAR, not an exact reported potency-improving pair.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_073</code></td>
<td rowspan="3" valign="top">Expand a five-membered pocket ring to six members</td>
<td><a href="#reference-89">[89]</a></td>
<td>structural review; ATP-site pockets, conformational states, steric complementarity and inhibitor-mode architecture</td>
<td>abstract/figure examined</td>
<td>Kinase-wide structural mechanism; supports bounded pocket-edit hypotheses, not exact chemical pairs.</td>
</tr>
<tr>
<td><a href="#reference-4">[4]</a></td>
<td>medicinal-chemistry review; cyclopropane, bicyclo[1.1.1]pentane and small-ring topology/preorganization</td>
<td>abstract/figure examined</td>
<td>General medicinal chemistry rather than tyrosine-kinase-specific evidence; used only with kinase structural mechanisms.</td>
</tr>
<tr>
<td><a href="#reference-123">[123]</a></td>
<td>review; Lck SAR including pocket-ring size and heterocycle changes</td>
<td>abstract/figure examined</td>
<td>Review-level Lck evidence; inverse ring contraction is mechanistic transfer from ring-size SAR, not an exact reported potency-improving pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_074</code></td>
<td rowspan="1" valign="top">Core ring contraction</td>
<td><a href="#reference-126">[126]</a></td>
<td>primary medicinal chemistry; JAK scaffold ring enlargement/deconstruction and chiral three-dimensional analogues</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; ring-size effects are scaffold-specific</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_075</code></td>
<td rowspan="1" valign="top">Core ring expansion</td>
<td><a href="#reference-126">[126]</a></td>
<td>primary medicinal chemistry; JAK scaffold ring enlargement/deconstruction and chiral three-dimensional analogues</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; ring-size effects are scaffold-specific</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_076</code></td>
<td rowspan="5" valign="top">Gatekeeper-vector growth</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-127">[127]</a></td>
<td>review; gatekeeper sterics, resistance mechanisms and structure-guided design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level bounded-family support; not exact matched-pair evidence for every gatekeeper substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-128">[128]</a></td>
<td>primary article; FGFR3 gatekeeper-mutant medicinal chemistry; steric optimization near the gatekeeper</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; bounded gatekeeper-size heuristic rather than exact evidence for every source-to-target pair</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_077</code></td>
<td rowspan="5" valign="top">Gatekeeper-vector contraction</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-127">[127]</a></td>
<td>review; gatekeeper sterics, resistance mechanisms and structure-guided design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level bounded-family support; not exact matched-pair evidence for every gatekeeper substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-128">[128]</a></td>
<td>primary article; FGFR3 gatekeeper-mutant medicinal chemistry; steric optimization near the gatekeeper</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; bounded gatekeeper-size heuristic rather than exact evidence for every source-to-target pair</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_078</code></td>
<td rowspan="4" valign="top">Gatekeeper-vector branching</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-120">[120]</a></td>
<td>primary article; AXL biochemical SAR; methyl-to-larger-branched hydrophobe optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports bounded growth/branching chemistry, not a universal gatekeeper assignment</td>
</tr>
<tr>
<td><a href="#reference-128">[128]</a></td>
<td>primary article; FGFR3 gatekeeper-mutant medicinal chemistry; steric optimization near the gatekeeper</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; bounded gatekeeper-size heuristic rather than exact evidence for every source-to-target pair</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_079</code></td>
<td rowspan="2" valign="top">Branch a gatekeeper-facing propyl group</td>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-127">[127]</a></td>
<td>review; gatekeeper sterics, resistance mechanisms and structure-guided design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level bounded-family support; not exact matched-pair evidence for every gatekeeper substituent edit.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_080</code></td>
<td rowspan="1" valign="top">Gatekeeper-adjacent fluorination</td>
<td><a href="#reference-129">[129]</a></td>
<td>primary structure-guided medicinal chemistry; site-dependent fluorination and local pocket complementarity in BTK</td>
<td>abstract/figure examined</td>
<td>effect is highly site- and scaffold-dependent; no blanket fluorination rule</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_081</code></td>
<td rowspan="4" valign="top">Gatekeeper-adjacent halogenation</td>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-127">[127]</a></td>
<td>review; gatekeeper sterics, resistance mechanisms and structure-guided design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level bounded-family support; not exact matched-pair evidence for every gatekeeper substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-93">[93]</a></td>
<td>primary study; kinase panel and structural interaction analysis; gatekeeper-adjacent halogen–aromatic interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; halogen effects are geometry- and kinase-dependent</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_082</code></td>
<td rowspan="5" valign="top">Gatekeeper-adjacent dehalogenation</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-127">[127]</a></td>
<td>review; gatekeeper sterics, resistance mechanisms and structure-guided design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level bounded-family support; not exact matched-pair evidence for every gatekeeper substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-93">[93]</a></td>
<td>primary study; kinase panel and structural interaction analysis; gatekeeper-adjacent halogen–aromatic interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; halogen effects are geometry- and kinase-dependent</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_083</code></td>
<td rowspan="1" valign="top">Gatekeeper-vector repositioning</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_084</code></td>
<td rowspan="4" valign="top">Reposition the gatekeeper-facing substituent vector</td>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-127">[127]</a></td>
<td>review; gatekeeper sterics, resistance mechanisms and structure-guided design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level bounded-family support; not exact matched-pair evidence for every gatekeeper substituent edit.</td>
</tr>
<tr>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-86">[86]</a></td>
<td>primary structural article; FGFR crystal-guided pocket and vector optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; individual small-hydrophobe transformations are supported at family/vector level</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_085</code></td>
<td rowspan="1" valign="top">Structure-guided BTK fluorination</td>
<td><a href="#reference-129">[129]</a></td>
<td>primary structure-guided medicinal chemistry; site-dependent fluorination and local pocket complementarity in BTK</td>
<td>abstract/figure examined</td>
<td>effect is highly site- and scaffold-dependent; no blanket fluorination rule</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_086</code></td>
<td rowspan="1" valign="top">Back-pocket heteroaryl-to-aryl replacement</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_087</code></td>
<td rowspan="2" valign="top">Replace a back-pocket cycloalkyl with phenyl</td>
<td><a href="#reference-102">[102]</a></td>
<td>review/structural survey; type-II head-linker-tail architecture and DFG-out pocket recognition</td>
<td>abstract/figure examined</td>
<td>Kinase-wide family support; exact back-pocket substitutions remain series- and conformation-dependent.</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_088</code></td>
<td rowspan="4" valign="top">Back-pocket aryl replacement</td>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-103">[103]</a></td>
<td>primary article; DFG-out tyrosine-kinase design; extended back-pocket pharmacophore and linker/pocket occupancy</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports the bounded type-II/back-pocket family rather than every exact chemical replacement</td>
</tr>
<tr>
<td><a href="#reference-104">[104]</a></td>
<td>primary article; VEGFR2/RAF structure-guided DFG-out design; fused bicyclic cores and extended pocket pharmacophore</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact back-pocket replacement chemistry varies across the reported series</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="7" valign="top"><code>TK_INHIB_089</code></td>
<td rowspan="7" valign="top">Back-pocket aryl-to-heteroaryl replacement</td>
<td><a href="#reference-102">[102]</a></td>
<td>review/structural survey; type-II head-linker-tail architecture and DFG-out pocket recognition</td>
<td>abstract/figure examined</td>
<td>Kinase-wide family support; exact back-pocket substitutions remain series- and conformation-dependent.</td>
</tr>
<tr>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-103">[103]</a></td>
<td>primary article; DFG-out tyrosine-kinase design; extended back-pocket pharmacophore and linker/pocket occupancy</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports the bounded type-II/back-pocket family rather than every exact chemical replacement</td>
</tr>
<tr>
<td><a href="#reference-104">[104]</a></td>
<td>primary article; VEGFR2/RAF structure-guided DFG-out design; fused bicyclic cores and extended pocket pharmacophore</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact back-pocket replacement chemistry varies across the reported series</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="7" valign="top"><code>TK_INHIB_090</code></td>
<td rowspan="7" valign="top">Back-pocket alkynyl extension</td>
<td><a href="#reference-102">[102]</a></td>
<td>review/structural survey; type-II head-linker-tail architecture and DFG-out pocket recognition</td>
<td>abstract/figure examined</td>
<td>Kinase-wide family support; exact back-pocket substitutions remain series- and conformation-dependent.</td>
</tr>
<tr>
<td><a href="#reference-130">[130]</a></td>
<td>primary biochemical/structural medicinal chemistry; linear alkyne access through gatekeeper-adjacent space</td>
<td>abstract/figure examined</td>
<td>mutation/series-specific; exact assay comparability not verified for direct-evidence labeling</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-103">[103]</a></td>
<td>primary article; DFG-out tyrosine-kinase design; extended back-pocket pharmacophore and linker/pocket occupancy</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports the bounded type-II/back-pocket family rather than every exact chemical replacement</td>
</tr>
<tr>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-104">[104]</a></td>
<td>primary article; VEGFR2/RAF structure-guided DFG-out design; fused bicyclic cores and extended pocket pharmacophore</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact back-pocket replacement chemistry varies across the reported series</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="6" valign="top"><code>TK_INHIB_091</code></td>
<td rowspan="6" valign="top">Back-pocket aryl-to-cycloalkyl replacement</td>
<td><a href="#reference-102">[102]</a></td>
<td>review/structural survey; type-II head-linker-tail architecture and DFG-out pocket recognition</td>
<td>abstract/figure examined</td>
<td>Kinase-wide family support; exact back-pocket substitutions remain series- and conformation-dependent.</td>
</tr>
<tr>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-103">[103]</a></td>
<td>primary article; DFG-out tyrosine-kinase design; extended back-pocket pharmacophore and linker/pocket occupancy</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports the bounded type-II/back-pocket family rather than every exact chemical replacement</td>
</tr>
<tr>
<td><a href="#reference-104">[104]</a></td>
<td>primary article; VEGFR2/RAF structure-guided DFG-out design; fused bicyclic cores and extended pocket pharmacophore</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact back-pocket replacement chemistry varies across the reported series</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_092</code></td>
<td rowspan="2" valign="top">Insert an amide before a back-pocket aryl</td>
<td><a href="#reference-102">[102]</a></td>
<td>review/structural survey; type-II head-linker-tail architecture and DFG-out pocket recognition</td>
<td>abstract/figure examined</td>
<td>Kinase-wide family support; exact back-pocket substitutions remain series- and conformation-dependent.</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_093</code></td>
<td rowspan="2" valign="top">Insert a urea before a back-pocket aryl</td>
<td><a href="#reference-102">[102]</a></td>
<td>review/structural survey; type-II head-linker-tail architecture and DFG-out pocket recognition</td>
<td>abstract/figure examined</td>
<td>Kinase-wide family support; exact back-pocket substitutions remain series- and conformation-dependent.</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_094</code></td>
<td rowspan="3" valign="top">Back-pocket amide-linker replacement</td>
<td><a href="#reference-103">[103]</a></td>
<td>primary article; DFG-out tyrosine-kinase design; extended back-pocket pharmacophore and linker/pocket occupancy</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports the bounded type-II/back-pocket family rather than every exact chemical replacement</td>
</tr>
<tr>
<td><a href="#reference-104">[104]</a></td>
<td>primary article; VEGFR2/RAF structure-guided DFG-out design; fused bicyclic cores and extended pocket pharmacophore</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact back-pocket replacement chemistry varies across the reported series</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_095</code></td>
<td rowspan="3" valign="top">Back-pocket urea-linker replacement</td>
<td><a href="#reference-103">[103]</a></td>
<td>primary article; DFG-out tyrosine-kinase design; extended back-pocket pharmacophore and linker/pocket occupancy</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; supports the bounded type-II/back-pocket family rather than every exact chemical replacement</td>
</tr>
<tr>
<td><a href="#reference-104">[104]</a></td>
<td>primary article; VEGFR2/RAF structure-guided DFG-out design; fused bicyclic cores and extended pocket pharmacophore</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact back-pocket replacement chemistry varies across the reported series</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_096</code></td>
<td rowspan="1" valign="top">Urea-to-amide type-II linker replacement</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_097</code></td>
<td rowspan="1" valign="top">Amide-to-urea type-II linker replacement</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_098</code></td>
<td rowspan="2" valign="top">Reverse a type-II amide linker</td>
<td><a href="#reference-102">[102]</a></td>
<td>review/structural survey; type-II head-linker-tail architecture and DFG-out pocket recognition</td>
<td>abstract/figure examined</td>
<td>Kinase-wide family support; exact back-pocket substitutions remain series- and conformation-dependent.</td>
</tr>
<tr>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_099</code></td>
<td rowspan="1" valign="top">Type-II linker bioisosteric replacement</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_100</code></td>
<td rowspan="1" valign="top">Type-II fragment growth into the hinge region</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_101</code></td>
<td rowspan="1" valign="top">Type-II linker branching</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_102</code></td>
<td rowspan="1" valign="top">Gatekeeper-channel vinylene-to-ethynyl replacement</td>
<td><a href="#reference-130">[130]</a></td>
<td>primary biochemical/structural medicinal chemistry; linear alkyne access through gatekeeper-adjacent space</td>
<td>abstract/figure examined</td>
<td>mutation/series-specific; exact assay comparability not verified for direct-evidence labeling</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_103</code></td>
<td rowspan="3" valign="top">Replace a methylene gatekeeper linker with ethynyl</td>
<td><a href="#reference-90">[90]</a></td>
<td>full-text structural article; Abl DFG-out pocket use, gatekeeper fit, and amide/reverse-amide/urea geometry</td>
<td>full-text examined</td>
<td>Contains original structures and series-level discussion, but is synthesis/review-like for this audit; exact parent-to-child assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-118">[118]</a></td>
<td>primary article; BCR-ABL hinge-core scaffold replacement and ethynyl gatekeeper trajectory</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; exact parent/child assay conditions were not independently verified.</td>
</tr>
<tr>
<td><a href="#reference-127">[127]</a></td>
<td>review; gatekeeper sterics, resistance mechanisms and structure-guided design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level bounded-family support; not exact matched-pair evidence for every gatekeeper substituent edit.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_104</code></td>
<td rowspan="3" valign="top">Hydrogen-bond-donor installation</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td><a href="#reference-114">[114]</a></td>
<td>primary article; reversible BTK hinge interactions involving an exocyclic amino heteroaryl motif</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports exocyclic-donor geometry as a bounded motif family.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_105</code></td>
<td rowspan="1" valign="top">Hydrogen-bond donor installation</td>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_106</code></td>
<td rowspan="1" valign="top">Hydrogen-bond-donor repositioning</td>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_107</code></td>
<td rowspan="2" valign="top">Reposition a hydrogen-bond donor</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_108</code></td>
<td rowspan="3" valign="top">Hydrogen-bond donor repositioning</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_109</code></td>
<td rowspan="1" valign="top">Hydrogen-bond-donor deletion</td>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_110</code></td>
<td rowspan="2" valign="top">Hydrogen-bond donor deletion</td>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_111</code></td>
<td rowspan="2" valign="top">Hydrogen-bond-donor masking</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_112</code></td>
<td rowspan="2" valign="top">Hydrogen-bond donor masking</td>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_113</code></td>
<td rowspan="3" valign="top">Donor bioisosteric replacement</td>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_114</code></td>
<td rowspan="2" valign="top">Replace an NH donor with OH</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_115</code></td>
<td rowspan="2" valign="top">Hydrogen-bond-acceptor installation</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_116</code></td>
<td rowspan="1" valign="top">Hydrogen-bond-acceptor repositioning</td>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_117</code></td>
<td rowspan="2" valign="top">Reposition a hydrogen-bond acceptor</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_118</code></td>
<td rowspan="2" valign="top">Hydrogen-bond-acceptor deletion</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_119</code></td>
<td rowspan="4" valign="top">Hydrogen-bond acceptor masking</td>
<td><a href="#reference-82">[82]</a></td>
<td>structural review; kinase hinge interaction geometries and donor/acceptor patterns</td>
<td>abstract/figure examined</td>
<td>Family-level structural support; not exact matched-pair biochemical evidence.</td>
</tr>
<tr>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td><a href="#reference-131">[131]</a></td>
<td>kinase-binding mechanistic study; protonation/tautomer populations and binding-competent microstates</td>
<td>abstract/figure examined</td>
<td>serine/threonine kinase source used only for transferable microstate physics</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_120</code></td>
<td rowspan="1" valign="top">Acceptor bioisosteric replacement</td>
<td><a href="#reference-101">[101]</a></td>
<td>primary article; AXL medicinal chemistry; 1,3,4-oxadiazole-containing linker/bioisostere design</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; interaction geometry is partly modeled rather than established by an experimental complex for each edit</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_121</code></td>
<td rowspan="2" valign="top">Buried-heteroatom deletion</td>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_122</code></td>
<td rowspan="1" valign="top">Buried-heteroatom replacement</td>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_123</code></td>
<td rowspan="1" valign="top">Replace a buried unsatisfied ether oxygen with CF2</td>
<td><a href="#reference-94">[94]</a></td>
<td>mechanistic review; hydrogen bonding, buried polarity, interaction geometry, and desolvation principles</td>
<td>abstract/figure examined</td>
<td>general interaction physics; exact transformations are mechanistic hypotheses rather than tyrosine-kinase matched pairs</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_124</code></td>
<td rowspan="1" valign="top">Buried polar-group deletion</td>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_125</code></td>
<td rowspan="1" valign="top">Structured-water acceptor installation</td>
<td><a href="#reference-105">[105]</a></td>
<td>primary experimental structures/binding; nitrile-engaged structured-water network in Src-family kinases</td>
<td>abstract/figure examined</td>
<td>water-network mechanism is highly context-specific; loss of a favorable water contact can reduce affinity</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_126</code></td>
<td rowspan="3" valign="top">Water-network CH-to-N installation</td>
<td><a href="#reference-106">[106]</a></td>
<td>primary article; Trk inhibitor water-mediated hydrogen bond to catalytic Asp</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports retention/reorganization of a structurally observed water bridge, not arbitrary water edits.</td>
</tr>
<tr>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_127</code></td>
<td rowspan="1" valign="top">Water-network hydroxyl installation</td>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_128</code></td>
<td rowspan="1" valign="top">Water-network acceptor repositioning</td>
<td><a href="#reference-105">[105]</a></td>
<td>primary experimental structures/binding; nitrile-engaged structured-water network in Src-family kinases</td>
<td>abstract/figure examined</td>
<td>water-network mechanism is highly context-specific; loss of a favorable water contact can reduce affinity</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_129</code></td>
<td rowspan="3" valign="top">Reposition a ring nitrogen within a water network</td>
<td><a href="#reference-85">[85]</a></td>
<td>primary article; FGFR1 X-ray, ITC and SPR; regioisomer/ring-N positioning changes binding mode and water network</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; TK_INHIB_019 is the sole binding_proxy card; other mappings are structural-family support</td>
</tr>
<tr>
<td><a href="#reference-106">[106]</a></td>
<td>primary article; Trk inhibitor water-mediated hydrogen bond to catalytic Asp</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports retention/reorganization of a structurally observed water bridge, not arbitrary water edits.</td>
</tr>
<tr>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_130</code></td>
<td rowspan="1" valign="top">Water-network polar-group replacement</td>
<td><a href="#reference-105">[105]</a></td>
<td>primary experimental structures/binding; nitrile-engaged structured-water network in Src-family kinases</td>
<td>abstract/figure examined</td>
<td>water-network mechanism is highly context-specific; loss of a favorable water contact can reduce affinity</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_131</code></td>
<td rowspan="1" valign="top">Water-network polar-group deletion</td>
<td><a href="#reference-105">[105]</a></td>
<td>primary experimental structures/binding; nitrile-engaged structured-water network in Src-family kinases</td>
<td>abstract/figure examined</td>
<td>water-network mechanism is highly context-specific; loss of a favorable water contact can reduce affinity</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_132</code></td>
<td rowspan="3" valign="top">Water-network polar-atom deletion</td>
<td><a href="#reference-106">[106]</a></td>
<td>primary article; Trk inhibitor water-mediated hydrogen bond to catalytic Asp</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports retention/reorganization of a structurally observed water bridge, not arbitrary water edits.</td>
</tr>
<tr>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-96">[96]</a></td>
<td>primary article; PDGFRβ biochemical SAR plus hydration thermodynamics; polar editing and replacement of a structural-water interaction</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; a reported potency gain was identified, but strict exact-edit primary-result verification required for the direct label was not completed</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_133</code></td>
<td rowspan="1" valign="top">Unfavorable-water displacement by hydrophobe installation</td>
<td><a href="#reference-107">[107]</a></td>
<td>computational/medicinal-chemistry study; hydration-site energetics and water-displacement rationale in SRC inhibitors</td>
<td>abstract/figure examined</td>
<td>hydration energetics are model-dependent; computational support only for the directional mechanism</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_134</code></td>
<td rowspan="1" valign="top">Unfavorable-water displacement by hydrophobe growth</td>
<td><a href="#reference-107">[107]</a></td>
<td>computational/medicinal-chemistry study; hydration-site energetics and water-displacement rationale in SRC inhibitors</td>
<td>abstract/figure examined</td>
<td>hydration energetics are model-dependent; computational support only for the directional mechanism</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_135</code></td>
<td rowspan="2" valign="top">Linker shortening</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_136</code></td>
<td rowspan="1" valign="top">Linker shortening</td>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_137</code></td>
<td rowspan="2" valign="top">Linker lengthening</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_138</code></td>
<td rowspan="1" valign="top">Linker lengthening</td>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_139</code></td>
<td rowspan="4" valign="top">Linker-atom replacement</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td><a href="#reference-101">[101]</a></td>
<td>primary article; AXL medicinal chemistry; 1,3,4-oxadiazole-containing linker/bioisostere design</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; interaction geometry is partly modeled rather than established by an experimental complex for each edit</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_140</code></td>
<td rowspan="2" valign="top">Linker bond-order editing</td>
<td><a href="#reference-88">[88]</a></td>
<td>primary structural medicinal chemistry; DDR type-II hinge growth, hydrophobe, linker, branching, and back-pocket optimization</td>
<td>abstract/figure examined</td>
<td>accessible result/figure text and bounded family support; no direct-evidence upgrade</td>
</tr>
<tr>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_141</code></td>
<td rowspan="2" valign="top">Linker bond-order editing</td>
<td><a href="#reference-91">[91]</a></td>
<td>primary structural article; ABL; gatekeeper-passing ethynyl linker and back-pocket geometry</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; gatekeeper size edits are bounded structural/medicinal-chemistry extrapolations, not all exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-97">[97]</a></td>
<td>primary full article; ABL inactive-state design plus experimental binding; type-II polar/hydrophobic pharmacophore, linker geometry, and buried-polarity reasoning</td>
<td>full-text examined</td>
<td>docking/MD is material to several mechanisms; exact edits lacking isolated experimental matched pairs remain mechanistic or heuristic</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_142</code></td>
<td rowspan="3" valign="top">Cyclize an acyclic linker into a five-membered ring</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-99">[99]</a></td>
<td>primary structural medicinal chemistry; seven-membered cyclization locking a BTK-bound conformation</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports cyclization/stereochemical preorganization, not every generic stereo edit.</td>
</tr>
<tr>
<td><a href="#reference-100">[100]</a></td>
<td>primary article; ALK/ROS1 structure-based macrocycle design; conformational restriction and stereodefined presentation</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; macrocyclization and stereochemical mappings are series-level rather than universal exact edits</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_143</code></td>
<td rowspan="3" valign="top">Cyclopropyl conformational restriction</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-99">[99]</a></td>
<td>primary structural medicinal chemistry; seven-membered cyclization locking a BTK-bound conformation</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports cyclization/stereochemical preorganization, not every generic stereo edit.</td>
</tr>
<tr>
<td><a href="#reference-4">[4]</a></td>
<td>medicinal-chemistry review; cyclopropane, bicyclo[1.1.1]pentane and small-ring topology/preorganization</td>
<td>abstract/figure examined</td>
<td>General medicinal chemistry rather than tyrosine-kinase-specific evidence; used only with kinase structural mechanisms.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_144</code></td>
<td rowspan="2" valign="top">Linker conformational restriction</td>
<td><a href="#reference-100">[100]</a></td>
<td>primary article; ALK/ROS1 structure-based macrocycle design; conformational restriction and stereodefined presentation</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; macrocyclization and stereochemical mappings are series-level rather than universal exact edits</td>
</tr>
<tr>
<td><a href="#reference-109">[109]</a></td>
<td>primary article; AXL scaffold design; fused-ring topology, torsional control, and rigidification</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact topology changes differ across the reported series</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_145</code></td>
<td rowspan="4" valign="top">Stereochemical inversion</td>
<td><a href="#reference-99">[99]</a></td>
<td>primary structural medicinal chemistry; seven-membered cyclization locking a BTK-bound conformation</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports cyclization/stereochemical preorganization, not every generic stereo edit.</td>
</tr>
<tr>
<td><a href="#reference-122">[122]</a></td>
<td>kinome-focused review; stereochemistry, chiral scaffold design, and three-dimensional kinase-ligand recognition</td>
<td>abstract/figure examined</td>
<td>review/family-level evidence; potency effects require series-specific testing</td>
</tr>
<tr>
<td><a href="#reference-100">[100]</a></td>
<td>primary article; ALK/ROS1 structure-based macrocycle design; conformational restriction and stereodefined presentation</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; macrocyclization and stereochemical mappings are series-level rather than universal exact edits</td>
</tr>
<tr>
<td><a href="#reference-112">[112]</a></td>
<td>primary article; reversible BTK inhibition; cyclopropyl-amide isosteres and stereochemistry-dependent H2-pocket activity</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; stereochemical effects are pocket- and scaffold-specific</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>TK_INHIB_146</code></td>
<td rowspan="4" valign="top">Stereocenter installation</td>
<td><a href="#reference-99">[99]</a></td>
<td>primary structural medicinal chemistry; seven-membered cyclization locking a BTK-bound conformation</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports cyclization/stereochemical preorganization, not every generic stereo edit.</td>
</tr>
<tr>
<td><a href="#reference-122">[122]</a></td>
<td>kinome-focused review; stereochemistry, chiral scaffold design, and three-dimensional kinase-ligand recognition</td>
<td>abstract/figure examined</td>
<td>review/family-level evidence; potency effects require series-specific testing</td>
</tr>
<tr>
<td><a href="#reference-100">[100]</a></td>
<td>primary article; ALK/ROS1 structure-based macrocycle design; conformational restriction and stereodefined presentation</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; macrocyclization and stereochemical mappings are series-level rather than universal exact edits</td>
</tr>
<tr>
<td><a href="#reference-112">[112]</a></td>
<td>primary article; reversible BTK inhibition; cyclopropyl-amide isosteres and stereochemistry-dependent H2-pocket activity</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; stereochemical effects are pocket- and scaffold-specific</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_147</code></td>
<td rowspan="1" valign="top">Atropisomeric rigidification</td>
<td><a href="#reference-47">[47]</a></td>
<td>review; atropisomeric preorganization and large activity differences between axial configurations</td>
<td>abstract/figure examined</td>
<td>general medicinal-chemistry support with kinase examples; not exact-edit evidence</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_148</code></td>
<td rowspan="1" valign="top">Conformational locking by seven-membered cyclization</td>
<td><a href="#reference-99">[99]</a></td>
<td>primary structural medicinal chemistry; seven-membered cyclization locking a BTK-bound conformation</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports cyclization/stereochemical preorganization, not every generic stereo edit.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_149</code></td>
<td rowspan="2" valign="top">Side-chain rigidification by cyclopropyl-amide replacement</td>
<td><a href="#reference-100">[100]</a></td>
<td>primary article; ALK/ROS1 structure-based macrocycle design; conformational restriction and stereodefined presentation</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; macrocyclization and stereochemical mappings are series-level rather than universal exact edits</td>
</tr>
<tr>
<td><a href="#reference-112">[112]</a></td>
<td>primary article; reversible BTK inhibition; cyclopropyl-amide isosteres and stereochemistry-dependent H2-pocket activity</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; stereochemical effects are pocket- and scaffold-specific</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_150</code></td>
<td rowspan="1" valign="top">O-to-NH replacement enabling intramolecular-H-bond preorganization</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_151</code></td>
<td rowspan="1" valign="top">Pseudo-cyclization by ring-N installation</td>
<td><a href="#reference-132">[132]</a></td>
<td>primary medicinal chemistry; intramolecular-H-bond pseudo-cyclization in Mer inhibitors</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; used for the bounded preorganization operation rather than direct matched-pair classification.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_152</code></td>
<td rowspan="2" valign="top">Install an ortho ring nitrogen to create pseudo-cyclization</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-132">[132]</a></td>
<td>primary medicinal chemistry; intramolecular-H-bond pseudo-cyclization in Mer inhibitors</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; used for the bounded preorganization operation rather than direct matched-pair classification.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_153</code></td>
<td rowspan="1" valign="top">Macrocyclization</td>
<td><a href="#reference-100">[100]</a></td>
<td>primary article; ALK/ROS1 structure-based macrocycle design; conformational restriction and stereodefined presentation</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; macrocyclization and stereochemical mappings are series-level rather than universal exact edits</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_154</code></td>
<td rowspan="1" valign="top">Stereodefined pocket bioisosteric replacement</td>
<td><a href="#reference-112">[112]</a></td>
<td>primary article; reversible BTK inhibition; cyclopropyl-amide isosteres and stereochemistry-dependent H2-pocket activity</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; stereochemical effects are pocket- and scaffold-specific</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_155</code></td>
<td rowspan="3" valign="top">Solvent-front extension</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-110">[110]</a></td>
<td>review; solvent-front steric and polarity design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level family support; solvent-exposed edits can affect ADME without improving biochemical binding.</td>
</tr>
<tr>
<td><a href="#reference-133">[133]</a></td>
<td>primary article; ALK/ROS1 solvent-front moiety optimization with enzymatic activity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the solvent-front optimization family, not every listed tail edit.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_156</code></td>
<td rowspan="3" valign="top">Solvent-front extension</td>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-92">[92]</a></td>
<td>primary full article; EphB4 biochemical SAR and X-ray binding-mode validation; pocket hydrophobe, polar-group, and solvent-facing edits</td>
<td>full-text examined</td>
<td>several SAR comparisons change more than one feature; no single-edit card was promoted to direct evidence</td>
</tr>
<tr>
<td><a href="#reference-134">[134]</a></td>
<td>primary article; MerTK/AXL medicinal chemistry; modular solvent-exposed substituent optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; solvent-front mappings are bounded family-level support and must not be interpreted as exposure-driven potency evidence</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_157</code></td>
<td rowspan="3" valign="top">Solvent-front shortening</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-110">[110]</a></td>
<td>review; solvent-front steric and polarity design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level family support; solvent-exposed edits can affect ADME without improving biochemical binding.</td>
</tr>
<tr>
<td><a href="#reference-133">[133]</a></td>
<td>primary article; ALK/ROS1 solvent-front moiety optimization with enzymatic activity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the solvent-front optimization family, not every listed tail edit.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_158</code></td>
<td rowspan="3" valign="top">Solvent-front shortening</td>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-92">[92]</a></td>
<td>primary full article; EphB4 biochemical SAR and X-ray binding-mode validation; pocket hydrophobe, polar-group, and solvent-facing edits</td>
<td>full-text examined</td>
<td>several SAR comparisons change more than one feature; no single-edit card was promoted to direct evidence</td>
</tr>
<tr>
<td><a href="#reference-134">[134]</a></td>
<td>primary article; MerTK/AXL medicinal chemistry; modular solvent-exposed substituent optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; solvent-front mappings are bounded family-level support and must not be interpreted as exposure-driven potency evidence</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_159</code></td>
<td rowspan="1" valign="top">Solvent-front branching</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_160</code></td>
<td rowspan="5" valign="top">Solvent-front branching</td>
<td><a href="#reference-110">[110]</a></td>
<td>review; solvent-front steric and polarity design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level family support; solvent-exposed edits can affect ADME without improving biochemical binding.</td>
</tr>
<tr>
<td><a href="#reference-133">[133]</a></td>
<td>primary article; ALK/ROS1 solvent-front moiety optimization with enzymatic activity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the solvent-front optimization family, not every listed tail edit.</td>
</tr>
<tr>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-92">[92]</a></td>
<td>primary full article; EphB4 biochemical SAR and X-ray binding-mode validation; pocket hydrophobe, polar-group, and solvent-facing edits</td>
<td>full-text examined</td>
<td>several SAR comparisons change more than one feature; no single-edit card was promoted to direct evidence</td>
</tr>
<tr>
<td><a href="#reference-134">[134]</a></td>
<td>primary article; MerTK/AXL medicinal chemistry; modular solvent-exposed substituent optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; solvent-front mappings are bounded family-level support and must not be interpreted as exposure-driven potency evidence</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_161</code></td>
<td rowspan="3" valign="top">Solvent-front polarity editing</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-110">[110]</a></td>
<td>review; solvent-front steric and polarity design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level family support; solvent-exposed edits can affect ADME without improving biochemical binding.</td>
</tr>
<tr>
<td><a href="#reference-133">[133]</a></td>
<td>primary article; ALK/ROS1 solvent-front moiety optimization with enzymatic activity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the solvent-front optimization family, not every listed tail edit.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>TK_INHIB_162</code></td>
<td rowspan="5" valign="top">Solvent-front basic-amine replacement</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-110">[110]</a></td>
<td>review; solvent-front steric and polarity design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level family support; solvent-exposed edits can affect ADME without improving biochemical binding.</td>
</tr>
<tr>
<td><a href="#reference-133">[133]</a></td>
<td>primary article; ALK/ROS1 solvent-front moiety optimization with enzymatic activity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the solvent-front optimization family, not every listed tail edit.</td>
</tr>
<tr>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-134">[134]</a></td>
<td>primary article; MerTK/AXL medicinal chemistry; modular solvent-exposed substituent optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; solvent-front mappings are bounded family-level support and must not be interpreted as exposure-driven potency evidence</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>TK_INHIB_163</code></td>
<td rowspan="3" valign="top">Solvent-front basic-amine installation</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td><a href="#reference-110">[110]</a></td>
<td>review; solvent-front steric and polarity design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level family support; solvent-exposed edits can affect ADME without improving biochemical binding.</td>
</tr>
<tr>
<td><a href="#reference-133">[133]</a></td>
<td>primary article; ALK/ROS1 solvent-front moiety optimization with enzymatic activity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the solvent-front optimization family, not every listed tail edit.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_164</code></td>
<td rowspan="2" valign="top">Basic-amine installation</td>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-134">[134]</a></td>
<td>primary article; MerTK/AXL medicinal chemistry; modular solvent-exposed substituent optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; solvent-front mappings are bounded family-level support and must not be interpreted as exposure-driven potency evidence</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_165</code></td>
<td rowspan="1" valign="top">Solvent-front basic-amine removal</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_166</code></td>
<td rowspan="2" valign="top">Remove a solvent-front piperidinyl group</td>
<td><a href="#reference-110">[110]</a></td>
<td>review; solvent-front steric and polarity design strategies</td>
<td>abstract/figure examined</td>
<td>Review-level family support; solvent-exposed edits can affect ADME without improving biochemical binding.</td>
</tr>
<tr>
<td><a href="#reference-133">[133]</a></td>
<td>primary article; ALK/ROS1 solvent-front moiety optimization with enzymatic activity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the solvent-front optimization family, not every listed tail edit.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_167</code></td>
<td rowspan="2" valign="top">Basic-amine removal by N-to-CH replacement</td>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-134">[134]</a></td>
<td>primary article; MerTK/AXL medicinal chemistry; modular solvent-exposed substituent optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; solvent-front mappings are bounded family-level support and must not be interpreted as exposure-driven potency evidence</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_168</code></td>
<td rowspan="2" valign="top">Basic-amine replacement</td>
<td><a href="#reference-95">[95]</a></td>
<td>primary structural article; EGFR-lapatinib complex; hinge, water-mediated contact, enlarged inactive-state back cavity, and solvent-facing vector</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; peripheral edits are supported mainly at bounded structural-family level, not as exact matched pairs</td>
</tr>
<tr>
<td><a href="#reference-134">[134]</a></td>
<td>primary article; MerTK/AXL medicinal chemistry; modular solvent-exposed substituent optimization</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; solvent-front mappings are bounded family-level support and must not be interpreted as exposure-driven potency evidence</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_169</code></td>
<td rowspan="1" valign="top">Solvent-front attachment-atom replacement</td>
<td><a href="#reference-98">[98]</a></td>
<td>primary article; biochemical plus X-ray evidence for strain reduction, intramolecular-H-bond preorganization, core/linker and solvent-front editing in Syk</td>
<td>full-text examined</td>
<td>full paper examined; direct label withheld because exact primary-result verification fields were not completed for every mapped operation</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_170</code></td>
<td rowspan="2" valign="top">Ring-heteroatom microstate editing</td>
<td><a href="#reference-131">[131]</a></td>
<td>kinase-binding mechanistic study; protonation/tautomer populations and binding-competent microstates</td>
<td>abstract/figure examined</td>
<td>serine/threonine kinase source used only for transferable microstate physics</td>
</tr>
<tr>
<td><a href="#reference-111">[111]</a></td>
<td>primary preprint; computational kinase-inhibitor microstate analysis; binding-induced protonation/tautomer redistribution</td>
<td>abstract/figure examined</td>
<td>preprint and computational mechanism; no exact medicinal-chemistry matched pairs for the listed microstate edits</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_171</code></td>
<td rowspan="1" valign="top">Exocyclic-donor microstate editing</td>
<td><a href="#reference-131">[131]</a></td>
<td>kinase-binding mechanistic study; protonation/tautomer populations and binding-competent microstates</td>
<td>abstract/figure examined</td>
<td>serine/threonine kinase source used only for transferable microstate physics</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_172</code></td>
<td rowspan="1" valign="top">Hinge-binder microstate control by donor editing</td>
<td><a href="#reference-111">[111]</a></td>
<td>primary preprint; computational kinase-inhibitor microstate analysis; binding-induced protonation/tautomer redistribution</td>
<td>abstract/figure examined</td>
<td>preprint and computational mechanism; no exact medicinal-chemistry matched pairs for the listed microstate edits</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_173</code></td>
<td rowspan="1" valign="top">Replace an amide with an amidine to shift protonation</td>
<td><a href="#reference-111">[111]</a></td>
<td>primary preprint; computational kinase-inhibitor microstate analysis; binding-induced protonation/tautomer redistribution</td>
<td>abstract/figure examined</td>
<td>preprint and computational mechanism; no exact medicinal-chemistry matched pairs for the listed microstate edits</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_174</code></td>
<td rowspan="1" valign="top">Hinge-binder microstate control by carbonyl-to-thiocarbonyl editing</td>
<td><a href="#reference-111">[111]</a></td>
<td>primary preprint; computational kinase-inhibitor microstate analysis; binding-induced protonation/tautomer redistribution</td>
<td>abstract/figure examined</td>
<td>preprint and computational mechanism; no exact medicinal-chemistry matched pairs for the listed microstate edits</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_175</code></td>
<td rowspan="1" valign="top">Tautomer-locking O-methylation</td>
<td><a href="#reference-131">[131]</a></td>
<td>kinase-binding mechanistic study; protonation/tautomer populations and binding-competent microstates</td>
<td>abstract/figure examined</td>
<td>serine/threonine kinase source used only for transferable microstate physics</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_176</code></td>
<td rowspan="2" valign="top">Local electronic substitution for hinge-binder basicity</td>
<td><a href="#reference-131">[131]</a></td>
<td>kinase-binding mechanistic study; protonation/tautomer populations and binding-competent microstates</td>
<td>abstract/figure examined</td>
<td>serine/threonine kinase source used only for transferable microstate physics</td>
</tr>
<tr>
<td><a href="#reference-111">[111]</a></td>
<td>primary preprint; computational kinase-inhibitor microstate analysis; binding-induced protonation/tautomer redistribution</td>
<td>abstract/figure examined</td>
<td>preprint and computational mechanism; no exact medicinal-chemistry matched pairs for the listed microstate edits</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>TK_INHIB_177</code></td>
<td rowspan="2" valign="top">Install an acrylamide warhead on a solvent-front aniline</td>
<td><a href="#reference-135">[135]</a></td>
<td>primary article; BTK electrophile installation from a reversible scaffold toward Cys481</td>
<td>abstract/figure examined</td>
<td>Covalent special case; biochemical potency conflates reversible recognition and reaction kinetics.</td>
</tr>
<tr>
<td><a href="#reference-136">[136]</a></td>
<td>primary article; FGFR structure-guided cysteine-directed covalent inhibitor design</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; special-case covalent strategy outside the main reversible-library scope</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>TK_INHIB_178</code></td>
<td rowspan="1" valign="top">Propose a tyrosine kinase activity edit using model-internal knowledge</td>
<td>—</td>
<td>Model-internal knowledge added during the merge.</td>
<td>Not applicable</td>
<td>No literature source was assigned.</td>
</tr>
</tbody>
</table>

## STAB

Target property: Human liver microsomal metabolic stability

### Editing idea–source mapping

<table>
<thead>
<tr>
<th scope="col">Editing idea ID</th>
<th scope="col">Editing idea name</th>
<th scope="col">Literature citation</th>
<th scope="col">Evidence and support</th>
<th scope="col">Review depth</th>
<th scope="col">Limitations / notes</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="4" valign="top"><code>HLM_STAB_001</code></td>
<td rowspan="4" valign="top">Soft-spot-directed structural redesign</td>
<td><a href="#reference-137">[137]</a></td>
<td>Primary HLM matched-pair/statistical study of small phenyl substituents; supports aryl soft-spot substitution and electronic blocking principles.</td>
<td>abstract/figure examined</td>
<td>Abstract/result-level evidence; individual parent/child values and conditions were not verified, so no direct_HLM assignment.</td>
</tr>
<tr>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-139">[139]</a></td>
<td>Primary ADME matched-molecular-pair knowledge-base study; supports transformation-led HLM optimization and the context dependence of descriptor changes.</td>
<td>abstract/figure examined</td>
<td>Database-level transformation evidence; no exact HLM result was independently verified for individual cards.</td>
</tr>
<tr>
<td><a href="#reference-140">[140]</a></td>
<td>primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships</td>
<td>full-text examined</td>
<td>aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_002</code></td>
<td rowspan="1" valign="top">Site-specific blocking of oxidative carbon soft spots</td>
<td><a href="#reference-137">[137]</a></td>
<td>Primary HLM matched-pair/statistical study of small phenyl substituents; supports aryl soft-spot substitution and electronic blocking principles.</td>
<td>abstract/figure examined</td>
<td>Abstract/result-level evidence; individual parent/child values and conditions were not verified, so no direct_HLM assignment.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_003</code></td>
<td rowspan="3" valign="top">Electronic deactivation of oxidation-prone aromatic motifs</td>
<td><a href="#reference-137">[137]</a></td>
<td>Primary HLM matched-pair/statistical study of small phenyl substituents; supports aryl soft-spot substitution and electronic blocking principles.</td>
<td>abstract/figure examined</td>
<td>Abstract/result-level evidence; individual parent/child values and conditions were not verified, so no direct_HLM assignment.</td>
</tr>
<tr>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-139">[139]</a></td>
<td>Primary ADME matched-molecular-pair knowledge-base study; supports transformation-led HLM optimization and the context dependence of descriptor changes.</td>
<td>abstract/figure examined</td>
<td>Database-level transformation evidence; no exact HLM result was independently verified for individual cards.</td>
</tr>
<tr>
<td rowspan="9" valign="top"><code>HLM_STAB_004</code></td>
<td rowspan="9" valign="top">Steric shielding of enzyme-accessible soft spots</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-139">[139]</a></td>
<td>Primary ADME matched-molecular-pair knowledge-base study; supports transformation-led HLM optimization and the context dependence of descriptor changes.</td>
<td>abstract/figure examined</td>
<td>Database-level transformation evidence; no exact HLM result was independently verified for individual cards.</td>
</tr>
<tr>
<td><a href="#reference-142">[142]</a></td>
<td>Primary amine-isostere study; an N,N,O-trisubstituted hydroxylamine analogue showed increased oxidative stability in HLM relative to an amine comparator.</td>
<td>abstract/figure examined</td>
<td>Exact support is strongest for the hydroxylamine edit; amide/carbamate/sulfonamide/deletion cards use the demonstrated amine-oxidation liability mechanistically.</td>
</tr>
<tr>
<td><a href="#reference-143">[143]</a></td>
<td>Primary SAR study; morpholine was identified as a microsomal oxidation liability and 2,6-dimethylmorpholine markedly improved liver-microsome stability.</td>
<td>abstract/figure examined</td>
<td>Exact positive evidence is for the dimethylmorpholine series; other alpha-branching/deactivation cards are family-level mechanistic extrapolations.</td>
</tr>
<tr>
<td><a href="#reference-144">[144]</a></td>
<td>Primary medicinal-chemistry study; tert-butyl oxidation was mitigated by 1-(trifluoromethyl)cyclopropyl replacement, with improved in-vitro/in-vivo metabolic stability across examples.</td>
<td>abstract/figure examined</td>
<td>Exact full HLM tables and assay conditions were not examined; evidence is not upgraded to direct_HLM.</td>
</tr>
<tr>
<td><a href="#reference-145">[145]</a></td>
<td>Primary aniline-bioisostere study; 1-aminonorbornanes showed low oxidative processing in HLM/RLM and were proposed as aniline replacements.</td>
<td>abstract/figure examined</td>
<td>Exact evidence is strongest for aminonorbornane replacement; deletion, masking, shielding, and aza-ring edits use the aniline-liability mechanism indirectly.</td>
</tr>
<tr>
<td><a href="#reference-146">[146]</a></td>
<td>Primary HLM/recombinant-CYP metabolism study establishing microsomal thioether S-oxidation.</td>
<td>abstract/figure examined</td>
<td>Supports the sulfur-oxidation liability mechanistically; individual replacement operations were not tested as matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-147">[147]</a></td>
<td>Primary thioether-lipid medicinal-chemistry study; steric redesign around oxidizable sulfur-containing motifs supports alpha-site shielding.</td>
<td>abstract/figure examined</td>
<td>Prodrug/lipid-like series; retained only as indirect mechanistic support transferable to ordinary small molecules with caution.</td>
</tr>
<tr>
<td><a href="#reference-148">[148]</a></td>
<td>Primary microsomal-stability study supporting steric shielding of metabolically labile amide environments.</td>
<td>abstract/figure examined</td>
<td>Proxy/series-specific evidence; direct comparable human-HLM parent/child values were not verified.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_005</code></td>
<td rowspan="2" valign="top">Redesign heteroatom-adjacent oxidative liabilities</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_006</code></td>
<td rowspan="2" valign="top">Replace or shield hydrolysis-prone acyl motifs</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td><a href="#reference-152">[152]</a></td>
<td>primary analogue study; HLM stability; amide and oxadiazole bioisosteres were more stable than the parent series member</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact oxadiazole regioisomer and full numerical assay details were not recovered; nonexact oxadiazole card is mechanistic-family support</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_007</code></td>
<td rowspan="3" valign="top">Conditional removal or masking of conjugation sites</td>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td><a href="#reference-154">[154]</a></td>
<td>primary medicinal-chemistry article; phenol glucuronidation liability; phenol-to-aminopyrimidine redesign</td>
<td>abstract/figure examined</td>
<td>conjugation relevance depends on microsomal cofactors/assay setup; exact support is strongest for the aminopyrimidine replacement</td>
</tr>
<tr>
<td><a href="#reference-155">[155]</a></td>
<td>Microsomal metabolite evidence includes O-demethylation and increased turnover when UDPGA was added, supporting O-alkyl ether and microsome-enabled conjugation liabilities.</td>
<td>abstract/figure examined</td>
<td>Supports source-motif mechanisms, not the exact replacement targets; conjugation depends on supplied cofactors and assay format.</td>
</tr>
<tr>
<td rowspan="6" valign="top"><code>HLM_STAB_008</code></td>
<td rowspan="6" valign="top">Reduce productive microsomal enzyme engagement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-139">[139]</a></td>
<td>Primary ADME matched-molecular-pair knowledge-base study; supports transformation-led HLM optimization and the context dependence of descriptor changes.</td>
<td>abstract/figure examined</td>
<td>Database-level transformation evidence; no exact HLM result was independently verified for individual cards.</td>
</tr>
<tr>
<td><a href="#reference-140">[140]</a></td>
<td>primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships</td>
<td>full-text examined</td>
<td>aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level</td>
</tr>
<tr>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td><a href="#reference-157">[157]</a></td>
<td>Primary HLM study; reducing a large saturated carbocycle from cyclododecyl toward smaller rings strongly increased +NADPH HLM half-life in the reported series, with no-NADPH controls supporting oxidative turnover.</td>
<td>abstract/figure examined</td>
<td>Series-specific; ring contraction was favorable there, but the reverse ring-expansion card is retained only as a high-risk, site-dependent topology operation.</td>
</tr>
<tr>
<td><a href="#reference-158">[158]</a></td>
<td>Primary HLM stability/modeling study of arylpiperazines linking structural/physicochemical features to microsomal stability.</td>
<td>abstract/figure examined</td>
<td>Descriptor/conformation support only; does not prove any single edit will lower unbound intrinsic clearance.</td>
</tr>
<tr>
<td rowspan="6" valign="top"><code>HLM_STAB_009</code></td>
<td rowspan="6" valign="top">Topological restriction around a metabolic liability</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-139">[139]</a></td>
<td>Primary ADME matched-molecular-pair knowledge-base study; supports transformation-led HLM optimization and the context dependence of descriptor changes.</td>
<td>abstract/figure examined</td>
<td>Database-level transformation evidence; no exact HLM result was independently verified for individual cards.</td>
</tr>
<tr>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td><a href="#reference-157">[157]</a></td>
<td>Primary HLM study; reducing a large saturated carbocycle from cyclododecyl toward smaller rings strongly increased +NADPH HLM half-life in the reported series, with no-NADPH controls supporting oxidative turnover.</td>
<td>abstract/figure examined</td>
<td>Series-specific; ring contraction was favorable there, but the reverse ring-expansion card is retained only as a high-risk, site-dependent topology operation.</td>
</tr>
<tr>
<td><a href="#reference-158">[158]</a></td>
<td>Primary HLM stability/modeling study of arylpiperazines linking structural/physicochemical features to microsomal stability.</td>
<td>abstract/figure examined</td>
<td>Descriptor/conformation support only; does not prove any single edit will lower unbound intrinsic clearance.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_010</code></td>
<td rowspan="2" valign="top">Kinetic-isotope blocking of rate-limiting C-H oxidation</td>
<td><a href="#reference-160">[160]</a></td>
<td>Primary mouse, rat, and human microsome study of deuterated amlexanox; demonstrates that isotope blocking can fail because deuteration did not materially suppress CYP turnover.</td>
<td>abstract/figure examined</td>
<td>Negative/context evidence rather than a universal benefit; metabolic switching and a non-rate-limiting C-H cleavage can nullify the isotope effect.</td>
</tr>
<tr>
<td><a href="#reference-161">[161]</a></td>
<td>primary experimental study; HLM metabolism rates; N-CH3→N-CD3 reduced metabolism rates by 49.7% and 72.9% in reported comparisons</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; complete HLM assay conditions were not verified, so no direct_HLM designation</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_011</code></td>
<td rowspan="1" valign="top">Replace an oxidation-prone thioether with a bounded stable surrogate</td>
<td><a href="#reference-162">[162]</a></td>
<td>primary analogue property study; HLM stability; S-cyclopropyl sulfilimines showed generally high HLM stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; sulfilimine is the directly bounded family; sulfone, sulfoxide, ether, and carbon-linker cards are mechanistic sulfur-oxidation extrapolations</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_012</code></td>
<td rowspan="2" valign="top">Aryl soft-spot fluorination</td>
<td><a href="#reference-137">[137]</a></td>
<td>Primary HLM matched-pair/statistical study of small phenyl substituents; supports aryl soft-spot substitution and electronic blocking principles.</td>
<td>abstract/figure examined</td>
<td>Abstract/result-level evidence; individual parent/child values and conditions were not verified, so no direct_HLM assignment.</td>
</tr>
<tr>
<td><a href="#reference-163">[163]</a></td>
<td>primary medicinal-chemistry article; HLM half-life; aryl fluorination-associated stability improvement</td>
<td>abstract/figure examined</td>
<td>series-specific result; complete assay conditions and causal site assignment not independently verified</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_013</code></td>
<td rowspan="2" valign="top">Terminal phenyl para-soft-spot chlorination</td>
<td><a href="#reference-137">[137]</a></td>
<td>Primary HLM matched-pair/statistical study of small phenyl substituents; supports aryl soft-spot substitution and electronic blocking principles.</td>
<td>abstract/figure examined</td>
<td>Abstract/result-level evidence; individual parent/child values and conditions were not verified, so no direct_HLM assignment.</td>
</tr>
<tr>
<td><a href="#reference-140">[140]</a></td>
<td>primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships</td>
<td>full-text examined</td>
<td>aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_014</code></td>
<td rowspan="1" valign="top">Aryl soft-spot cyanation</td>
<td><a href="#reference-137">[137]</a></td>
<td>Primary HLM matched-pair/statistical study of small phenyl substituents; supports aryl soft-spot substitution and electronic blocking principles.</td>
<td>abstract/figure examined</td>
<td>Abstract/result-level evidence; individual parent/child values and conditions were not verified, so no direct_HLM assignment.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_015</code></td>
<td rowspan="1" valign="top">Phenyl ortho-CH to 2-pyridyl N replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_016</code></td>
<td rowspan="1" valign="top">Phenyl meta-CH to 3-pyridyl N replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_017</code></td>
<td rowspan="1" valign="top">Phenyl para-CH to 4-pyridyl N replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_018</code></td>
<td rowspan="2" valign="top">Phenyl-to-pyrimidinyl replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-140">[140]</a></td>
<td>primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships</td>
<td>full-text examined</td>
<td>aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_019</code></td>
<td rowspan="1" valign="top">Phenyl-to-thiophene replacement</td>
<td><a href="#reference-164">[164]</a></td>
<td>primary analogue study; mouse and human microsomal metabolic stability; phenoxymethyl→oxymethyl linker-order change improved stability</td>
<td>abstract/figure examined</td>
<td>target-series evidence only; complete assay conditions not independently verified</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_020</code></td>
<td rowspan="1" valign="top">Para-phenyl-to-bicyclo[1.1.1]pentane replacement</td>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_021</code></td>
<td rowspan="2" valign="top">Ortho-phenyl-to-2-oxabicyclo[2.1.1]hexane replacement</td>
<td><a href="#reference-165">[165]</a></td>
<td>primary article; HLM examples; ortho-phenyl-to-2-oxabicyclo[2.1.1]hexane saturated bioisostere</td>
<td>abstract/figure examined</td>
<td>effects compound-dependent; accessible results do not justify universal stability direction</td>
</tr>
<tr>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_022</code></td>
<td rowspan="1" valign="top">Cyclohexyl-to-all-cis-tetrafluorocyclohexyl replacement</td>
<td><a href="#reference-166">[166]</a></td>
<td>primary matched-pair study; HLM; saturated-carbon fluorination and cyclohexyl-to-all-cis-1,2,4,5-tetrafluorocyclohexyl replacement</td>
<td>abstract/figure examined</td>
<td>context-dependent; fluorination can alter lipophilicity, conformation and permeability simultaneously</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_023</code></td>
<td rowspan="1" valign="top">Bicyclo[1.1.1]pentane bridgehead fluorination</td>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_024</code></td>
<td rowspan="1" valign="top">Benzylic CH2 to CF2 replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_025</code></td>
<td rowspan="1" valign="top">Benzylic CH2 to CMe2 replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_026</code></td>
<td rowspan="1" valign="top">Benzylic CH2 to carbonyl replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_027</code></td>
<td rowspan="1" valign="top">Benzylic CH2 to oxygen replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_028</code></td>
<td rowspan="1" valign="top">Benzylic methylene-to-NH replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_029</code></td>
<td rowspan="1" valign="top">Benzylic methylene linker to cyclopropyl linker</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_030</code></td>
<td rowspan="1" valign="top">Delete a benzylic methylene center</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_031</code></td>
<td rowspan="3" valign="top">Allylic C-H to C-F substitution</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-167">[167]</a></td>
<td>Primary medicinal-chemistry study reporting pKa changes and improved intrinsic metabolic stability for many fluorinated saturated amines.</td>
<td>abstract/figure examined</td>
<td>Strongest support is for fluorinated saturated amines; allylic and generic aliphatic fluorination remain context-dependent.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>HLM_STAB_032</code></td>
<td rowspan="4" valign="top">Aliphatic C-H to C-F substitution</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-166">[166]</a></td>
<td>primary matched-pair study; HLM; saturated-carbon fluorination and cyclohexyl-to-all-cis-1,2,4,5-tetrafluorocyclohexyl replacement</td>
<td>abstract/figure examined</td>
<td>context-dependent; fluorination can alter lipophilicity, conformation and permeability simultaneously</td>
</tr>
<tr>
<td><a href="#reference-167">[167]</a></td>
<td>Primary medicinal-chemistry study reporting pKa changes and improved intrinsic metabolic stability for many fluorinated saturated amines.</td>
<td>abstract/figure examined</td>
<td>Strongest support is for fluorinated saturated amines; allylic and generic aliphatic fluorination remain context-dependent.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>HLM_STAB_033</code></td>
<td rowspan="4" valign="top">Allylic C-H to C-D substitution</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-168">[168]</a></td>
<td>primary article; human microsomal oxidative metabolism; site-selective deuteration and lactam-ring homologation</td>
<td>abstract/figure examined</td>
<td>HLM direction visible, but complete comparable assay conditions not independently verified; metabolic switching reported</td>
</tr>
<tr>
<td><a href="#reference-160">[160]</a></td>
<td>Primary mouse, rat, and human microsome study of deuterated amlexanox; demonstrates that isotope blocking can fail because deuteration did not materially suppress CYP turnover.</td>
<td>abstract/figure examined</td>
<td>Negative/context evidence rather than a universal benefit; metabolic switching and a non-rate-limiting C-H cleavage can nullify the isotope effect.</td>
</tr>
<tr>
<td><a href="#reference-161">[161]</a></td>
<td>primary experimental study; HLM metabolism rates; N-CH3→N-CD3 reduced metabolism rates by 49.7% and 72.9% in reported comparisons</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; complete HLM assay conditions were not verified, so no direct_HLM designation</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>HLM_STAB_034</code></td>
<td rowspan="4" valign="top">Aliphatic C-H to C-D substitution</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-168">[168]</a></td>
<td>primary article; human microsomal oxidative metabolism; site-selective deuteration and lactam-ring homologation</td>
<td>abstract/figure examined</td>
<td>HLM direction visible, but complete comparable assay conditions not independently verified; metabolic switching reported</td>
</tr>
<tr>
<td><a href="#reference-160">[160]</a></td>
<td>Primary mouse, rat, and human microsome study of deuterated amlexanox; demonstrates that isotope blocking can fail because deuteration did not materially suppress CYP turnover.</td>
<td>abstract/figure examined</td>
<td>Negative/context evidence rather than a universal benefit; metabolic switching and a non-rate-limiting C-H cleavage can nullify the isotope effect.</td>
</tr>
<tr>
<td><a href="#reference-161">[161]</a></td>
<td>primary experimental study; HLM metabolism rates; N-CH3→N-CD3 reduced metabolism rates by 49.7% and 72.9% in reported comparisons</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; complete HLM assay conditions were not verified, so no direct_HLM designation</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_035</code></td>
<td rowspan="3" valign="top">Allylic n-propyl to allylic isopropyl branching</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-169">[169]</a></td>
<td>primary analogue study; HLM intrinsic clearance; branching and side-chain changes gave mixed effects, including improved isopropyl-containing analogues and a failed α-methyl edit</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; target-series specific and explicitly demonstrates nonmonotonic branching/methyl effects</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_036</code></td>
<td rowspan="3" valign="top">n-Propyl to isopropyl branching</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-169">[169]</a></td>
<td>primary analogue study; HLM intrinsic clearance; branching and side-chain changes gave mixed effects, including improved isopropyl-containing analogues and a failed α-methyl edit</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; target-series specific and explicitly demonstrates nonmonotonic branching/methyl effects</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_037</code></td>
<td rowspan="2" valign="top">Allylic CH2 to CHMe substitution</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_038</code></td>
<td rowspan="3" valign="top">Aliphatic CH2 to CHMe substitution</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-170">[170]</a></td>
<td>primary medicinal-chemistry result; human microsomal stability; linker mono-methylation</td>
<td>abstract/figure examined</td>
<td>series-specific result; stability gain traded against potency</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_039</code></td>
<td rowspan="1" valign="top">Cyclize a pentenyl allylic side chain</td>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_040</code></td>
<td rowspan="1" valign="top">Allylic segment cyclopropyl replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_041</code></td>
<td rowspan="3" valign="top">Aliphatic n-propyl-to-cyclopropyl replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_042</code></td>
<td rowspan="2" valign="top">n-Butyl to cyclobutyl cyclization</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_043</code></td>
<td rowspan="2" valign="top">n-Pentyl to cyclopentyl side-chain cyclization</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_044</code></td>
<td rowspan="2" valign="top">Allylic side-chain one-carbon shortening</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_045</code></td>
<td rowspan="3" valign="top">Terminal aliphatic side-chain one-carbon shortening</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-140">[140]</a></td>
<td>primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships</td>
<td>full-text examined</td>
<td>aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level</td>
</tr>
<tr>
<td><a href="#reference-157">[157]</a></td>
<td>Primary HLM study; reducing a large saturated carbocycle from cyclododecyl toward smaller rings strongly increased +NADPH HLM half-life in the reported series, with no-NADPH controls supporting oxidative turnover.</td>
<td>abstract/figure examined</td>
<td>Series-specific; ring contraction was favorable there, but the reverse ring-expansion card is retained only as a high-risk, site-dependent topology operation.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_046</code></td>
<td rowspan="3" valign="top">Delete one nonterminal aliphatic methylene</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-140">[140]</a></td>
<td>primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships</td>
<td>full-text examined</td>
<td>aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_047</code></td>
<td rowspan="3" valign="top">Side-chain single bond to double bond editing</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_048</code></td>
<td rowspan="3" valign="top">Linker ethylene to alkene editing</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_049</code></td>
<td rowspan="1" valign="top">Side-chain alkyne installation</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_050</code></td>
<td rowspan="1" valign="top">Linker alkyne installation</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_051</code></td>
<td rowspan="1" valign="top">Flexible four-carbon linker to 1,4-disubstituted cyclobutane</td>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_052</code></td>
<td rowspan="2" valign="top">Three-carbon linker-to-cyclopropane replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_053</code></td>
<td rowspan="2" valign="top">Ethylene linker to cyclopropyl linker</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_054</code></td>
<td rowspan="1" valign="top">Phenyl-ethyl side-chain fusion to indane</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_055</code></td>
<td rowspan="1" valign="top">Phenyl-cyclohexyl unit to tetralin ring fusion</td>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_056</code></td>
<td rowspan="1" valign="top">Biphenyl to naphthalene ring fusion</td>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_057</code></td>
<td rowspan="1" valign="top">Install an ortho,ortho'-methylene bridge across a biaryl</td>
<td><a href="#reference-159">[159]</a></td>
<td>primary analogue study; HLM stability; conformational restriction and ring-size/topology changes altered microsomal stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; nonexact linker, fusion, bridge, and cyclization cards are mechanistic family extrapolations</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_058</code></td>
<td rowspan="1" valign="top">Stereochemical inversion at a metabolism-sensitive center</td>
<td><a href="#reference-171">[171]</a></td>
<td>Primary microsomal-stability analysis demonstrating stereochemistry-dependent metabolic stability in matched stereochemical compounds.</td>
<td>abstract/figure examined</td>
<td>Stereochemical effects are highly series- and enzyme-binding-dependent; inversion has no guaranteed favorable direction.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_059</code></td>
<td rowspan="1" valign="top">Linker mono-methylation</td>
<td><a href="#reference-170">[170]</a></td>
<td>primary medicinal-chemistry result; human microsomal stability; linker mono-methylation</td>
<td>abstract/figure examined</td>
<td>series-specific result; stability gain traded against potency</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_060</code></td>
<td rowspan="1" valign="top">Soft-spot cyano substitution</td>
<td><a href="#reference-172">[172]</a></td>
<td>primary medicinal-chemistry result; metabolic-stability metric; cyano substitution at metabolically exposed carbon</td>
<td>abstract/figure examined</td>
<td>series-specific proxy; exact HLM assay details and bibliography not independently verified</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_061</code></td>
<td rowspan="2" valign="top">Aryl ether oxygen-to-methylene replacement</td>
<td><a href="#reference-173">[173]</a></td>
<td>primary HLM metabolism study; O-demethylation and aromatic hydroxylation identify ether/arene oxidative liabilities</td>
<td>abstract/figure examined</td>
<td>mechanistic pathway evidence only; replacement operations extrapolated conservatively</td>
</tr>
<tr>
<td><a href="#reference-155">[155]</a></td>
<td>Microsomal metabolite evidence includes O-demethylation and increased turnover when UDPGA was added, supporting O-alkyl ether and microsome-enabled conjugation liabilities.</td>
<td>abstract/figure examined</td>
<td>Supports source-motif mechanisms, not the exact replacement targets; conjugation depends on supplied cofactors and assay format.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_062</code></td>
<td rowspan="1" valign="top">Aryl ether oxygen deletion</td>
<td><a href="#reference-174">[174]</a></td>
<td>primary analogue chemistry/metabolism study; aryl OMe and phenol→fluoroalkoxy analogue family intended to address metabolic lability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact HLM numerical comparisons were not fully recovered; bounded-family support only</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_063</code></td>
<td rowspan="1" valign="top">Aliphatic ether oxygen deletion</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_064</code></td>
<td rowspan="1" valign="top">Internal linker oxygen-to-methylene replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_065</code></td>
<td rowspan="1" valign="top">Aryl methyl ether to difluoromethyl ether</td>
<td><a href="#reference-174">[174]</a></td>
<td>primary analogue chemistry/metabolism study; aryl OMe and phenol→fluoroalkoxy analogue family intended to address metabolic lability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact HLM numerical comparisons were not fully recovered; bounded-family support only</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_066</code></td>
<td rowspan="2" valign="top">Aryl methyl ether to trifluoromethyl ether</td>
<td><a href="#reference-174">[174]</a></td>
<td>primary analogue chemistry/metabolism study; aryl OMe and phenol→fluoroalkoxy analogue family intended to address metabolic lability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact HLM numerical comparisons were not fully recovered; bounded-family support only</td>
</tr>
<tr>
<td><a href="#reference-155">[155]</a></td>
<td>Microsomal metabolite evidence includes O-demethylation and increased turnover when UDPGA was added, supporting O-alkyl ether and microsome-enabled conjugation liabilities.</td>
<td>abstract/figure examined</td>
<td>Supports source-motif mechanisms, not the exact replacement targets; conjugation depends on supplied cofactors and assay format.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_067</code></td>
<td rowspan="1" valign="top">Alpha-difluoro ether replacement</td>
<td><a href="#reference-173">[173]</a></td>
<td>primary HLM metabolism study; O-demethylation and aromatic hydroxylation identify ether/arene oxidative liabilities</td>
<td>abstract/figure examined</td>
<td>mechanistic pathway evidence only; replacement operations extrapolated conservatively</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_068</code></td>
<td rowspan="1" valign="top">O-Alkyl-to-O-cyclopropyl ether replacement</td>
<td><a href="#reference-173">[173]</a></td>
<td>primary HLM metabolism study; O-demethylation and aromatic hydroxylation identify ether/arene oxidative liabilities</td>
<td>abstract/figure examined</td>
<td>mechanistic pathway evidence only; replacement operations extrapolated conservatively</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_069</code></td>
<td rowspan="2" valign="top">Ether-to-carbamate replacement</td>
<td><a href="#reference-173">[173]</a></td>
<td>primary HLM metabolism study; O-demethylation and aromatic hydroxylation identify ether/arene oxidative liabilities</td>
<td>abstract/figure examined</td>
<td>mechanistic pathway evidence only; replacement operations extrapolated conservatively</td>
</tr>
<tr>
<td><a href="#reference-155">[155]</a></td>
<td>Microsomal metabolite evidence includes O-demethylation and increased turnover when UDPGA was added, supporting O-alkyl ether and microsome-enabled conjugation liabilities.</td>
<td>abstract/figure examined</td>
<td>Supports source-motif mechanisms, not the exact replacement targets; conjugation depends on supplied cofactors and assay format.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_070</code></td>
<td rowspan="2" valign="top">Alkyl-to-heteroaryl ether replacement</td>
<td><a href="#reference-173">[173]</a></td>
<td>primary HLM metabolism study; O-demethylation and aromatic hydroxylation identify ether/arene oxidative liabilities</td>
<td>abstract/figure examined</td>
<td>mechanistic pathway evidence only; replacement operations extrapolated conservatively</td>
</tr>
<tr>
<td><a href="#reference-155">[155]</a></td>
<td>Microsomal metabolite evidence includes O-demethylation and increased turnover when UDPGA was added, supporting O-alkyl ether and microsome-enabled conjugation liabilities.</td>
<td>abstract/figure examined</td>
<td>Supports source-motif mechanisms, not the exact replacement targets; conjugation depends on supplied cofactors and assay format.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_071</code></td>
<td rowspan="1" valign="top">Ether-linker direction reversal</td>
<td><a href="#reference-164">[164]</a></td>
<td>primary analogue study; mouse and human microsomal metabolic stability; phenoxymethyl→oxymethyl linker-order change improved stability</td>
<td>abstract/figure examined</td>
<td>target-series evidence only; complete assay conditions not independently verified</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_072</code></td>
<td rowspan="1" valign="top">Acyclic N-alkyl amine-to-azetidine replacement</td>
<td><a href="#reference-175">[175]</a></td>
<td>Primary medicinal-chemistry study with HLM/hepatocyte profiling; saturated N-heterocycle size/basicity changes, including azetidine-containing analogues, altered metabolic stability.</td>
<td>abstract/figure examined</td>
<td>Target-series evidence; ring expansion is not intrinsically favorable and is retained as high-risk exploratory editing.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_073</code></td>
<td rowspan="3" valign="top">Acyclic N-alkyl amine to pyrrolidine cyclization</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-175">[175]</a></td>
<td>Primary medicinal-chemistry study with HLM/hepatocyte profiling; saturated N-heterocycle size/basicity changes, including azetidine-containing analogues, altered metabolic stability.</td>
<td>abstract/figure examined</td>
<td>Target-series evidence; ring expansion is not intrinsically favorable and is retained as high-risk exploratory editing.</td>
</tr>
<tr>
<td><a href="#reference-176">[176]</a></td>
<td>primary analogue study; metabolic-stability ratios; acyclic/aromatic amine pendant→pyrrolidine or piperidine improved stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact HLM assay conditions were not recovered</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_074</code></td>
<td rowspan="1" valign="top">Acyclic N-alkyl amine to piperidine cyclization</td>
<td><a href="#reference-176">[176]</a></td>
<td>primary analogue study; metabolic-stability ratios; acyclic/aromatic amine pendant→pyrrolidine or piperidine improved stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact HLM assay conditions were not recovered</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_075</code></td>
<td rowspan="1" valign="top">N-Methyl amine to N-cyclopropyl amine</td>
<td><a href="#reference-177">[177]</a></td>
<td>primary analogue study; HLM compound remaining; N-cyclopropyl analogue reported 81% remaining at 30 min</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; the exact parent comparator required for direct-HLM verification was not visible</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_076</code></td>
<td rowspan="3" valign="top">Oxidation-prone N-alkyl amine to amide</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-142">[142]</a></td>
<td>Primary amine-isostere study; an N,N,O-trisubstituted hydroxylamine analogue showed increased oxidative stability in HLM relative to an amine comparator.</td>
<td>abstract/figure examined</td>
<td>Exact support is strongest for the hydroxylamine edit; amide/carbamate/sulfonamide/deletion cards use the demonstrated amine-oxidation liability mechanistically.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_077</code></td>
<td rowspan="3" valign="top">Oxidation-prone N-alkyl amine to carbamate</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-142">[142]</a></td>
<td>Primary amine-isostere study; an N,N,O-trisubstituted hydroxylamine analogue showed increased oxidative stability in HLM relative to an amine comparator.</td>
<td>abstract/figure examined</td>
<td>Exact support is strongest for the hydroxylamine edit; amide/carbamate/sulfonamide/deletion cards use the demonstrated amine-oxidation liability mechanistically.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_078</code></td>
<td rowspan="3" valign="top">Oxidation-prone N-alkyl amine to sulfonamide</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-142">[142]</a></td>
<td>Primary amine-isostere study; an N,N,O-trisubstituted hydroxylamine analogue showed increased oxidative stability in HLM relative to an amine comparator.</td>
<td>abstract/figure examined</td>
<td>Exact support is strongest for the hydroxylamine edit; amide/carbamate/sulfonamide/deletion cards use the demonstrated amine-oxidation liability mechanistically.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>HLM_STAB_079</code></td>
<td rowspan="4" valign="top">Tertiary-amine N-dealkylation by one-substituent deletion</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-142">[142]</a></td>
<td>Primary amine-isostere study; an N,N,O-trisubstituted hydroxylamine analogue showed increased oxidative stability in HLM relative to an amine comparator.</td>
<td>abstract/figure examined</td>
<td>Exact support is strongest for the hydroxylamine edit; amide/carbamate/sulfonamide/deletion cards use the demonstrated amine-oxidation liability mechanistically.</td>
</tr>
<tr>
<td><a href="#reference-143">[143]</a></td>
<td>Primary SAR study; morpholine was identified as a microsomal oxidation liability and 2,6-dimethylmorpholine markedly improved liver-microsome stability.</td>
<td>abstract/figure examined</td>
<td>Exact positive evidence is for the dimethylmorpholine series; other alpha-branching/deactivation cards are family-level mechanistic extrapolations.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_080</code></td>
<td rowspan="3" valign="top">Secondary-amine N-dealkylation by one-substituent deletion</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-142">[142]</a></td>
<td>Primary amine-isostere study; an N,N,O-trisubstituted hydroxylamine analogue showed increased oxidative stability in HLM relative to an amine comparator.</td>
<td>abstract/figure examined</td>
<td>Exact support is strongest for the hydroxylamine edit; amide/carbamate/sulfonamide/deletion cards use the demonstrated amine-oxidation liability mechanistically.</td>
</tr>
<tr>
<td><a href="#reference-143">[143]</a></td>
<td>Primary SAR study; morpholine was identified as a microsomal oxidation liability and 2,6-dimethylmorpholine markedly improved liver-microsome stability.</td>
<td>abstract/figure examined</td>
<td>Exact positive evidence is for the dimethylmorpholine series; other alpha-branching/deactivation cards are family-level mechanistic extrapolations.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_081</code></td>
<td rowspan="3" valign="top">Oxidation-prone amine side-chain deletion</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-142">[142]</a></td>
<td>Primary amine-isostere study; an N,N,O-trisubstituted hydroxylamine analogue showed increased oxidative stability in HLM relative to an amine comparator.</td>
<td>abstract/figure examined</td>
<td>Exact support is strongest for the hydroxylamine edit; amide/carbamate/sulfonamide/deletion cards use the demonstrated amine-oxidation liability mechanistically.</td>
</tr>
<tr>
<td><a href="#reference-143">[143]</a></td>
<td>Primary SAR study; morpholine was identified as a microsomal oxidation liability and 2,6-dimethylmorpholine markedly improved liver-microsome stability.</td>
<td>abstract/figure examined</td>
<td>Exact positive evidence is for the dimethylmorpholine series; other alpha-branching/deactivation cards are family-level mechanistic extrapolations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_082</code></td>
<td rowspan="1" valign="top">Delete a directly attached oxidation-prone amino substituent</td>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_083</code></td>
<td rowspan="1" valign="top">Beta-fluorination adjacent to a basic amine</td>
<td><a href="#reference-167">[167]</a></td>
<td>Primary medicinal-chemistry study reporting pKa changes and improved intrinsic metabolic stability for many fluorinated saturated amines.</td>
<td>abstract/figure examined</td>
<td>Strongest support is for fluorinated saturated amines; allylic and generic aliphatic fluorination remain context-dependent.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_084</code></td>
<td rowspan="1" valign="top">Amine alpha-CH2 to alpha-CHF substitution</td>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_085</code></td>
<td rowspan="1" valign="top">Amine alpha-carbon difluorination</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_086</code></td>
<td rowspan="3" valign="top">Amine alpha-CH2 mono-methylation</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-143">[143]</a></td>
<td>Primary SAR study; morpholine was identified as a microsomal oxidation liability and 2,6-dimethylmorpholine markedly improved liver-microsome stability.</td>
<td>abstract/figure examined</td>
<td>Exact positive evidence is for the dimethylmorpholine series; other alpha-branching/deactivation cards are family-level mechanistic extrapolations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_087</code></td>
<td rowspan="1" valign="top">Alpha-amino carbon gem-dimethylation</td>
<td><a href="#reference-143">[143]</a></td>
<td>Primary SAR study; morpholine was identified as a microsomal oxidation liability and 2,6-dimethylmorpholine markedly improved liver-microsome stability.</td>
<td>abstract/figure examined</td>
<td>Exact positive evidence is for the dimethylmorpholine series; other alpha-branching/deactivation cards are family-level mechanistic extrapolations.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>HLM_STAB_088</code></td>
<td rowspan="5" valign="top">Piperidine ring carbon to morpholine oxygen replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td><a href="#reference-143">[143]</a></td>
<td>Primary SAR study; morpholine was identified as a microsomal oxidation liability and 2,6-dimethylmorpholine markedly improved liver-microsome stability.</td>
<td>abstract/figure examined</td>
<td>Exact positive evidence is for the dimethylmorpholine series; other alpha-branching/deactivation cards are family-level mechanistic extrapolations.</td>
</tr>
<tr>
<td><a href="#reference-176">[176]</a></td>
<td>primary analogue study; metabolic-stability ratios; acyclic/aromatic amine pendant→pyrrolidine or piperidine improved stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact HLM assay conditions were not recovered</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_089</code></td>
<td rowspan="2" valign="top">Primary alkyl amine to primary amide replacement</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-150">[150]</a></td>
<td>primary series SAR/MetID study; HLM and mouse microsomal stability; fluorination, carbon substitution, aza/amine editing, and metabolic switching</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; series-specific and mixed outcomes; several mapped amine/soft-spot cards use mechanism-level rather than exact matched-pair support</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_090</code></td>
<td rowspan="1" valign="top">Tertiary-amine-to-N,N,O-trisubstituted hydroxylamine isostere</td>
<td><a href="#reference-142">[142]</a></td>
<td>Primary amine-isostere study; an N,N,O-trisubstituted hydroxylamine analogue showed increased oxidative stability in HLM relative to an amine comparator.</td>
<td>abstract/figure examined</td>
<td>Exact support is strongest for the hydroxylamine edit; amide/carbamate/sulfonamide/deletion cards use the demonstrated amine-oxidation liability mechanistically.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_091</code></td>
<td rowspan="1" valign="top">Azaspiro nitrogen-position isomerization</td>
<td><a href="#reference-178">[178]</a></td>
<td>primary article; HLM model compounds; 2-azaspiro[3.3]heptane-to-1-azaspiro[3.3]heptane nitrogen-position isomerization</td>
<td>abstract/figure examined</td>
<td>1-aza improved versus 2-aza in the reported pair, while both were less stable than piperidine; strongly context-dependent</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_092</code></td>
<td rowspan="3" valign="top">Piperidine to pyrrolidine ring contraction</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-175">[175]</a></td>
<td>Primary medicinal-chemistry study with HLM/hepatocyte profiling; saturated N-heterocycle size/basicity changes, including azetidine-containing analogues, altered metabolic stability.</td>
<td>abstract/figure examined</td>
<td>Target-series evidence; ring expansion is not intrinsically favorable and is retained as high-risk exploratory editing.</td>
</tr>
<tr>
<td><a href="#reference-179">[179]</a></td>
<td>primary lead-optimization study; HLM stability reported at 0.5 and 6 μM; piperidine→pyrrolidine ring contraction in the optimized series</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; causal isolation of ring contraction from other series changes was not fully verified</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_093</code></td>
<td rowspan="1" valign="top">Piperidine-to-azetidine ring contraction</td>
<td><a href="#reference-175">[175]</a></td>
<td>Primary medicinal-chemistry study with HLM/hepatocyte profiling; saturated N-heterocycle size/basicity changes, including azetidine-containing analogues, altered metabolic stability.</td>
<td>abstract/figure examined</td>
<td>Target-series evidence; ring expansion is not intrinsically favorable and is retained as high-risk exploratory editing.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_094</code></td>
<td rowspan="1" valign="top">Morpholine-to-2,6-dimethylmorpholine shielding</td>
<td><a href="#reference-143">[143]</a></td>
<td>Primary SAR study; morpholine was identified as a microsomal oxidation liability and 2,6-dimethylmorpholine markedly improved liver-microsome stability.</td>
<td>abstract/figure examined</td>
<td>Exact positive evidence is for the dimethylmorpholine series; other alpha-branching/deactivation cards are family-level mechanistic extrapolations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_095</code></td>
<td rowspan="1" valign="top">N-Methyl CH3 to N-CD3 substitution</td>
<td><a href="#reference-161">[161]</a></td>
<td>primary experimental study; HLM metabolism rates; N-CH3→N-CD3 reduced metabolism rates by 49.7% and 72.9% in reported comparisons</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; complete HLM assay conditions were not verified, so no direct_HLM designation</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_096</code></td>
<td rowspan="2" valign="top">Ester to amide replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td><a href="#reference-152">[152]</a></td>
<td>primary analogue study; HLM stability; amide and oxadiazole bioisosteres were more stable than the parent series member</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact oxadiazole regioisomer and full numerical assay details were not recovered; nonexact oxadiazole card is mechanistic-family support</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_097</code></td>
<td rowspan="1" valign="top">Ester-to-carbamate replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_098</code></td>
<td rowspan="1" valign="top">Ester-carbonyl-to-methylene ether replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_099</code></td>
<td rowspan="1" valign="top">Ester-unit contraction to ether</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_100</code></td>
<td rowspan="1" valign="top">Ester-to-ketone replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_101</code></td>
<td rowspan="3" valign="top">Ester to 1,2,4-oxadiazole replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td><a href="#reference-152">[152]</a></td>
<td>primary analogue study; HLM stability; amide and oxadiazole bioisosteres were more stable than the parent series member</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact oxadiazole regioisomer and full numerical assay details were not recovered; nonexact oxadiazole card is mechanistic-family support</td>
</tr>
<tr>
<td><a href="#reference-180">[180]</a></td>
<td>primary analogue study; microsomal metabolic stability; ester→1,2,4-oxadiazole replacement</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; full matched HLM values and conditions were not verified</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_102</code></td>
<td rowspan="1" valign="top">Ester to 1,3,4-oxadiazole replacement</td>
<td><a href="#reference-152">[152]</a></td>
<td>primary analogue study; HLM stability; amide and oxadiazole bioisosteres were more stable than the parent series member</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact oxadiazole regioisomer and full numerical assay details were not recovered; nonexact oxadiazole card is mechanistic-family support</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_103</code></td>
<td rowspan="1" valign="top">Ester-to-1,2,3-triazole replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_104</code></td>
<td rowspan="2" valign="top">Ester to 1,2,4-triazole replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td><a href="#reference-181">[181]</a></td>
<td>primary analogue study; human and mouse microsomal plus hepatocyte stability; amide→1,2,4-triazole improved metabolic stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact comparison is amide→triazole; ester→triazole use is mechanistic extrapolation rather than an exact edit</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_105</code></td>
<td rowspan="1" valign="top">Sterically shield a hydrolysis-prone amide</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_106</code></td>
<td rowspan="1" valign="top">Sterically shield a hydrolysis-prone carbamate</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_107</code></td>
<td rowspan="2" valign="top">Amide N-methylation</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td><a href="#reference-148">[148]</a></td>
<td>Primary microsomal-stability study supporting steric shielding of metabolically labile amide environments.</td>
<td>abstract/figure examined</td>
<td>Proxy/series-specific evidence; direct comparable human-HLM parent/child values were not verified.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_108</code></td>
<td rowspan="2" valign="top">Carbamate N-methylation</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td><a href="#reference-148">[148]</a></td>
<td>Primary microsomal-stability study supporting steric shielding of metabolically labile amide environments.</td>
<td>abstract/figure examined</td>
<td>Proxy/series-specific evidence; direct comparable human-HLM parent/child values were not verified.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_109</code></td>
<td rowspan="1" valign="top">Reverse-amide replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_110</code></td>
<td rowspan="1" valign="top">Amide-to-1,2,4-oxadiazole replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_111</code></td>
<td rowspan="1" valign="top">Amide-to-1,3,4-oxadiazole replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_112</code></td>
<td rowspan="1" valign="top">Amide-to-1,2,3-triazole replacement</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_113</code></td>
<td rowspan="1" valign="top">Amide to 1,2,4-triazole replacement</td>
<td><a href="#reference-181">[181]</a></td>
<td>primary analogue study; human and mouse microsomal plus hepatocyte stability; amide→1,2,4-triazole improved metabolic stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact comparison is amide→triazole; ester→triazole use is mechanistic extrapolation rather than an exact edit</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_114</code></td>
<td rowspan="1" valign="top">Carbamate cyclization to oxazolidinone</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_115</code></td>
<td rowspan="1" valign="top">Amide-linker deletion</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_116</code></td>
<td rowspan="1" valign="top">Carbamate-to-ether simplification</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_117</code></td>
<td rowspan="1" valign="top">Carbamate-unit deletion</td>
<td><a href="#reference-151">[151]</a></td>
<td>Primary HLM matched-pair analysis under +NADPH and −NADPH conditions; identifies functional groups showing NADPH-independent microsomal lability and supports hydrolysis-aware isostere redesign.</td>
<td>abstract/figure examined</td>
<td>Family/table-level support; not every listed isostere was independently verified as an exact beneficial parent/child HLM pair.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_118</code></td>
<td rowspan="1" valign="top">Lactam ring expansion</td>
<td><a href="#reference-168">[168]</a></td>
<td>primary article; human microsomal oxidative metabolism; site-selective deuteration and lactam-ring homologation</td>
<td>abstract/figure examined</td>
<td>HLM direction visible, but complete comparable assay conditions not independently verified; metabolic switching reported</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_119</code></td>
<td rowspan="3" valign="top">Thioether to sulfone replacement</td>
<td><a href="#reference-146">[146]</a></td>
<td>Primary HLM/recombinant-CYP metabolism study establishing microsomal thioether S-oxidation.</td>
<td>abstract/figure examined</td>
<td>Supports the sulfur-oxidation liability mechanistically; individual replacement operations were not tested as matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-182">[182]</a></td>
<td>primary medicinal-chemistry article; oxidized sulfur analogues including sulfoxide and sulfone in metabolic-stability optimization</td>
<td>abstract/figure examined</td>
<td>abstract/search-result evidence only; exact HLM matched-pair values not independently verified</td>
</tr>
<tr>
<td><a href="#reference-162">[162]</a></td>
<td>primary analogue property study; HLM stability; S-cyclopropyl sulfilimines showed generally high HLM stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; sulfilimine is the directly bounded family; sulfone, sulfoxide, ether, and carbon-linker cards are mechanistic sulfur-oxidation extrapolations</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_120</code></td>
<td rowspan="3" valign="top">Thioether to sulfoxide replacement</td>
<td><a href="#reference-146">[146]</a></td>
<td>Primary HLM/recombinant-CYP metabolism study establishing microsomal thioether S-oxidation.</td>
<td>abstract/figure examined</td>
<td>Supports the sulfur-oxidation liability mechanistically; individual replacement operations were not tested as matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-182">[182]</a></td>
<td>primary medicinal-chemistry article; oxidized sulfur analogues including sulfoxide and sulfone in metabolic-stability optimization</td>
<td>abstract/figure examined</td>
<td>abstract/search-result evidence only; exact HLM matched-pair values not independently verified</td>
</tr>
<tr>
<td><a href="#reference-162">[162]</a></td>
<td>primary analogue property study; HLM stability; S-cyclopropyl sulfilimines showed generally high HLM stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; sulfilimine is the directly bounded family; sulfone, sulfoxide, ether, and carbon-linker cards are mechanistic sulfur-oxidation extrapolations</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_121</code></td>
<td rowspan="3" valign="top">Thioether to ether replacement</td>
<td><a href="#reference-146">[146]</a></td>
<td>Primary HLM/recombinant-CYP metabolism study establishing microsomal thioether S-oxidation.</td>
<td>abstract/figure examined</td>
<td>Supports the sulfur-oxidation liability mechanistically; individual replacement operations were not tested as matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-162">[162]</a></td>
<td>primary analogue property study; HLM stability; S-cyclopropyl sulfilimines showed generally high HLM stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; sulfilimine is the directly bounded family; sulfone, sulfoxide, ether, and carbon-linker cards are mechanistic sulfur-oxidation extrapolations</td>
</tr>
<tr>
<td><a href="#reference-183">[183]</a></td>
<td>primary microsomal metabolism study; sulfur oxidation supports thioether oxidative-liability mechanism</td>
<td>abstract/figure examined</td>
<td>non-drug insecticide context; mechanism support only</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_122</code></td>
<td rowspan="3" valign="top">Thioether to methylene linker replacement</td>
<td><a href="#reference-146">[146]</a></td>
<td>Primary HLM/recombinant-CYP metabolism study establishing microsomal thioether S-oxidation.</td>
<td>abstract/figure examined</td>
<td>Supports the sulfur-oxidation liability mechanistically; individual replacement operations were not tested as matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-162">[162]</a></td>
<td>primary analogue property study; HLM stability; S-cyclopropyl sulfilimines showed generally high HLM stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; sulfilimine is the directly bounded family; sulfone, sulfoxide, ether, and carbon-linker cards are mechanistic sulfur-oxidation extrapolations</td>
</tr>
<tr>
<td><a href="#reference-183">[183]</a></td>
<td>primary microsomal metabolism study; sulfur oxidation supports thioether oxidative-liability mechanism</td>
<td>abstract/figure examined</td>
<td>non-drug insecticide context; mechanism support only</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_123</code></td>
<td rowspan="2" valign="top">Alpha-branched shielding of a thioether</td>
<td><a href="#reference-146">[146]</a></td>
<td>Primary HLM/recombinant-CYP metabolism study establishing microsomal thioether S-oxidation.</td>
<td>abstract/figure examined</td>
<td>Supports the sulfur-oxidation liability mechanistically; individual replacement operations were not tested as matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-147">[147]</a></td>
<td>Primary thioether-lipid medicinal-chemistry study; steric redesign around oxidizable sulfur-containing motifs supports alpha-site shielding.</td>
<td>abstract/figure examined</td>
<td>Prodrug/lipid-like series; retained only as indirect mechanistic support transferable to ordinary small molecules with caution.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_124</code></td>
<td rowspan="1" valign="top">S-Cyclopropyl thioether to sulfilimine replacement</td>
<td><a href="#reference-162">[162]</a></td>
<td>primary analogue property study; HLM stability; S-cyclopropyl sulfilimines showed generally high HLM stability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; sulfilimine is the directly bounded family; sulfone, sulfoxide, ether, and carbon-linker cards are mechanistic sulfur-oxidation extrapolations</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_125</code></td>
<td rowspan="1" valign="top">Trim a methoxyethyl sulfone side chain to methyl</td>
<td><a href="#reference-140">[140]</a></td>
<td>primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships</td>
<td>full-text examined</td>
<td>aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_126</code></td>
<td rowspan="2" valign="top">Phenolic-OH deletion</td>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td><a href="#reference-154">[154]</a></td>
<td>primary medicinal-chemistry article; phenol glucuronidation liability; phenol-to-aminopyrimidine redesign</td>
<td>abstract/figure examined</td>
<td>conjugation relevance depends on microsomal cofactors/assay setup; exact support is strongest for the aminopyrimidine replacement</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_127</code></td>
<td rowspan="1" valign="top">Catechol hydroxyl deletion</td>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_128</code></td>
<td rowspan="3" valign="top">Aniline-NH2 deletion</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-145">[145]</a></td>
<td>Primary aniline-bioisostere study; 1-aminonorbornanes showed low oxidative processing in HLM/RLM and were proposed as aniline replacements.</td>
<td>abstract/figure examined</td>
<td>Exact evidence is strongest for aminonorbornane replacement; deletion, masking, shielding, and aza-ring edits use the aniline-liability mechanism indirectly.</td>
</tr>
<tr>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_129</code></td>
<td rowspan="2" valign="top">Phenolic-OH methyl masking</td>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td><a href="#reference-154">[154]</a></td>
<td>primary medicinal-chemistry article; phenol glucuronidation liability; phenol-to-aminopyrimidine redesign</td>
<td>abstract/figure examined</td>
<td>conjugation relevance depends on microsomal cofactors/assay setup; exact support is strongest for the aminopyrimidine replacement</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_130</code></td>
<td rowspan="1" valign="top">Catechol selective O-methyl masking</td>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_131</code></td>
<td rowspan="2" valign="top">Aniline acyl masking</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-145">[145]</a></td>
<td>Primary aniline-bioisostere study; 1-aminonorbornanes showed low oxidative processing in HLM/RLM and were proposed as aniline replacements.</td>
<td>abstract/figure examined</td>
<td>Exact evidence is strongest for aminonorbornane replacement; deletion, masking, shielding, and aza-ring edits use the aniline-liability mechanism indirectly.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_132</code></td>
<td rowspan="2" valign="top">Phenol ortho-methyl shielding</td>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td><a href="#reference-154">[154]</a></td>
<td>primary medicinal-chemistry article; phenol glucuronidation liability; phenol-to-aminopyrimidine redesign</td>
<td>abstract/figure examined</td>
<td>conjugation relevance depends on microsomal cofactors/assay setup; exact support is strongest for the aminopyrimidine replacement</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_133</code></td>
<td rowspan="1" valign="top">Flank-methyl shielding of a catechol</td>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_134</code></td>
<td rowspan="3" valign="top">Aniline ortho-methyl shielding</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-145">[145]</a></td>
<td>Primary aniline-bioisostere study; 1-aminonorbornanes showed low oxidative processing in HLM/RLM and were proposed as aniline replacements.</td>
<td>abstract/figure examined</td>
<td>Exact evidence is strongest for aminonorbornane replacement; deletion, masking, shielding, and aza-ring edits use the aniline-liability mechanism indirectly.</td>
</tr>
<tr>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_135</code></td>
<td rowspan="1" valign="top">Phenol ortho-fluoro electronic deactivation</td>
<td><a href="#reference-154">[154]</a></td>
<td>primary medicinal-chemistry article; phenol glucuronidation liability; phenol-to-aminopyrimidine redesign</td>
<td>abstract/figure examined</td>
<td>conjugation relevance depends on microsomal cofactors/assay setup; exact support is strongest for the aminopyrimidine replacement</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_136</code></td>
<td rowspan="1" valign="top">Aniline ortho-fluoro electronic deactivation</td>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_137</code></td>
<td rowspan="2" valign="top">Hydroxyphenyl carbon-to-nitrogen replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_138</code></td>
<td rowspan="2" valign="top">Dihydroxyphenyl carbon-to-nitrogen replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-153">[153]</a></td>
<td>Primary structural glucuronidation study supporting the dependence of conjugation on phenolic/catecholic structure and local electronics/sterics.</td>
<td>abstract/figure examined</td>
<td>Conjugation evidence is pathway-specific and does not establish improvement in standard NADPH-only HLM assays.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>HLM_STAB_139</code></td>
<td rowspan="3" valign="top">Aniline-to-2-aminopyridine replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-149">[149]</a></td>
<td>primary full article; HLM metabolite identification; piperazine/piperidine oxidation, N-dealkylation and oxidative deamination</td>
<td>full-text examined</td>
<td>mechanistic support for amine-centered edits; most final edits are not exact matched pairs in this source</td>
</tr>
<tr>
<td><a href="#reference-145">[145]</a></td>
<td>Primary aniline-bioisostere study; 1-aminonorbornanes showed low oxidative processing in HLM/RLM and were proposed as aniline replacements.</td>
<td>abstract/figure examined</td>
<td>Exact evidence is strongest for aminonorbornane replacement; deletion, masking, shielding, and aza-ring edits use the aniline-liability mechanism indirectly.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_140</code></td>
<td rowspan="1" valign="top">Phenol-to-2-aminopyrimidine bioisostere</td>
<td><a href="#reference-154">[154]</a></td>
<td>primary medicinal-chemistry article; phenol glucuronidation liability; phenol-to-aminopyrimidine redesign</td>
<td>abstract/figure examined</td>
<td>conjugation relevance depends on microsomal cofactors/assay setup; exact support is strongest for the aminopyrimidine replacement</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_141</code></td>
<td rowspan="1" valign="top">Aniline-to-1-aminonorbornane replacement</td>
<td><a href="#reference-145">[145]</a></td>
<td>Primary aniline-bioisostere study; 1-aminonorbornanes showed low oxidative processing in HLM/RLM and were proposed as aniline replacements.</td>
<td>abstract/figure examined</td>
<td>Exact evidence is strongest for aminonorbornane replacement; deletion, masking, shielding, and aza-ring edits use the aniline-liability mechanism indirectly.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_142</code></td>
<td rowspan="1" valign="top">Phenol to difluoromethyl ether masking</td>
<td><a href="#reference-174">[174]</a></td>
<td>primary analogue chemistry/metabolism study; aryl OMe and phenol→fluoroalkoxy analogue family intended to address metabolic lability</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; exact HLM numerical comparisons were not fully recovered; bounded-family support only</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_143</code></td>
<td rowspan="2" valign="top">Install a terminal alcohol on a solvent-exposed alkyl group</td>
<td><a href="#reference-140">[140]</a></td>
<td>primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships</td>
<td>full-text examined</td>
<td>aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level</td>
</tr>
<tr>
<td><a href="#reference-184">[184]</a></td>
<td>primary medicinal-chemistry study; hydroxylated analogues, reduced lipophilicity and microsomal-clearance behavior</td>
<td>abstract/figure examined</td>
<td>bounded physicochemical rationale only; hydroxyl installation can create phase-II or permeability liabilities</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_144</code></td>
<td rowspan="2" valign="top">Pyrazole N-H to N-ethyl masking</td>
<td><a href="#reference-140">[140]</a></td>
<td>primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships</td>
<td>full-text examined</td>
<td>aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level</td>
</tr>
<tr>
<td><a href="#reference-185">[185]</a></td>
<td>primary analogue study; microsomal metabolism; N-methylation at the heterocyclic nitrogen was protective in the reported series</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; narrow heterocycle series, so transferability is uncertain</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_145</code></td>
<td rowspan="2" valign="top">Aliphatic linker CH2 to oxygen replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td><a href="#reference-140">[140]</a></td>
<td>primary cross-company MMPA; HLM clearance plus logD; para-H→Cl, pyrazole N-H→N-Et, sulfone-chain trimming, and transform-level logD/HLM relationships</td>
<td>full-text examined</td>
<td>aggregate transformation statistics rather than verified single parent/child HLM pairs; general lipophilicity cards are family/descriptor-level</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_146</code></td>
<td rowspan="1" valign="top">Linker carbon-to-nitrogen replacement</td>
<td><a href="#reference-138">[138]</a></td>
<td>Primary matched-pair analysis of methylene substitutions/replacements; supports local C-H blocking, deletion, branching, linker editing, and topology-oriented methylene redesign.</td>
<td>abstract/figure examined</td>
<td>Only four of the reported transformation classes were statistically beneficial in the abstract-level summary; individual concrete cards therefore remain heuristic/mechanistic rather than direct HLM claims.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_147</code></td>
<td rowspan="1" valign="top">Cyclohexane-to-cyclopentane ring contraction</td>
<td><a href="#reference-157">[157]</a></td>
<td>Primary HLM study; reducing a large saturated carbocycle from cyclododecyl toward smaller rings strongly increased +NADPH HLM half-life in the reported series, with no-NADPH controls supporting oxidative turnover.</td>
<td>abstract/figure examined</td>
<td>Series-specific; ring contraction was favorable there, but the reverse ring-expansion card is retained only as a high-risk, site-dependent topology operation.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_148</code></td>
<td rowspan="2" valign="top">Cyclohexane carbon-to-oxygen ring-atom replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-157">[157]</a></td>
<td>Primary HLM study; reducing a large saturated carbocycle from cyclododecyl toward smaller rings strongly increased +NADPH HLM half-life in the reported series, with no-NADPH controls supporting oxidative turnover.</td>
<td>abstract/figure examined</td>
<td>Series-specific; ring contraction was favorable there, but the reverse ring-expansion card is retained only as a high-risk, site-dependent topology operation.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_149</code></td>
<td rowspan="2" valign="top">Cyclohexyl-to-bicyclo[3.1.0]hexyl topology replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>HLM_STAB_150</code></td>
<td rowspan="2" valign="top">Piperidine-to-3-azabicyclo[3.1.0]hexane topology replacement</td>
<td><a href="#reference-141">[141]</a></td>
<td>Primary matched-pair analysis of disubstituted benzene-to-heterocycle transforms; 45 transforms were analyzed for HLM effects, with a subset statistically beneficial.</td>
<td>abstract/figure examined</td>
<td>abstract/figure only; 45 transforms and 12 beneficial reported, but exact beneficial position-specific identities were not recoverable; family-level support</td>
</tr>
<tr>
<td><a href="#reference-156">[156]</a></td>
<td>Primary medicinal-chemistry study; phenyl-to-saturated bridged bicyclic mimetics and bridgehead fluorination improved microsomal stability in the reported series.</td>
<td>abstract/figure examined</td>
<td>Accessible result excerpts, not full primary-result examination; support for generic linker/cyclization cards is topology-family level.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_151</code></td>
<td rowspan="1" valign="top">tert-Butyl-to-1-(trifluoromethyl)cyclopropyl replacement</td>
<td><a href="#reference-144">[144]</a></td>
<td>Primary medicinal-chemistry study; tert-butyl oxidation was mitigated by 1-(trifluoromethyl)cyclopropyl replacement, with improved in-vitro/in-vivo metabolic stability across examples.</td>
<td>abstract/figure examined</td>
<td>Exact full HLM tables and assay conditions were not examined; evidence is not upgraded to direct_HLM.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_152</code></td>
<td rowspan="1" valign="top">Saturated aza-ring carbon-to-silicon replacement</td>
<td><a href="#reference-186">[186]</a></td>
<td>Primary silicon medicinal-chemistry study including HLM stability of azasiline/silicon-containing analogues.</td>
<td>abstract/figure examined</td>
<td>Narrow chemical class; carbon-to-silicon substitution can create new oxidation chemistry and is a special case.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>HLM_STAB_153</code></td>
<td rowspan="1" valign="top">Propose an HLM stability edit using model-internal knowledge</td>
<td>—</td>
<td>Model-internal knowledge added during the merge.</td>
<td>Not applicable</td>
<td>No literature source was assigned.</td>
</tr>
</tbody>
</table>

## PERM

Target property: Caco-2 A-to-B apparent permeability

### Editing idea–source mapping

<table>
<thead>
<tr>
<th scope="col">Editing idea ID</th>
<th scope="col">Editing idea name</th>
<th scope="col">Literature citation</th>
<th scope="col">Evidence and support</th>
<th scope="col">Review depth</th>
<th scope="col">Limitations / notes</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="4" valign="top"><code>CACO2_PERM_001</code></td>
<td rowspan="4" valign="top">Reduce exposed hydrogen-bond donation</td>
<td><a href="#reference-187">[187]</a></td>
<td>primary study; Caco-2 permeability relationship to hydrogen-bonding potential and molecular volume</td>
<td>abstract/figure examined</td>
<td>mechanistic/descriptor relationship; most listed exact edits are extrapolations from the applicable H-bond/volume mechanism, not operation-specific matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td><a href="#reference-188">[188]</a></td>
<td>primary MMP physicochemical study; measured logD/solubility effects of N- and O-methylation across alcohol, phenol, amine, sulfonamide, urea and related donor families</td>
<td>abstract/figure examined</td>
<td>physicochemical evidence only; methylation can increase lipophilicity while reducing solubility and does not guarantee Caco-2 improvement; accessible material did not establish A-to-B Papp.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_002</code></td>
<td rowspan="2" valign="top">Reduce exposed hydrogen-bond acceptance</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td><a href="#reference-187">[187]</a></td>
<td>primary study; Caco-2 permeability relationship to hydrogen-bonding potential and molecular volume</td>
<td>abstract/figure examined</td>
<td>mechanistic/descriptor relationship; most listed exact edits are extrapolations from the applicable H-bond/volume mechanism, not operation-specific matched pairs.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_003</code></td>
<td rowspan="1" valign="top">Reduce exposed polar surface with matched bioisosteres</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_004</code></td>
<td rowspan="3" valign="top">Search the polarity-lipophilicity permeability optimum</td>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>CACO2_PERM_005</code></td>
<td rowspan="4" valign="top">Increase neutral fraction by attenuating excessive basic pKa</td>
<td><a href="#reference-192">[192]</a></td>
<td>review/analysis; established amine-basicity tuning by heteroatom, ring-class, and electronic changes</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpts only; supports pKa physicochemistry rather than direct permeability matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>CACO2_PERM_006</code></td>
<td rowspan="4" valign="top">Tune acidic-group ionization without assuming neutralization is beneficial</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td><a href="#reference-194">[194]</a></td>
<td>perspective/review; ionization, acid/base pKa, and charge-state design principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td><a href="#reference-195">[195]</a></td>
<td>primary structure-property study; measured pKa, logD and PAMPA for fluorinated acidic bioisosteres</td>
<td>abstract/figure examined</td>
<td>PAMPA and physicochemical measurements, not Caco-2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_007</code></td>
<td rowspan="2" valign="top">Remove permanent charge or zwitterionic character when pharmacology permits</td>
<td><a href="#reference-194">[194]</a></td>
<td>perspective/review; ionization, acid/base pKa, and charge-state design principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_008</code></td>
<td rowspan="1" valign="top">Reduce desolvation penalty by local polarity shielding</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_009</code></td>
<td rowspan="3" valign="top">Enable intramolecular hydrogen-bond shielding</td>
<td><a href="#reference-196">[196]</a></td>
<td>primary article; small-molecule IMHB design with experimentally increased membrane permeability and NMR support for IMHB</td>
<td>abstract/figure examined</td>
<td>narrow nNOS series; supports IMHB/polarity-shielding mechanism, not universal success or exact Caco-2 A-to-B matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_010</code></td>
<td rowspan="3" valign="top">Promote conformational polarity shielding</td>
<td><a href="#reference-196">[196]</a></td>
<td>primary article; small-molecule IMHB design with experimentally increased membrane permeability and NMR support for IMHB</td>
<td>abstract/figure examined</td>
<td>narrow nNOS series; supports IMHB/polarity-shielding mechanism, not universal success or exact Caco-2 A-to-B matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-197">[197]</a></td>
<td>primary article; permeability, solubility, and conformational analysis showing dynamic structure/intramolecular interactions can dominate permeability</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; much of the study is macrocycle/bRo5, so only transferable conformational/shape principles and linear matched-pair context are used.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_011</code></td>
<td rowspan="1" valign="top">Trim nonessential molecular size</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>CACO2_PERM_012</code></td>
<td rowspan="5" valign="top">Reduce conformational flexibility</td>
<td><a href="#reference-199">[199]</a></td>
<td>primary article; matched-substructure/conformational analysis of passive permeability and Caco-2-related molecular behavior</td>
<td>abstract/figure examined</td>
<td>supports conformational/size/shape families rather than every exact seed edit; stereochemical and saturation effects are especially scaffold-dependent.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-187">[187]</a></td>
<td>primary study; Caco-2 permeability relationship to hydrogen-bonding potential and molecular volume</td>
<td>abstract/figure examined</td>
<td>mechanistic/descriptor relationship; most listed exact edits are extrapolations from the applicable H-bond/volume mechanism, not operation-specific matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td><a href="#reference-49">[49]</a></td>
<td>review; bond-order, cyclization, fusion, and ring-based conformational-restriction principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; general medicinal-chemistry heuristic rather than operation-specific permeability evidence.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_013</code></td>
<td rowspan="3" valign="top">Alter three-dimensional shape to change polar-group exposure</td>
<td><a href="#reference-199">[199]</a></td>
<td>primary article; matched-substructure/conformational analysis of passive permeability and Caco-2-related molecular behavior</td>
<td>abstract/figure examined</td>
<td>supports conformational/size/shape families rather than every exact seed edit; stereochemical and saturation effects are especially scaffold-dependent.</td>
</tr>
<tr>
<td><a href="#reference-197">[197]</a></td>
<td>primary article; permeability, solubility, and conformational analysis showing dynamic structure/intramolecular interactions can dominate permeability</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; much of the study is macrocycle/bRo5, so only transferable conformational/shape principles and linear matched-pair context are used.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_014</code></td>
<td rowspan="1" valign="top">Use stereochemistry to alter polar-group exposure</td>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_015</code></td>
<td rowspan="1" valign="top">Lower desolvation cost by local hydrogen-bond-strength tuning</td>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_016</code></td>
<td rowspan="3" valign="top">Reduce efflux liability by editing a defined polar recognition feature</td>
<td><a href="#reference-200">[200]</a></td>
<td>primary medicinal-chemistry excerpt; ortho-fluorinated analogues showed enhanced Caco-2 permeability with lower efflux</td>
<td>abstract/figure examined</td>
<td>narrow series and transporter-confounded apparent permeability; exact A-to-B parent/child values and full assay conditions were not verified.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td><a href="#reference-201">[201]</a></td>
<td>medicinal-chemistry analysis; hydrogen bonding, P-glycoprotein transport, and permeability</td>
<td>abstract/figure examined</td>
<td>Abstract only; transporter-specific mechanism, not a general passive-permeability rule.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_017</code></td>
<td rowspan="1" valign="top">1,3-disubstituted thiourea R-NH-C(S)-NH-R' -&gt; amide R-C(O)-NH-R'; thiourea-to-amide replacement</td>
<td><a href="#reference-202">[202]</a></td>
<td>review; bounded urea/thiourea bioisosteric replacement families</td>
<td>abstract/figure examined</td>
<td>Abstract only; medicinal-chemistry family support, not permeability-specific matched-pair evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_018</code></td>
<td rowspan="1" valign="top">1,3-disubstituted thiourea R-NH-C(S)-NH-R' -&gt; carbamate R-O-C(O)-NH-R'; thiourea-to-carbamate replacement</td>
<td><a href="#reference-202">[202]</a></td>
<td>review; bounded urea/thiourea bioisosteric replacement families</td>
<td>abstract/figure examined</td>
<td>Abstract only; medicinal-chemistry family support, not permeability-specific matched-pair evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_019</code></td>
<td rowspan="1" valign="top">1,3-disubstituted urea R-NH-C(O)-NH-R' -&gt; amide R-C(O)-NH-R'; urea-to-amide replacement</td>
<td><a href="#reference-202">[202]</a></td>
<td>review; bounded urea/thiourea bioisosteric replacement families</td>
<td>abstract/figure examined</td>
<td>Abstract only; medicinal-chemistry family support, not permeability-specific matched-pair evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_020</code></td>
<td rowspan="1" valign="top">1,3-disubstituted urea R-NH-C(O)-NH-R' -&gt; carbamate R-O-C(O)-NH-R'; urea-to-carbamate replacement</td>
<td><a href="#reference-202">[202]</a></td>
<td>review; bounded urea/thiourea bioisosteric replacement families</td>
<td>abstract/figure examined</td>
<td>Abstract only; medicinal-chemistry family support, not permeability-specific matched-pair evidence.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_021</code></td>
<td rowspan="2" valign="top">acyclic ether C-O-C -&gt; C-CF2-C; ether oxygen-to-difluoromethylene replacement</td>
<td><a href="#reference-203">[203]</a></td>
<td>primary article; matched physicochemical series; central CH2-to-CF2 and related fluorinated-group effects</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; no Caco-2 endpoint; support is bounded to fluorination-driven physicochemical changes and does not establish a monotonic permeability direction.</td>
</tr>
<tr>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_022</code></td>
<td rowspan="1" valign="top">acyclic ether C-O-C -&gt; C-CH2-C; ether oxygen-to-methylene replacement</td>
<td><a href="#reference-33">[33]</a></td>
<td>review; bounded medicinal-chemistry bioisosteres including ether oxygen-to-methylene and guanidine/amidine replacement families</td>
<td>abstract/figure examined</td>
<td>Accessible review excerpts only; family-level heuristic/mechanistic support, not exact Caco-2 evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_023</code></td>
<td rowspan="1" valign="top">acyclic ether C-O-C -&gt; C-S-C; ether oxygen-to-sulfur replacement</td>
<td><a href="#reference-204">[204]</a></td>
<td>medicinal-chemistry analysis; sulfur substitution alters lipophilicity and permeability-relevant behavior</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpt only; family-level support for O-to-S exploration, with oxidation/metabolic liabilities and no exact Caco-2 matched pair used.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_024</code></td>
<td rowspan="1" valign="top">aliphatic alcohol C-OH -&gt; C-F; hydroxyl-to-fluorine replacement</td>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_025</code></td>
<td rowspan="1" valign="top">aliphatic alcohol C-OH -&gt; C-H; hydroxyl deletion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_026</code></td>
<td rowspan="1" valign="top">aliphatic alcohol C-OH -&gt; C-OR (R=C1-C2 alkyl); O-alkyl masking</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_027</code></td>
<td rowspan="1" valign="top">carbon-bound bromide C-Br -&gt; C-Cl at the same site; halogen replacement</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_028</code></td>
<td rowspan="1" valign="top">hydroxyphenyl ring -&gt; 2-aminopyridinyl ring preserving donor exit vector; whole-ring bioisosteric replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_029</code></td>
<td rowspan="1" valign="top">hydroxyphenyl ring -&gt; 2-aminopyrimidinyl ring preserving donor exit vector; whole-ring bioisosteric replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_030</code></td>
<td rowspan="1" valign="top">hydroxyphenyl ring -&gt; pyridyl ring with ring N at the phenolic-polarity vector; whole-ring bioisosteric replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_031</code></td>
<td rowspan="2" valign="top">Replace an N-methyl sulfonamide with methyl sulfone</td>
<td><a href="#reference-187">[187]</a></td>
<td>primary study; Caco-2 permeability relationship to hydrogen-bonding potential and molecular volume</td>
<td>abstract/figure examined</td>
<td>mechanistic/descriptor relationship; most listed exact edits are extrapolations from the applicable H-bond/volume mechanism, not operation-specific matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-33">[33]</a></td>
<td>review; bounded medicinal-chemistry bioisosteres including ether oxygen-to-methylene and guanidine/amidine replacement families</td>
<td>abstract/figure examined</td>
<td>Accessible review excerpts only; family-level heuristic/mechanistic support, not exact Caco-2 evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_032</code></td>
<td rowspan="1" valign="top">nitrile C-CN -&gt; C-Cl at the same substituent site; nitrile-to-chloride replacement</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_033</code></td>
<td rowspan="1" valign="top">nonessential ether-containing spacer -&gt; direct bond between conserved flanks; complete spacer deletion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_034</code></td>
<td rowspan="1" valign="top">phenol Ar-OH -&gt; Ar-F; phenolic hydroxyl-to-fluorine replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_035</code></td>
<td rowspan="1" valign="top">phenol Ar-OH -&gt; Ar-H; phenolic hydroxyl deletion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_036</code></td>
<td rowspan="1" valign="top">phenol Ar-OH -&gt; Ar-OR (R=C1-C2 alkyl); O-alkyl masking</td>
<td><a href="#reference-188">[188]</a></td>
<td>primary MMP physicochemical study; measured logD/solubility effects of N- and O-methylation across alcohol, phenol, amine, sulfonamide, urea and related donor families</td>
<td>abstract/figure examined</td>
<td>physicochemical evidence only; methylation can increase lipophilicity while reducing solubility and does not guarantee Caco-2 improvement; accessible material did not establish A-to-B Papp.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_037</code></td>
<td rowspan="1" valign="top">phenol Ar-OH -&gt; aryl-CF2H at the phenolic substituent position; phenol-to-difluoromethyl bioisosteric replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_038</code></td>
<td rowspan="1" valign="top">primary amine C-NH2 -&gt; C-H; primary-amine deletion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_039</code></td>
<td rowspan="1" valign="top">primary amine C-NH2 -&gt; C-OH; amine-to-alcohol replacement</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_040</code></td>
<td rowspan="2" valign="top">secondary amide C(O)NH -&gt; tertiary N-alkyl amide C(O)N(R); N-alkylation</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_041</code></td>
<td rowspan="1" valign="top">secondary amide linkage -&gt; 1,2,4-oxadiazole ring preserving two terminal attachments; amide bioisosteric replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_042</code></td>
<td rowspan="1" valign="top">secondary amide R-C(O)-NH-R' -&gt; alpha-trifluoromethylamine R-CH(CF3)-NH-R'; amide bioisosteric replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_043</code></td>
<td rowspan="1" valign="top">secondary amide R-C(O)-NH-R' -&gt; carbamate R-O-C(O)-NH-R'; amide-to-carbamate replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_044</code></td>
<td rowspan="1" valign="top">secondary amide R-C(O)-NH-R' -&gt; ester R-C(O)-O-R'; amide-to-ester replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_045</code></td>
<td rowspan="1" valign="top">Contract a secondary amide to a nitrile when the distal amide substituent is dispensable</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_046</code></td>
<td rowspan="2" valign="top">secondary sulfonamide SO2NH -&gt; N-alkyl sulfonamide SO2N(R); N-alkylation</td>
<td><a href="#reference-188">[188]</a></td>
<td>primary MMP physicochemical study; measured logD/solubility effects of N- and O-methylation across alcohol, phenol, amine, sulfonamide, urea and related donor families</td>
<td>abstract/figure examined</td>
<td>physicochemical evidence only; methylation can increase lipophilicity while reducing solubility and does not guarantee Caco-2 improvement; accessible material did not establish A-to-B Papp.</td>
</tr>
<tr>
<td><a href="#reference-205">[205]</a></td>
<td>primary medicinal-chemistry article excerpt; methyl-sulfonamide analogue series with Caco-2 permeability and solubility improvement</td>
<td>abstract/figure examined</td>
<td>narrow chemical series; permeability and solubility changed together, so an intrinsic passive-permeability mechanism cannot be isolated.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_047</code></td>
<td rowspan="2" valign="top">Replace a sulfonamide with 1,2,4-oxadiazole</td>
<td><a href="#reference-187">[187]</a></td>
<td>primary study; Caco-2 permeability relationship to hydrogen-bonding potential and molecular volume</td>
<td>abstract/figure examined</td>
<td>mechanistic/descriptor relationship; most listed exact edits are extrapolations from the applicable H-bond/volume mechanism, not operation-specific matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_048</code></td>
<td rowspan="1" valign="top">sulfonamide R-SO2-NH-R' -&gt; amide R-C(O)-NH-R'; sulfonamide-to-amide replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_049</code></td>
<td rowspan="3" valign="top">sulfonamide R-SO2-NH-R' -&gt; sulfone R-SO2-R'; sulfonamide-to-sulfone replacement</td>
<td><a href="#reference-187">[187]</a></td>
<td>primary study; Caco-2 permeability relationship to hydrogen-bonding potential and molecular volume</td>
<td>abstract/figure examined</td>
<td>mechanistic/descriptor relationship; most listed exact edits are extrapolations from the applicable H-bond/volume mechanism, not operation-specific matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td><a href="#reference-33">[33]</a></td>
<td>review; bounded medicinal-chemistry bioisosteres including ether oxygen-to-methylene and guanidine/amidine replacement families</td>
<td>abstract/figure examined</td>
<td>Accessible review excerpts only; family-level heuristic/mechanistic support, not exact Caco-2 evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_050</code></td>
<td rowspan="1" valign="top">Replace a primary sulfonamide with methyl sulfone</td>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_051</code></td>
<td rowspan="1" valign="top">thiourea NH site -&gt; N-C1-C2 alkyl thiourea; N-alkylation</td>
<td><a href="#reference-188">[188]</a></td>
<td>primary MMP physicochemical study; measured logD/solubility effects of N- and O-methylation across alcohol, phenol, amine, sulfonamide, urea and related donor families</td>
<td>abstract/figure examined</td>
<td>physicochemical evidence only; methylation can increase lipophilicity while reducing solubility and does not guarantee Caco-2 improvement; accessible material did not establish A-to-B Papp.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_052</code></td>
<td rowspan="3" valign="top">two-carbon ether linker C-O-C -&gt; direct C-C bond; ether-oxygen deletion with flank reconnection</td>
<td><a href="#reference-187">[187]</a></td>
<td>primary study; Caco-2 permeability relationship to hydrogen-bonding potential and molecular volume</td>
<td>abstract/figure examined</td>
<td>mechanistic/descriptor relationship; most listed exact edits are extrapolations from the applicable H-bond/volume mechanism, not operation-specific matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_053</code></td>
<td rowspan="2" valign="top">Replace a urea with 2-aminopyrimidin-4-one</td>
<td><a href="#reference-187">[187]</a></td>
<td>primary study; Caco-2 permeability relationship to hydrogen-bonding potential and molecular volume</td>
<td>abstract/figure examined</td>
<td>mechanistic/descriptor relationship; most listed exact edits are extrapolations from the applicable H-bond/volume mechanism, not operation-specific matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_054</code></td>
<td rowspan="1" valign="top">Replace urea with thiourea</td>
<td><a href="#reference-187">[187]</a></td>
<td>primary study; Caco-2 permeability relationship to hydrogen-bonding potential and molecular volume</td>
<td>abstract/figure examined</td>
<td>mechanistic/descriptor relationship; most listed exact edits are extrapolations from the applicable H-bond/volume mechanism, not operation-specific matched pairs.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_055</code></td>
<td rowspan="1" valign="top">urea NH site -&gt; N-C1-C2 alkyl urea; N-alkylation</td>
<td><a href="#reference-188">[188]</a></td>
<td>primary MMP physicochemical study; measured logD/solubility effects of N- and O-methylation across alcohol, phenol, amine, sulfonamide, urea and related donor families</td>
<td>abstract/figure examined</td>
<td>physicochemical evidence only; methylation can increase lipophilicity while reducing solubility and does not guarantee Caco-2 improvement; accessible material did not establish A-to-B Papp.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_056</code></td>
<td rowspan="1" valign="top">urea R-NH-C(O)-NH-R' -&gt; N-cyanoguanidine R-NH-C(=N-CN)-NH-R' with both terminal attachments preserved; noncyclic isosteric replacement</td>
<td><a href="#reference-206">[206]</a></td>
<td>primary medicinal-chemistry series; urea replacement identified N-cyanoguanidine as a defined alternative</td>
<td>abstract/figure examined</td>
<td>accessible evidence supports the structural replacement as medicinal-chemistry precedent, not a permeability improvement; permeability rationale is therefore supplied independently by ionization/H-bond sources. Accessible result excerpt only; supports the exact replacement as medicinal-chemistry precedent, not a permeability endpoint.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_057</code></td>
<td rowspan="1" valign="top">Install alpha-CF3 beside a carboxylic acid</td>
<td><a href="#reference-207">[207]</a></td>
<td>primary article; pH-dependent Caco-2 plus PAMPA; neutral/ionized permeability mechanism for weak bases</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the ionization/charge mechanism, not exact medicinal-chemistry edits or direct matched-pair Caco-2 transformations. It also shows why neutral-fraction heuristics cannot be treated as a pure passive-diffusion rule in Caco-2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_058</code></td>
<td rowspan="1" valign="top">Gem-difluorinate the alpha carbon of a carboxylic acid</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_059</code></td>
<td rowspan="1" valign="top">alpha-methylene carboxylic acid R-CH2-CO2H -&gt; alpha,alpha-dimethyl acid R-C(Me)2-CO2H; alpha substitution</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_060</code></td>
<td rowspan="1" valign="top">Replace amidine with 1,2,4-oxadiazole</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_061</code></td>
<td rowspan="1" valign="top">Replace amidine with 2-aminopyridine</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_062</code></td>
<td rowspan="1" valign="top">Replace amidine with secondary amine</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_063</code></td>
<td rowspan="1" valign="top">amidine R-C(=NH)NH2 -&gt; amide R-CONH2; neutral bioisosteric replacement</td>
<td><a href="#reference-33">[33]</a></td>
<td>review; bounded medicinal-chemistry bioisosteres including ether oxygen-to-methylene and guanidine/amidine replacement families</td>
<td>abstract/figure examined</td>
<td>Accessible review excerpts only; family-level heuristic/mechanistic support, not exact Caco-2 evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_064</code></td>
<td rowspan="1" valign="top">amidine R-C(=NH)NH2 -&gt; primary amine R-CH2-NH2; basicity-lowering functional-group replacement</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_065</code></td>
<td rowspan="1" valign="top">amine-adjacent carbon-bound H -&gt; F; proximal electron-withdrawing fluorination</td>
<td><a href="#reference-208">[208]</a></td>
<td>review; fluorine-induced basicity attenuation and membrane-permeation rationale</td>
<td>abstract/figure examined</td>
<td>Abstract only; local pKa mechanism is supported, but exact site-specific Caco-2 effects are context dependent.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_066</code></td>
<td rowspan="2" valign="top">amine-adjacent methylene C-CH2-N -&gt; C-CF2-N; local difluoromethylene replacement</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-208">[208]</a></td>
<td>review; fluorine-induced basicity attenuation and membrane-permeation rationale</td>
<td>abstract/figure examined</td>
<td>Abstract only; local pKa mechanism is supported, but exact site-specific Caco-2 effects are context dependent.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_067</code></td>
<td rowspan="1" valign="top">Convert a basic cyclic amine to a lactam</td>
<td><a href="#reference-207">[207]</a></td>
<td>primary article; pH-dependent Caco-2 plus PAMPA; neutral/ionized permeability mechanism for weak bases</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the ionization/charge mechanism, not exact medicinal-chemistry edits or direct matched-pair Caco-2 transformations. It also shows why neutral-fraction heuristics cannot be treated as a pure passive-diffusion rule in Caco-2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_068</code></td>
<td rowspan="1" valign="top">beta-methylene next to a basic amine -&gt; ether oxygen; carbon-to-heteroatom basicity attenuation</td>
<td><a href="#reference-192">[192]</a></td>
<td>review/analysis; established amine-basicity tuning by heteroatom, ring-class, and electronic changes</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpts only; supports pKa physicochemistry rather than direct permeability matched pairs.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_069</code></td>
<td rowspan="2" valign="top">carboxylic acid -&gt; 2,4-oxazolidinedione attached through C5; acidic bioisosteric replacement</td>
<td><a href="#reference-35">[35]</a></td>
<td>primary structure-property study; experimental PAMPA and physicochemical behavior of acidic isosteres</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpt only; PAMPA is a passive-permeability proxy and does not capture Caco-2 transporters.</td>
</tr>
<tr>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_070</code></td>
<td rowspan="1" valign="top">Replace carboxylic acid with nitro</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_071</code></td>
<td rowspan="1" valign="top">Replace carboxylic acid with an ortho-CF3 phenol</td>
<td><a href="#reference-195">[195]</a></td>
<td>primary structure-property study; measured pKa, logD and PAMPA for fluorinated acidic bioisosteres</td>
<td>abstract/figure examined</td>
<td>PAMPA and physicochemical measurements, not Caco-2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_072</code></td>
<td rowspan="1" valign="top">carboxylic acid R-CO2H -&gt; 1H-tetrazol-5-yl; acidic bioisosteric replacement</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_073</code></td>
<td rowspan="2" valign="top">carboxylic acid R-CO2H -&gt; 5-R-1,3,4-oxadiazol-2(3H)-one; acidic bioisosteric replacement</td>
<td><a href="#reference-35">[35]</a></td>
<td>primary structure-property study; experimental PAMPA and physicochemical behavior of acidic isosteres</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpt only; PAMPA is a passive-permeability proxy and does not capture Caco-2 transporters.</td>
</tr>
<tr>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_074</code></td>
<td rowspan="1" valign="top">carboxylic acid R-CO2H -&gt; primary amide R-CONH2; neutral bioisosteric replacement</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_075</code></td>
<td rowspan="1" valign="top">Replace guanidine with 1,2,4-oxadiazole</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_076</code></td>
<td rowspan="1" valign="top">Replace guanidine with 2-aminopyrimidine</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_077</code></td>
<td rowspan="1" valign="top">Replace guanidine with 2-aminopyridine</td>
<td><a href="#reference-207">[207]</a></td>
<td>primary article; pH-dependent Caco-2 plus PAMPA; neutral/ionized permeability mechanism for weak bases</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the ionization/charge mechanism, not exact medicinal-chemistry edits or direct matched-pair Caco-2 transformations. It also shows why neutral-fraction heuristics cannot be treated as a pure passive-diffusion rule in Caco-2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_078</code></td>
<td rowspan="2" valign="top">Replace guanidine with cyanoguanidine</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td><a href="#reference-206">[206]</a></td>
<td>primary medicinal-chemistry series; urea replacement identified N-cyanoguanidine as a defined alternative</td>
<td>abstract/figure examined</td>
<td>accessible evidence supports the structural replacement as medicinal-chemistry precedent, not a permeability improvement; permeability rationale is therefore supplied independently by ionization/H-bond sources. Accessible result excerpt only; supports the exact replacement as medicinal-chemistry precedent, not a permeability endpoint.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_079</code></td>
<td rowspan="1" valign="top">Replace guanidine with secondary amine</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_080</code></td>
<td rowspan="1" valign="top">guanidine R-NH-C(=NH)NH2 -&gt; amine R-NH2; basicity-and-polarity-lowering replacement</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_081</code></td>
<td rowspan="1" valign="top">guanidine R-NH-C(=NH)NH2 -&gt; urea R-NH-C(O)NH2; neutralization-oriented bioisosteric replacement</td>
<td><a href="#reference-33">[33]</a></td>
<td>review; bounded medicinal-chemistry bioisosteres including ether oxygen-to-methylene and guanidine/amidine replacement families</td>
<td>abstract/figure examined</td>
<td>Accessible review excerpts only; family-level heuristic/mechanistic support, not exact Caco-2 evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_082</code></td>
<td rowspan="1" valign="top">Delete morpholine ring oxygen</td>
<td><a href="#reference-187">[187]</a></td>
<td>primary study; Caco-2 permeability relationship to hydrogen-bonding potential and molecular volume</td>
<td>abstract/figure examined</td>
<td>mechanistic/descriptor relationship; most listed exact edits are extrapolations from the applicable H-bond/volume mechanism, not operation-specific matched pairs.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_083</code></td>
<td rowspan="3" valign="top">morpholine ring O -&gt; CH2; morpholine-to-piperidine ring atom replacement</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-192">[192]</a></td>
<td>review/analysis; established amine-basicity tuning by heteroatom, ring-class, and electronic changes</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpts only; supports pKa physicochemistry rather than direct permeability matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_084</code></td>
<td rowspan="2" valign="top">morpholine ring oxygen opposite N -&gt; 4,4-difluoropiperidine ring with the same N and external attachments; ring-oxygen-to-difluoromethylene replacement</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_085</code></td>
<td rowspan="1" valign="top">N,N-diethylamino substituent at a fixed pharmacophore attachment -&gt; morpholin-4-yl substituent at the same pharmacophore attachment; amine-class replacement</td>
<td><a href="#reference-192">[192]</a></td>
<td>review/analysis; established amine-basicity tuning by heteroatom, ring-class, and electronic changes</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpts only; supports pKa physicochemistry rather than direct permeability matched pairs.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_086</code></td>
<td rowspan="1" valign="top">Dealkylate N-alkylpyridinium to pyridine</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_087</code></td>
<td rowspan="2" valign="top">one carboxylic acid in a polycarboxylic scaffold -&gt; H at that substituent site; redundant acid deletion</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_088</code></td>
<td rowspan="2" valign="top">permanent sulfonate R-SO3- -&gt; sulfonamide R-SO2NH2; permanent-anion neutralization</td>
<td><a href="#reference-207">[207]</a></td>
<td>primary article; pH-dependent Caco-2 plus PAMPA; neutral/ionized permeability mechanism for weak bases</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the ionization/charge mechanism, not exact medicinal-chemistry edits or direct matched-pair Caco-2 transformations. It also shows why neutral-fraction heuristics cannot be treated as a pure passive-diffusion rule in Caco-2.</td>
</tr>
<tr>
<td><a href="#reference-194">[194]</a></td>
<td>perspective/review; ionization, acid/base pKa, and charge-state design principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_089</code></td>
<td rowspan="1" valign="top">Insert ring nitrogen meta to an aryl carboxylic acid</td>
<td><a href="#reference-194">[194]</a></td>
<td>perspective/review; ionization, acid/base pKa, and charge-state design principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_090</code></td>
<td rowspan="1" valign="top">Insert ring nitrogen ortho to an aryl carboxylic acid</td>
<td><a href="#reference-194">[194]</a></td>
<td>perspective/review; ionization, acid/base pKa, and charge-state design principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_091</code></td>
<td rowspan="1" valign="top">Insert ring nitrogen para to an aryl carboxylic acid</td>
<td><a href="#reference-194">[194]</a></td>
<td>perspective/review; ionization, acid/base pKa, and charge-state design principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_092</code></td>
<td rowspan="3" valign="top">piperazine ring N opposite retained N -&gt; CH2; piperazine-to-piperidine ring atom replacement</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-192">[192]</a></td>
<td>review/analysis; established amine-basicity tuning by heteroatom, ring-class, and electronic changes</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpts only; supports pKa physicochemistry rather than direct permeability matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_093</code></td>
<td rowspan="3" valign="top">piperazine ring N opposite retained N -&gt; O; piperazine-to-morpholine ring atom replacement</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-192">[192]</a></td>
<td>review/analysis; established amine-basicity tuning by heteroatom, ring-class, and electronic changes</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpts only; supports pKa physicochemistry rather than direct permeability matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_094</code></td>
<td rowspan="2" valign="top">Replace piperidine with piperazine to attenuate the retained nitrogen basicity</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-192">[192]</a></td>
<td>review/analysis; established amine-basicity tuning by heteroatom, ring-class, and electronic changes</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpts only; supports pKa physicochemistry rather than direct permeability matched pairs.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_095</code></td>
<td rowspan="1" valign="top">piperidine ring -&gt; pyridine ring preserving the N attachment position and external vectors; saturated-to-aromatic N-heterocycle replacement</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_096</code></td>
<td rowspan="3" valign="top">piperidine ring CH2 opposite N -&gt; O; piperidine-to-morpholine ring atom replacement</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-192">[192]</a></td>
<td>review/analysis; established amine-basicity tuning by heteroatom, ring-class, and electronic changes</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpts only; supports pKa physicochemistry rather than direct permeability matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_097</code></td>
<td rowspan="2" valign="top">quaternary ammonium N(R)4+ -&gt; tertiary amine N(R)3; N-dealkylative permanent-cation removal</td>
<td><a href="#reference-194">[194]</a></td>
<td>perspective/review; ionization, acid/base pKa, and charge-state design principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_098</code></td>
<td rowspan="1" valign="top">secondary acyclic amine N-H -&gt; N-C1-C2 alkyl amine; N-alkylation</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_099</code></td>
<td rowspan="1" valign="top">Convert a secondary alkyl amine to an amide</td>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_100</code></td>
<td rowspan="1" valign="top">secondary cyclic amine N-H -&gt; N-C1-C2 alkyl cyclic amine; N-alkylation</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_101</code></td>
<td rowspan="2" valign="top">zwitterionic carboxylic acid center R-CO2H -&gt; amide R-CONH2; anionic-center neutralization</td>
<td><a href="#reference-194">[194]</a></td>
<td>perspective/review; ionization, acid/base pKa, and charge-state design principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_102</code></td>
<td rowspan="2" valign="top">Neutralize a zwitterionic primary amine as a primary amide</td>
<td><a href="#reference-194">[194]</a></td>
<td>perspective/review; ionization, acid/base pKa, and charge-state design principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_103</code></td>
<td rowspan="1" valign="top">Attenuate the cationic center of a piperidinium zwitterion</td>
<td><a href="#reference-207">[207]</a></td>
<td>primary article; pH-dependent Caco-2 plus PAMPA; neutral/ionized permeability mechanism for weak bases</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports the ionization/charge mechanism, not exact medicinal-chemistry edits or direct matched-pair Caco-2 transformations. It also shows why neutral-fraction heuristics cannot be treated as a pure passive-diffusion rule in Caco-2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_104</code></td>
<td rowspan="2" valign="top">Neutralize a zwitterionic secondary amine as a tertiary amide</td>
<td><a href="#reference-194">[194]</a></td>
<td>perspective/review; ionization, acid/base pKa, and charge-state design principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; charge/pKa mechanisms support bounded edits, not exact permeability outcomes.</td>
</tr>
<tr>
<td><a href="#reference-193">[193]</a></td>
<td>ADMET property analysis; ionization, charge-state and zwitterion relationships to permeability</td>
<td>abstract/figure examined</td>
<td>descriptor/ionization-level evidence rather than exact transformation evidence; charge attenuation can sacrifice aqueous solubility and essential ionic binding.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_105</code></td>
<td rowspan="3" valign="top">aminophenol ring -&gt; aminopyridyl ring with phenolic OH deleted and ring N installed while preserving the NH donor and external attachments; whole-ring replacement</td>
<td><a href="#reference-196">[196]</a></td>
<td>primary article; small-molecule IMHB design with experimentally increased membrane permeability and NMR support for IMHB</td>
<td>abstract/figure examined</td>
<td>narrow nNOS series; supports IMHB/polarity-shielding mechanism, not universal success or exact Caco-2 A-to-B matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_106</code></td>
<td rowspan="1" valign="top">Install an acetyl acceptor beside an existing intramolecular donor</td>
<td><a href="#reference-210">[210]</a></td>
<td>matched-pair/structural analysis; defined donor/acceptor edits that create or remove IMHB opportunity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports IMHB-capable transformation families and geometry, not guaranteed permeability gain.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_107</code></td>
<td rowspan="2" valign="top">Install an amino donor beside an existing intramolecular acceptor</td>
<td><a href="#reference-210">[210]</a></td>
<td>matched-pair/structural analysis; defined donor/acceptor edits that create or remove IMHB opportunity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports IMHB-capable transformation families and geometry, not guaranteed permeability gain.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_108</code></td>
<td rowspan="1" valign="top">Install a hydroxy donor beside an existing intramolecular acceptor</td>
<td><a href="#reference-210">[210]</a></td>
<td>matched-pair/structural analysis; defined donor/acceptor edits that create or remove IMHB opportunity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports IMHB-capable transformation families and geometry, not guaranteed permeability gain.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_109</code></td>
<td rowspan="1" valign="top">Relocate an aryl carbonyl acceptor to an adjacent intramolecular-H-bond position</td>
<td><a href="#reference-210">[210]</a></td>
<td>matched-pair/structural analysis; defined donor/acceptor edits that create or remove IMHB opportunity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports IMHB-capable transformation families and geometry, not guaranteed permeability gain.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_110</code></td>
<td rowspan="2" valign="top">aryl CH geometrically proximal to an existing aryl NH donor -&gt; ring N; proximal azaaryl acceptor installation</td>
<td><a href="#reference-196">[196]</a></td>
<td>primary article; small-molecule IMHB design with experimentally increased membrane permeability and NMR support for IMHB</td>
<td>abstract/figure examined</td>
<td>narrow nNOS series; supports IMHB/polarity-shielding mechanism, not universal success or exact Caco-2 A-to-B matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_111</code></td>
<td rowspan="2" valign="top">Fluorinate an aryl site adjacent to a basic nitrogen</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-208">[208]</a></td>
<td>review; fluorine-induced basicity attenuation and membrane-permeation rationale</td>
<td>abstract/figure examined</td>
<td>Abstract only; local pKa mechanism is supported, but exact site-specific Caco-2 effects are context dependent.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_112</code></td>
<td rowspan="1" valign="top">Fluorinate an aryl site adjacent to a carboxylic acid</td>
<td><a href="#reference-208">[208]</a></td>
<td>review; fluorine-induced basicity attenuation and membrane-permeation rationale</td>
<td>abstract/figure examined</td>
<td>Abstract only; local pKa mechanism is supported, but exact site-specific Caco-2 effects are context dependent.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_113</code></td>
<td rowspan="2" valign="top">Fluorinate an aryl site adjacent to a noncarboxyl acidic motif</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-208">[208]</a></td>
<td>review; fluorine-induced basicity attenuation and membrane-permeation rationale</td>
<td>abstract/figure examined</td>
<td>Abstract only; local pKa mechanism is supported, but exact site-specific Caco-2 effects are context dependent.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_114</code></td>
<td rowspan="1" valign="top">Fluorinate an aryl site adjacent to a strongly polar neutral motif</td>
<td><a href="#reference-211">[211]</a></td>
<td>primary physicochemical study; α-fluorination changes hydrogen-bond basicity of bounded functional-group families</td>
<td>abstract/figure examined</td>
<td>Abstract/result excerpt only; physicochemical support, not cellular-permeability measurement.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_115</code></td>
<td rowspan="1" valign="top">Relocate an aryl amino donor to an adjacent intramolecular-H-bond position</td>
<td><a href="#reference-210">[210]</a></td>
<td>matched-pair/structural analysis; defined donor/acceptor edits that create or remove IMHB opportunity</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; supports IMHB-capable transformation families and geometry, not guaranteed permeability gain.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_116</code></td>
<td rowspan="1" valign="top">Install ortho fluorine beside an existing aryl NH donor</td>
<td><a href="#reference-200">[200]</a></td>
<td>primary medicinal-chemistry excerpt; ortho-fluorinated analogues showed enhanced Caco-2 permeability with lower efflux</td>
<td>abstract/figure examined</td>
<td>narrow series and transporter-confounded apparent permeability; exact A-to-B parent/child values and full assay conditions were not verified.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_117</code></td>
<td rowspan="2" valign="top">Constrain a donor-acceptor pair into IMHB geometry</td>
<td><a href="#reference-196">[196]</a></td>
<td>primary article; small-molecule IMHB design with experimentally increased membrane permeability and NMR support for IMHB</td>
<td>abstract/figure examined</td>
<td>narrow nNOS series; supports IMHB/polarity-shielding mechanism, not universal success or exact Caco-2 A-to-B matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_118</code></td>
<td rowspan="1" valign="top">Extend a donor-acceptor linker by one atom to favor intramolecular hydrogen bonding</td>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_119</code></td>
<td rowspan="2" valign="top">IMHB-capable donor-acceptor pair separated by a flexible linker -&gt; one-atom-shorter linker favoring a closed geometry; linker editing</td>
<td><a href="#reference-196">[196]</a></td>
<td>primary article; small-molecule IMHB design with experimentally increased membrane permeability and NMR support for IMHB</td>
<td>abstract/figure examined</td>
<td>narrow nNOS series; supports IMHB/polarity-shielding mechanism, not universal success or exact Caco-2 A-to-B matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_120</code></td>
<td rowspan="1" valign="top">Install a methylene bridge that favors a folded intramolecular-H-bond geometry</td>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_121</code></td>
<td rowspan="3" valign="top">azaaryl ring N at one nonequivalent position -&gt; same ring N at another nonequivalent position; acceptor relocation for IMHB</td>
<td><a href="#reference-196">[196]</a></td>
<td>primary article; small-molecule IMHB design with experimentally increased membrane permeability and NMR support for IMHB</td>
<td>abstract/figure examined</td>
<td>narrow nNOS series; supports IMHB/polarity-shielding mechanism, not universal success or exact Caco-2 A-to-B matched pairs.</td>
</tr>
<tr>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td><a href="#reference-40">[40]</a></td>
<td>primary article; MDR1-MDCK A-to-B/B-to-A permeability; HBD masking, N-methylation, and intramolecular-H-bond-enabling edits</td>
<td>full-text examined</td>
<td>peptidic-small-molecule context and abstract-level review; transferable IMHB mechanism is retained, but exact seed operations and Caco-2 A-to-B values are not established.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_122</code></td>
<td rowspan="2" valign="top">Contract a 5-membered saturated ring to a 4-membered ring</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="5" valign="top"><code>CACO2_PERM_123</code></td>
<td rowspan="5" valign="top">Cyclize a flexible linker into a 3-membered carbocycle</td>
<td><a href="#reference-199">[199]</a></td>
<td>primary article; matched-substructure/conformational analysis of passive permeability and Caco-2-related molecular behavior</td>
<td>abstract/figure examined</td>
<td>supports conformational/size/shape families rather than every exact seed edit; stereochemical and saturation effects are especially scaffold-dependent.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td><a href="#reference-49">[49]</a></td>
<td>review; bond-order, cyclization, fusion, and ring-based conformational-restriction principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; general medicinal-chemistry heuristic rather than operation-specific permeability evidence.</td>
</tr>
<tr>
<td><a href="#reference-9">[9]</a></td>
<td>review; small-molecule cyclization as a defined conformational-restriction operation</td>
<td>abstract/figure examined</td>
<td>Abstract only; supports cyclization as medicinal-chemistry practice, not a universal permeability increase.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_124</code></td>
<td rowspan="3" valign="top">Cyclize a flexible linker into a 4-membered carbocycle</td>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td><a href="#reference-49">[49]</a></td>
<td>review; bond-order, cyclization, fusion, and ring-based conformational-restriction principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; general medicinal-chemistry heuristic rather than operation-specific permeability evidence.</td>
</tr>
<tr>
<td><a href="#reference-9">[9]</a></td>
<td>review; small-molecule cyclization as a defined conformational-restriction operation</td>
<td>abstract/figure examined</td>
<td>Abstract only; supports cyclization as medicinal-chemistry practice, not a universal permeability increase.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_125</code></td>
<td rowspan="3" valign="top">Cyclize a flexible linker into a 5-membered carbocycle</td>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td><a href="#reference-49">[49]</a></td>
<td>review; bond-order, cyclization, fusion, and ring-based conformational-restriction principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; general medicinal-chemistry heuristic rather than operation-specific permeability evidence.</td>
</tr>
<tr>
<td><a href="#reference-9">[9]</a></td>
<td>review; small-molecule cyclization as a defined conformational-restriction operation</td>
<td>abstract/figure examined</td>
<td>Abstract only; supports cyclization as medicinal-chemistry practice, not a universal permeability increase.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_126</code></td>
<td rowspan="3" valign="top">Cyclize a flexible linker into a 6-membered carbocycle</td>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td><a href="#reference-49">[49]</a></td>
<td>review; bond-order, cyclization, fusion, and ring-based conformational-restriction principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; general medicinal-chemistry heuristic rather than operation-specific permeability evidence.</td>
</tr>
<tr>
<td><a href="#reference-9">[9]</a></td>
<td>review; small-molecule cyclization as a defined conformational-restriction operation</td>
<td>abstract/figure examined</td>
<td>Abstract only; supports cyclization as medicinal-chemistry practice, not a universal permeability increase.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>CACO2_PERM_127</code></td>
<td rowspan="4" valign="top">flexible alkyl linker -(CH2)n- -&gt; -(CH2)n-1- with fixed terminal attachments; one-carbon linker shortening</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td><a href="#reference-199">[199]</a></td>
<td>primary article; matched-substructure/conformational analysis of passive permeability and Caco-2-related molecular behavior</td>
<td>abstract/figure examined</td>
<td>supports conformational/size/shape families rather than every exact seed edit; stereochemical and saturation effects are especially scaffold-dependent.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_128</code></td>
<td rowspan="1" valign="top">flexible saturated ring with two fixed external attachments -&gt; methylene-bridged bicyclic ring retaining the same attachment atoms; bridge installation for conformational restriction</td>
<td><a href="#reference-49">[49]</a></td>
<td>review; bond-order, cyclization, fusion, and ring-based conformational-restriction principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; general medicinal-chemistry heuristic rather than operation-specific permeability evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_129</code></td>
<td rowspan="1" valign="top">Rigidify a flexible side chain with cyclopropane</td>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_130</code></td>
<td rowspan="2" valign="top">Contract a 4-membered saturated ring to a 3-membered ring</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_131</code></td>
<td rowspan="1" valign="top">Bridge morpholine with one carbon</td>
<td><a href="#reference-212">[212]</a></td>
<td>primary article; measured logD7.4; one-carbon bridging of morpholine, piperazine, and related saturated amines</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical precedent, not a direct permeability study; bridge geometry can also alter basicity, potency, and conformational preferences.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>CACO2_PERM_132</code></td>
<td rowspan="4" valign="top">Delete one nonbinding carbon linker atom</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td><a href="#reference-199">[199]</a></td>
<td>primary article; matched-substructure/conformational analysis of passive permeability and Caco-2-related molecular behavior</td>
<td>abstract/figure examined</td>
<td>supports conformational/size/shape families rather than every exact seed edit; stereochemical and saturation effects are especially scaffold-dependent.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>CACO2_PERM_133</code></td>
<td rowspan="4" valign="top">nonessential multiatom spacer between two pharmacophore elements -&gt; direct bond; spacer deletion</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td><a href="#reference-199">[199]</a></td>
<td>primary article; matched-substructure/conformational analysis of passive permeability and Caco-2-related molecular behavior</td>
<td>abstract/figure examined</td>
<td>supports conformational/size/shape families rather than every exact seed edit; stereochemical and saturation effects are especially scaffold-dependent.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_134</code></td>
<td rowspan="1" valign="top">one defined stereocenter configuration -&gt; opposite configuration with unchanged connectivity; stereochemical inversion</td>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>CACO2_PERM_135</code></td>
<td rowspan="4" valign="top">phenyl ring with mapped external attachment positions -&gt; cyclohex-1-enyl ring preserving the mapped attachment positions; partial saturation</td>
<td><a href="#reference-199">[199]</a></td>
<td>primary article; matched-substructure/conformational analysis of passive permeability and Caco-2-related molecular behavior</td>
<td>abstract/figure examined</td>
<td>supports conformational/size/shape families rather than every exact seed edit; stereochemical and saturation effects are especially scaffold-dependent.</td>
</tr>
<tr>
<td><a href="#reference-197">[197]</a></td>
<td>primary article; permeability, solubility, and conformational analysis showing dynamic structure/intramolecular interactions can dominate permeability</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; much of the study is macrocycle/bRo5, so only transferable conformational/shape principles and linear matched-pair context are used.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_136</code></td>
<td rowspan="1" valign="top">Bridge piperazine with one carbon</td>
<td><a href="#reference-212">[212]</a></td>
<td>primary article; measured logD7.4; one-carbon bridging of morpholine, piperazine, and related saturated amines</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical precedent, not a direct permeability study; bridge geometry can also alter basicity, potency, and conformational preferences.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_137</code></td>
<td rowspan="1" valign="top">Bridge piperidine with one carbon</td>
<td><a href="#reference-212">[212]</a></td>
<td>primary article; measured logD7.4; one-carbon bridging of morpholine, piperazine, and related saturated amines</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical precedent, not a direct permeability study; bridge geometry can also alter basicity, potency, and conformational preferences.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>CACO2_PERM_138</code></td>
<td rowspan="4" valign="top">rotatable linker C-C single bond -&gt; C=C double bond with fixed terminal attachments; bond-order rigidification</td>
<td><a href="#reference-199">[199]</a></td>
<td>primary article; matched-substructure/conformational analysis of passive permeability and Caco-2-related molecular behavior</td>
<td>abstract/figure examined</td>
<td>supports conformational/size/shape families rather than every exact seed edit; stereochemical and saturation effects are especially scaffold-dependent.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td><a href="#reference-49">[49]</a></td>
<td>review; bond-order, cyclization, fusion, and ring-based conformational-restriction principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; general medicinal-chemistry heuristic rather than operation-specific permeability evidence.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_139</code></td>
<td rowspan="1" valign="top">single nonpharmacophoric scaffold methylene between two conserved scaffold atoms -&gt; direct bond between those two conserved scaffold atoms; scaffold-atom deletion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>CACO2_PERM_140</code></td>
<td rowspan="4" valign="top">Contract a 6-membered saturated ring to a 5-membered ring</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td><a href="#reference-199">[199]</a></td>
<td>primary article; matched-substructure/conformational analysis of passive permeability and Caco-2-related molecular behavior</td>
<td>abstract/figure examined</td>
<td>supports conformational/size/shape families rather than every exact seed edit; stereochemical and saturation effects are especially scaffold-dependent.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="4" valign="top"><code>CACO2_PERM_141</code></td>
<td rowspan="4" valign="top">two adjacent nonfused rings -&gt; fused bicyclic ring system retaining external attachment identities; ring fusion</td>
<td><a href="#reference-199">[199]</a></td>
<td>primary article; matched-substructure/conformational analysis of passive permeability and Caco-2-related molecular behavior</td>
<td>abstract/figure examined</td>
<td>supports conformational/size/shape families rather than every exact seed edit; stereochemical and saturation effects are especially scaffold-dependent.</td>
</tr>
<tr>
<td><a href="#reference-191">[191]</a></td>
<td>primary property study; passive permeability versus hydrogen bonding, size, lipophilicity and related molecular descriptors with Caco-2 context</td>
<td>abstract/figure examined</td>
<td>mechanistic/property support rather than exact edits; passive permeability is not identical to apparent Caco-2 A-to-B permeability.</td>
</tr>
<tr>
<td><a href="#reference-41">[41]</a></td>
<td>primary article; experimental cell-permeability proxy and stereospecific IMHB/conformational shielding</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; non-Caco-2 cellular-permeability evidence and series-specific stereochemical effects. Abstract/figure only; cell-permeability evidence is not verified as Caco-2 A-to-B and applies to IMHB-capable matched structures.</td>
</tr>
<tr>
<td><a href="#reference-49">[49]</a></td>
<td>review; bond-order, cyclization, fusion, and ring-based conformational-restriction principles</td>
<td>abstract/figure examined</td>
<td>Abstract only; general medicinal-chemistry heuristic rather than operation-specific permeability evidence.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_142</code></td>
<td rowspan="2" valign="top">2-pyridyl ring N -&gt; 3-pyridyl ring N with fixed external attachment; ring-N relocation</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_143</code></td>
<td rowspan="2" valign="top">2-pyridyl ring N -&gt; 4-pyridyl ring N with fixed external attachment; ring-N relocation</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_144</code></td>
<td rowspan="1" valign="top">2-pyridyl ring N -&gt; CH; 2-pyridyl-to-phenyl N-to-CH deletion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_145</code></td>
<td rowspan="2" valign="top">3-pyridyl ring N -&gt; 4-pyridyl ring N with fixed external attachment; ring-N relocation</td>
<td><a href="#reference-190">[190]</a></td>
<td>primary article; experimental EPSA matched-pair permeability proxy; amide, acid, phenol, donor and bioisostere effects</td>
<td>full-text examined</td>
<td>EPSA is an experimental exposed-polarity/permeability proxy, not Caco-2; several bioisosteres are highly context-dependent, and no blocked-source-derived examples were used. EPSA is an exposed-polarity/permeability proxy, not Caco-2 Papp; family/mechanistic support for generic heteroaryl positional edits does not imply a favorable direction in every series.</td>
</tr>
<tr>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_146</code></td>
<td rowspan="1" valign="top">3-pyridyl ring N -&gt; CH; 3-pyridyl-to-phenyl N-to-CH deletion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_147</code></td>
<td rowspan="1" valign="top">4-pyridyl ring N -&gt; CH; 4-pyridyl-to-phenyl N-to-CH deletion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_148</code></td>
<td rowspan="1" valign="top">aryl C-Cl -&gt; aryl C-F at the same position; halogen replacement</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_149</code></td>
<td rowspan="1" valign="top">aryl C-F at a nonpolar site -&gt; aryl C-H; halogen deletion</td>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_150</code></td>
<td rowspan="1" valign="top">aryl C-H at a nonpolar site -&gt; aryl C-F; halogen installation</td>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_151</code></td>
<td rowspan="1" valign="top">Install chlorine as a bounded hydrophobe</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_152</code></td>
<td rowspan="2" valign="top">aryl methoxy Ar-OCH3 -&gt; aryl difluoromethoxy Ar-OCF2H; methoxy fluorination</td>
<td><a href="#reference-203">[203]</a></td>
<td>primary article; matched physicochemical series; central CH2-to-CF2 and related fluorinated-group effects</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; no Caco-2 endpoint; support is bounded to fluorination-driven physicochemical changes and does not establish a monotonic permeability direction.</td>
</tr>
<tr>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_153</code></td>
<td rowspan="2" valign="top">aryl methyl sulfone Ar-SO2CH3 -&gt; aryl difluoromethyl sulfone Ar-SO2CF2H; methyl-sulfone fluorination</td>
<td><a href="#reference-203">[203]</a></td>
<td>primary article; matched physicochemical series; central CH2-to-CF2 and related fluorinated-group effects</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; no Caco-2 endpoint; support is bounded to fluorination-driven physicochemical changes and does not establish a monotonic permeability direction.</td>
</tr>
<tr>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_154</code></td>
<td rowspan="1" valign="top">Install methyl at an aryl hydrogen site</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_155</code></td>
<td rowspan="1" valign="top">ethyl substituent -&gt; methyl substituent at the same attachment atom; hydrophobe contraction</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_156</code></td>
<td rowspan="2" valign="top">ethyl substituent -CH2CH3 -&gt; 1,1-difluoroethyl -CF2CH3; skeleton-preserving difluorination</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_157</code></td>
<td rowspan="2" valign="top">internal alkyl CH2 -&gt; CF2 with unchanged carbon skeleton and attachments; skeleton-preserving difluorination</td>
<td><a href="#reference-203">[203]</a></td>
<td>primary article; matched physicochemical series; central CH2-to-CF2 and related fluorinated-group effects</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; no Caco-2 endpoint; support is bounded to fluorination-driven physicochemical changes and does not establish a monotonic permeability direction.</td>
</tr>
<tr>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_158</code></td>
<td rowspan="1" valign="top">isopropyl substituent -&gt; cyclopropyl substituent at the same attachment atom; hydrophobe replacement</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_159</code></td>
<td rowspan="1" valign="top">Contract isopropyl to ethyl</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_160</code></td>
<td rowspan="1" valign="top">isopropyl substituent -&gt; tert-butyl substituent at the same attachment atom; hydrophobe expansion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_161</code></td>
<td rowspan="1" valign="top">isopropyl substituent -CH(CH3)2 -&gt; 1,1-difluoroethyl -CF2CH3; skeleton-changing whole-substituent replacement</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td rowspan="2" valign="top"><code>CACO2_PERM_162</code></td>
<td rowspan="2" valign="top">Replace an aryl methyl with trifluoromethyl</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td><a href="#reference-36">[36]</a></td>
<td>review; fluorination as local pKa, H-bond, conformation, lipophilicity and permeability tuning</td>
<td>abstract/figure examined</td>
<td>family-level medicinal-chemistry support; fluorination is nonmonotonic and site-dependent, and no exact A-to-B matched-pair verification is claimed. Abstract/result excerpt only; family-level fluorine support and mechanism, not exact Caco-2 transformations.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_163</code></td>
<td rowspan="1" valign="top">monosubstituted phenyl meta-CH -&gt; N; phenyl-to-3-pyridyl CH-to-N insertion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_164</code></td>
<td rowspan="1" valign="top">monosubstituted phenyl ortho-CH -&gt; N; phenyl-to-2-pyridyl CH-to-N insertion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_165</code></td>
<td rowspan="1" valign="top">monosubstituted phenyl para-CH -&gt; N; phenyl-to-4-pyridyl CH-to-N insertion</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_166</code></td>
<td rowspan="3" valign="top">monosubstituted phenyl ring -&gt; 2-pyrimidinyl ring preserving external attachment; whole-ring aza replacement</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td><a href="#reference-213">[213]</a></td>
<td>primary medicinal-chemistry excerpt; ring-N relocation and pyrimidinyl azaaryl editing precedent</td>
<td>abstract/figure examined</td>
<td>supports ring-edit precedent; exact permeability direction for each enumerated position was not independently verified.</td>
</tr>
<tr>
<td><a href="#reference-214">[214]</a></td>
<td>review; azaaryl/pyridazine replacement as a developability-tuning strategy</td>
<td>abstract/figure examined</td>
<td>family-level heteroaryl support; no claim is made that every positional isomer improves permeability.</td>
</tr>
<tr>
<td rowspan="3" valign="top"><code>CACO2_PERM_167</code></td>
<td rowspan="3" valign="top">monosubstituted phenyl ring -&gt; 3-pyridazinyl ring preserving external attachment; whole-ring aza replacement</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td><a href="#reference-213">[213]</a></td>
<td>primary medicinal-chemistry excerpt; ring-N relocation and pyrimidinyl azaaryl editing precedent</td>
<td>abstract/figure examined</td>
<td>supports ring-edit precedent; exact permeability direction for each enumerated position was not independently verified.</td>
</tr>
<tr>
<td><a href="#reference-214">[214]</a></td>
<td>review; azaaryl/pyridazine replacement as a developability-tuning strategy</td>
<td>abstract/figure examined</td>
<td>family-level heteroaryl support; no claim is made that every positional isomer improves permeability.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_168</code></td>
<td rowspan="1" valign="top">Replace N-methyl azole with N-trifluoromethyl azole</td>
<td><a href="#reference-215">[215]</a></td>
<td>primary article; N-CF3 amine/azole property series with Caco-2 behavior reported in accessible material; N-methyl-azole-to-N-CF3-azole family</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; exact Caco-2 parent/child values and comparison conditions were not independently verified, so evidence is physicochemical_rationale rather than direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_169</code></td>
<td rowspan="1" valign="top">Delete a nonessential methyl substituent</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_170</code></td>
<td rowspan="1" valign="top">Delete a nonessential terminal C2-C3 alkyl substituent</td>
<td><a href="#reference-189">[189]</a></td>
<td>primary data-analysis article; pooled experimental Caco-2 logPapp MMP analysis; donor deletion/masking, amine alkylation direction, acid-to-amide, amide/nitrile and bounded hydrophobe effects</td>
<td>full-text examined</td>
<td>heterogeneous public Caco-2 measurements were aggregated; individual parent/child A-to-B conditions, recovery, transporter context and exact assay provenance were not verified, so these are permeability_proxy rather than direct_Caco2. Aggregated heterogeneous Caco-2 records and MMP rules; no standardized exact A-to-B condition/value pair for these cards, so none is classified direct_Caco2.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_171</code></td>
<td rowspan="1" valign="top">Replace phenyl hydrophobe with cyclopropyl</td>
<td><a href="#reference-198">[198]</a></td>
<td>primary article; experimental Caco-2 passive-diffusion dataset/model; nonlinear logD–molecular-size permeability relationship</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; descriptor-level Caco-2 support rather than exact transformations. Increasing lipophilicity is not monotonically beneficial, and deviations may reflect solubility or biological transport.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_172</code></td>
<td rowspan="1" valign="top">Install difluoromethyl at an aryl hydrogen site</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_173</code></td>
<td rowspan="1" valign="top">Install trifluoromethyl at an aryl hydrogen site</td>
<td><a href="#reference-209">[209]</a></td>
<td>primary article; measured pKa(H), logP, and aqueous solubility; fluoroalkyl/basic-heterocycle tuning</td>
<td>abstract/figure examined</td>
<td>Abstract/figure only; physicochemical rather than direct permeability support. Fluorination and heteroatom edits can shift pKa, logP, and solubility in different directions, so favorable Caco-2 change is conditional.</td>
</tr>
<tr>
<td rowspan="1" valign="top"><code>CACO2_PERM_174</code></td>
<td rowspan="1" valign="top">Propose a permeability edit using model-internal knowledge</td>
<td>—</td>
<td>Model-internal knowledge added during the merge.</td>
<td>Not applicable</td>
<td>No literature source was assigned.</td>
</tr>
</tbody>
</table>

## Usage Notes

- Repeated editing idea IDs indicate that multiple literature sources were mapped
  to that editing idea; each row records one editing idea–source relationship.
- A source's `supported_strategy_ids` entry does not necessarily mean that the
  publication directly demonstrates every mapped editing idea. The mappings also
  include indirect mechanistic, physicochemical, structural, matched-pair
  family, and review-level support.
- Use `review_depth` and "Limitations / notes" to distinguish direct evidence,
  proxy evidence, heuristics, and mechanistic hypotheses.
- In the editing idea–source mappings, `—` indicates model-internal knowledge with
  no assigned literature source. Source counts include only literature assigned to at least one editing idea. Source <a href="#reference-172">[172]</a> is the one unresolved bibliographic identity;
  its editing idea mapping is retained without assigning a guessed publication.
- No source text is reproduced. This document records only bibliographic
  identifiers and concise support information from the merge evidence.

## References

<ol>
<li id="reference-1">Bergner A, Parel SP. Hit Expansion Approaches Using Multiple Similarity Methods and Virtualized Query Structures. <em>Journal of Chemical Information and Modeling</em>. 2013;53(5):1057–1066. <a href="https://doi.org/10.1021/ci400059p">DOI: 10.1021/ci400059p</a>.</li>
<li id="reference-2">Jurczyk J, Lux MC, Adpressa D, et al. Photomediated ring contraction of saturated heterocycles. <em>Science</em>. 2021;373(6558):1004–1012. <a href="https://doi.org/10.1126/science.abi7183">DOI: 10.1126/science.abi7183</a>.</li>
<li id="reference-3">Ueno R, Hirano S, Takaya J. Pyrrolidine synthesis via ring contraction of pyridines. <em>Nature Communications</em>. 2025;16(1):2426. <a href="https://doi.org/10.1038/s41467-025-57527-w">DOI: 10.1038/s41467-025-57527-w</a>.</li>
<li id="reference-4">Bauer MR, Di Fruscia P, Lucas SCC, et al. Put a ring on it: application of small aliphatic rings in medicinal chemistry. <em>RSC Medicinal Chemistry</em>. 2021;12(4):448–471. <a href="https://doi.org/10.1039/d0md00370k">DOI: 10.1039/d0md00370k</a>.</li>
<li id="reference-5">Jurczyk J, Woo J, Kim SF, et al. Single-atom logic for heterocycle editing. <em>Nature Synthesis</em>. 2022;1(5):352–364. <a href="https://doi.org/10.1038/s44160-022-00052-1">DOI: 10.1038/s44160-022-00052-1</a>.</li>
<li id="reference-6">Ertl P, Altmann E, Racine S, et al. Ring replacement recommender: Ring modifications for improving biological activity. <em>European Journal of Medicinal Chemistry</em>. 2022;238:114483. <a href="https://doi.org/10.1016/j.ejmech.2022.114483">DOI: 10.1016/j.ejmech.2022.114483</a>.</li>
<li id="reference-7">Clarke AK, Unsworth WP. A happy medium: the synthesis of medicinally important medium-sized rings via ring expansion. <em>Chemical Science</em>. 2020;11(11):2876–2881. <a href="https://doi.org/10.1039/d0sc00568a">DOI: 10.1039/d0sc00568a</a>.</li>
<li id="reference-8">Wang S, Dong G, Sheng C. Structural simplification: an efficient strategy in lead optimization. <em>Acta Pharmaceutica Sinica B</em>. 2019;9(5):880–901. <a href="https://doi.org/10.1016/j.apsb.2019.05.004">DOI: 10.1016/j.apsb.2019.05.004</a>.</li>
<li id="reference-9">Tang K, Wang S, Gao W, et al. Harnessing the cyclization strategy for new drug discovery. <em>Acta Pharmaceutica Sinica B</em>. 2022;12(12):4309–4326. <a href="https://doi.org/10.1016/j.apsb.2022.09.022">DOI: 10.1016/j.apsb.2022.09.022</a>.</li>
<li id="reference-10">Sun H, Tawa G, Wallqvist A. Classification of scaffold-hopping approaches. <em>Drug Discovery Today</em>. 2012;17(7-8):310–324. <a href="https://doi.org/10.1016/j.drudis.2011.10.024">DOI: 10.1016/j.drudis.2011.10.024</a>.</li>
<li id="reference-11">Aldeghi M, Malhotra S, Selwood DL, et al. Two‐ and Three‐dimensional Rings in Drugs. <em>Chemical Biology &amp; Drug Design</em>. 2014;83(4):450–461. <a href="https://doi.org/10.1111/cbdd.12260">DOI: 10.1111/cbdd.12260</a>.</li>
<li id="reference-12">Ertl P, Altmann E, Wilcken R. Ring systems in medicinal chemistry: A cheminformatics analysis of ring popularity in drug discovery over time. <em>European Journal of Medicinal Chemistry</em>. 2025;300:118178. <a href="https://doi.org/10.1016/j.ejmech.2025.118178">DOI: 10.1016/j.ejmech.2025.118178</a>.</li>
<li id="reference-13">Liu DH, Pflüger PM, Outlaw A, et al. Late-Stage Saturation of Drug Molecules. <em>Journal of the American Chemical Society</em>. 2024;146(17):11866–11875. <a href="https://doi.org/10.1021/jacs.4c00807">DOI: 10.1021/jacs.4c00807</a>.</li>
<li id="reference-14">Zhang F, Sasmal HS, Rana D, et al. Switchable and Chemoselective Arene Hydrogenation for Efficient Late Stage Applications. <em>Journal of the American Chemical Society</em>. 2024;146(27):18682–18688. <a href="https://doi.org/10.1021/jacs.4c05883">DOI: 10.1021/jacs.4c05883</a>.</li>
<li id="reference-15">Tsien J, Hu C, Merchant RR, et al. Three-dimensional saturated C(sp3)-rich bioisosteres for benzene. <em>Nature Reviews Chemistry</em>. 2024;8(8):605–627. <a href="https://doi.org/10.1038/s41570-024-00623-0">DOI: 10.1038/s41570-024-00623-0</a>.</li>
<li id="reference-16">Lovering F, Bikker J, Humblet C. Escape from Flatland: Increasing Saturation as an Approach to Improving Clinical Success. <em>Journal of Medicinal Chemistry</em>. 2009;52(21):6752–6756. <a href="https://doi.org/10.1021/jm901241e">DOI: 10.1021/jm901241e</a>.</li>
<li id="reference-17">Ritchie TJ, Macdonald SJF, Young RJ, et al. The impact of aromatic ring count on compound developability: further insights by examining carbo-and hetero-aromatic and-aliphatic ring types. <em>Drug Discovery Today</em>. 2011;16(3-4):164–171. <a href="https://doi.org/10.1016/j.drudis.2010.11.014">DOI: 10.1016/j.drudis.2010.11.014</a>.</li>
<li id="reference-18">Cuozzo A, Daina A, Perez MAS, et al. SwissBioisostere 2021: updated structural, bioactivity and physicochemical data delivered by a reshaped web interface. <em>Nucleic Acids Research</em>. 2022;50(D1):D1382–D1390. <a href="https://doi.org/10.1093/nar/gkab1047">DOI: 10.1093/nar/gkab1047</a>.</li>
<li id="reference-19">Leach AG, Jones HD, Cosgrove DA, et al. Matched Molecular Pairs as a Guide in the Optimization of Pharmaceutical Properties; a Study of Aqueous Solubility, Plasma Protein Binding and Oral Exposure. <em>Journal of Medicinal Chemistry</em>. 2006;49(23):6672–6682. <a href="https://doi.org/10.1021/jm0605233">DOI: 10.1021/jm0605233</a>.</li>
<li id="reference-20">O’Boyle NM, Boström J, Sayle RA, et al. Using Matched Molecular Series as a Predictive Tool To Optimize Biological Activity. <em>Journal of Medicinal Chemistry</em>. 2014;57(6):2704–2713. <a href="https://doi.org/10.1021/jm500022q">DOI: 10.1021/jm500022q</a>.</li>
<li id="reference-21">Sheridan RP. The Most Common Chemical Replacements in Drug-Like Compounds. <em>Journal of Chemical Information and Computer Sciences</em>. 2002;42(1):103–108. <a href="https://doi.org/10.1021/ci0100806">DOI: 10.1021/ci0100806</a>.</li>
<li id="reference-22">Wu X, Zhang Y, Liu S, et al. Applications of “linkers” in fragment-based drug design. <em>Bioorganic Chemistry</em>. 2022;127:105921. <a href="https://doi.org/10.1016/j.bioorg.2022.105921">DOI: 10.1016/j.bioorg.2022.105921</a>.</li>
<li id="reference-23">Takeuchi K, Kunimoto R, Bajorath J. Global Assessment of Substituents on the Basis of Analogue Series. <em>Journal of Medicinal Chemistry</em>. 2020;63(23):15013–15020. <a href="https://doi.org/10.1021/acs.jmedchem.0c01607">DOI: 10.1021/acs.jmedchem.0c01607</a>.</li>
<li id="reference-24">Pinheiro PDSM, Franco LS, Fraga CAM. The Magic Methyl and Its Tricks in Drug Discovery and Development. <em>Pharmaceuticals</em>. 2023;16(8):1157. <a href="https://doi.org/10.3390/ph16081157">DOI: 10.3390/ph16081157</a>.</li>
<li id="reference-25">Huo T, Zhao X, Cheng Z, et al. Late-stage modification of bioactive compounds: Improving druggability through efficient molecular editing. <em>Acta Pharmaceutica Sinica B</em>. 2024;14(3):1030–1076. <a href="https://doi.org/10.1016/j.apsb.2023.11.021">DOI: 10.1016/j.apsb.2023.11.021</a>.</li>
<li id="reference-26">Hajduk PJ, Sauer DR. Statistical Analysis of the Effects of Common Chemical Substituents on Ligand Potency. <em>Journal of Medicinal Chemistry</em>. 2008;51(3):553–564. <a href="https://doi.org/10.1021/jm070838y">DOI: 10.1021/jm070838y</a>.</li>
<li id="reference-27">Schönherr H, Cernak T. Profound Methyl Effects in Drug Discovery and a Call for New CH Methylation Reactions. <em>Angewandte Chemie International Edition</em>. 2013;52(47):12256–12267. <a href="https://doi.org/10.1002/anie.201303207">DOI: 10.1002/anie.201303207</a>.</li>
<li id="reference-28">Pennington LD, Aquila BM, Choi Y, et al. Positional Analogue Scanning: An Effective Strategy for Multiparameter Optimization in Drug Design. <em>Journal of Medicinal Chemistry</em>. 2020;63(17):8956–8976. <a href="https://doi.org/10.1021/acs.jmedchem.9b02092">DOI: 10.1021/acs.jmedchem.9b02092</a>.</li>
<li id="reference-29">Schuetz DA, Richter L, Martini R, et al. A structure–kinetic relationship study using matched molecular pair analysis. <em>RSC Medicinal Chemistry</em>. 2020;11(11):1285–1294. <a href="https://doi.org/10.1039/d0md00178c">DOI: 10.1039/d0md00178c</a>.</li>
<li id="reference-30">Griffen E, Leach AG, Robb GR, et al. Matched Molecular Pairs as a Medicinal Chemistry Tool. <em>Journal of Medicinal Chemistry</em>. 2011;54(22):7739–7750. <a href="https://doi.org/10.1021/jm200452d">DOI: 10.1021/jm200452d</a>.</li>
<li id="reference-31">Dubois MAJ, Croft RA, Ding Y, et al. Investigating 3,3-diaryloxetanes as potential bioisosteres through matched molecular pair analysis. <em>RSC Medicinal Chemistry</em>. 2021;12(12):2045–2052. <a href="https://doi.org/10.1039/d1md00248a">DOI: 10.1039/d1md00248a</a>.</li>
<li id="reference-32">Wirth M, Zoete V, Michielin O, et al. SwissBioisostere: a database of molecular replacements for ligand design. <em>Nucleic Acids Research</em>. 2013;41(D1):D1137–D1143. <a href="https://doi.org/10.1093/nar/gks1059">DOI: 10.1093/nar/gks1059</a>.</li>
<li id="reference-33">Meanwell NA. The Influence of Bioisosteres in Drug Design: Tactical Applications to Address Developability Problems. In: Meanwell NA, editor. <em>Tactics in Contemporary Drug Design</em>. Topics in Medicinal Chemistry, vol. 9. Berlin, Heidelberg: Springer; 2013. p. 283–381. <a href="https://doi.org/10.1007/7355_2013_29">DOI: 10.1007/7355_2013_29</a>.</li>
<li id="reference-34">Kumari S, Carmona AV, Tiwari AK, et al. Amide Bond Bioisosteres: Strategies, Synthesis, and Successes. <em>Journal of Medicinal Chemistry</em>. 2020;63(21):12290–12358. <a href="https://doi.org/10.1021/acs.jmedchem.0c00530">DOI: 10.1021/acs.jmedchem.0c00530</a>.</li>
<li id="reference-35">Lassalas P, Gay B, Lasfargeas C, et al. Structure Property Relationships of Carboxylic Acid Isosteres. <em>Journal of Medicinal Chemistry</em>. 2016;59(7):3183–3203. <a href="https://doi.org/10.1021/acs.jmedchem.5b01963">DOI: 10.1021/acs.jmedchem.5b01963</a>.</li>
<li id="reference-36">Gillis EP, Eastman KJ, Hill MD, et al. Applications of Fluorine in Medicinal Chemistry. <em>Journal of Medicinal Chemistry</em>. 2015;58(21):8315–8359. <a href="https://doi.org/10.1021/acs.jmedchem.5b00258">DOI: 10.1021/acs.jmedchem.5b00258</a>.</li>
<li id="reference-37">Langdon SR, Ertl P, Brown N. Bioisosteric Replacement and Scaffold Hopping in Lead Generation and Optimization. <em>Molecular Informatics</em>. 2010;29(5):366–385. <a href="https://doi.org/10.1002/minf.201000019">DOI: 10.1002/minf.201000019</a>.</li>
<li id="reference-38">Caron G, Kihlberg J, Ermondi G. Intramolecular hydrogen bonding: An opportunity for improved design in medicinal chemistry. <em>Medicinal Research Reviews</em>. 2019;39(5):1707–1729. <a href="https://doi.org/10.1002/med.21562">DOI: 10.1002/med.21562</a>.</li>
<li id="reference-39">Berlin CB, Sharma E, Kozlowski MC. Quantification of Hydrogen-Bond-Donating Ability of Biologically Relevant Compounds. <em>The Journal of Organic Chemistry</em>. 2024;89(7):4684–4690. <a href="https://doi.org/10.1021/acs.joc.3c02939">DOI: 10.1021/acs.joc.3c02939</a>.</li>
<li id="reference-40">Rafi SB, Hearn BR, Vedantham P, et al. Predicting and Improving the Membrane Permeability of Peptidic Small Molecules. <em>Journal of Medicinal Chemistry</em>. 2012;55(7):3163–3169. <a href="https://doi.org/10.1021/jm201634q">DOI: 10.1021/jm201634q</a>.</li>
<li id="reference-41">Over B, McCarren P, Artursson P, et al. Impact of Stereospecific Intramolecular Hydrogen Bonding on Cell Permeability and Physicochemical Properties. <em>Journal of Medicinal Chemistry</em>. 2014;57(6):2746–2754. <a href="https://doi.org/10.1021/jm500059t">DOI: 10.1021/jm500059t</a>.</li>
<li id="reference-42">Manallack DT. The pKaDistribution of Drugs: Application to Drug Discovery. <em>Perspectives in Medicinal Chemistry</em>. 2007;1:25–38. <a href="https://doi.org/10.1177/1177391x0700100003">DOI: 10.1177/1177391x0700100003</a>.</li>
<li id="reference-43">Manallack DT, Prankerd RJ, Yuriev E, et al. The significance of acid/base properties in drug discovery. <em>Chem. Soc. Rev</em>. 2013;42(2):485–496. <a href="https://doi.org/10.1039/c2cs35348b">DOI: 10.1039/c2cs35348b</a>.</li>
<li id="reference-44">Manallack DT. The acid–base profile of a contemporary set of drugs: implications for drug discovery. <em>SAR and QSAR in Environmental Research</em>. 2009;20(7-8):611–655. <a href="https://doi.org/10.1080/10629360903438313">DOI: 10.1080/10629360903438313</a>.</li>
<li id="reference-45">Abraham MH, Abraham RJ, Acree WE, et al. An NMR Method for the Quantitative Assessment of Intramolecular Hydrogen Bonding; Application to Physicochemical, Environmental, and Biochemical Properties. <em>The Journal of Organic Chemistry</em>. 2014;79(22):11075–11083. <a href="https://doi.org/10.1021/jo502080p">DOI: 10.1021/jo502080p</a>.</li>
<li id="reference-46">Kuhn B, Mohr P, Stahl M. Intramolecular Hydrogen Bonding in Medicinal Chemistry. <em>Journal of Medicinal Chemistry</em>. 2010;53(6):2601–2611. <a href="https://doi.org/10.1021/jm100087s">DOI: 10.1021/jm100087s</a>.</li>
<li id="reference-47">Toenjes ST, Gustafson JL. Atropisomerism in Medicinal Chemistry: Challenges and Opportunities. <em>Future Medicinal Chemistry</em>. 2018;10(4):409–422. <a href="https://doi.org/10.4155/fmc-2017-0152">DOI: 10.4155/fmc-2017-0152</a>.</li>
<li id="reference-48">Olanders G, Alogheli H, Brandt P, et al. Conformational analysis of macrocycles: comparing general and specialized methods. <em>Journal of Computer-Aided Molecular Design</em>. 2020;34(3):231–252. <a href="https://doi.org/10.1007/s10822-020-00277-2">DOI: 10.1007/s10822-020-00277-2</a>.</li>
<li id="reference-49">de Sena M Pinheiro P, Rodrigues DA, do Couto Maia R, et al. The Use of Conformational Restriction in Medicinal Chemistry. <em>Current Topics in Medicinal Chemistry</em>. 2019;19(19):1712–1733. <a href="https://doi.org/10.2174/1568026619666190712205025">DOI: 10.2174/1568026619666190712205025</a>.</li>
<li id="reference-50">Brown N, Jacoby E. On Scaffolds and Hopping in Medicinal Chemistry. <em>Mini-Reviews in Medicinal Chemistry</em>. 2006;6(11):1217–1229. <a href="https://doi.org/10.2174/138955706778742768">DOI: 10.2174/138955706778742768</a>.</li>
<li id="reference-51">Morizzo E, Capelli F, Lenzi O, et al. Scouting Human A3 Adenosine Receptor Antagonist Binding Mode Using a Molecular Simplification Approach: From Triazoloquinoxaline to a Pyrimidine Skeleton as a Key Study. <em>Journal of Medicinal Chemistry</em>. 2007;50(26):6596–6606. <a href="https://doi.org/10.1021/jm070852a">DOI: 10.1021/jm070852a</a>.</li>
<li id="reference-52">Di Martino RMC, Maxwell BD, Pirali T. Deuterium in drug discovery: progress, opportunities and challenges. <em>Nature Reviews Drug Discovery</em>. 2023;22(7):562–584. <a href="https://doi.org/10.1038/s41573-023-00703-8">DOI: 10.1038/s41573-023-00703-8</a>.</li>
<li id="reference-53">Engelhardt H, Böse D, Petronczki M, et al. Start Selective and Rigidify: The Discovery Path toward a Next Generation of EGFR Tyrosine Kinase Inhibitors. <em>Journal of Medicinal Chemistry</em>. 2019;62(22):10272–10293. <a href="https://doi.org/10.1021/acs.jmedchem.9b01169">DOI: 10.1021/acs.jmedchem.9b01169</a>.</li>
<li id="reference-54">Abdelraheem EMM, Kurpiewska K, Kalinowska-Tłuścik J, et al. Artificial Macrocycles by Ugi Reaction and Passerini Ring Closure. <em>The Journal of Organic Chemistry</em>. 2016;81(19):8789–8795. <a href="https://doi.org/10.1021/acs.joc.6b01430">DOI: 10.1021/acs.joc.6b01430</a>.</li>
<li id="reference-55">Aertgeerts K, Skene R, Yano J, et al. Structural Analysis of the Mechanism of Inhibition and Allosteric Activation of the Kinase Domain of HER2 Protein. <em>Journal of Biological Chemistry</em>. 2011;286(21):18756–18765. <a href="https://doi.org/10.1074/jbc.m110.206193">DOI: 10.1074/jbc.m110.206193</a>.</li>
<li id="reference-56">Stamos J, Sliwkowski MX, Eigenbrot C. Structure of the Epidermal Growth Factor Receptor Kinase Domain Alone and in Complex with a 4-Anilinoquinazoline Inhibitor. <em>Journal of Biological Chemistry</em>. 2002;277(48):46265–46272. <a href="https://doi.org/10.1074/jbc.m207135200">DOI: 10.1074/jbc.m207135200</a>.</li>
<li id="reference-57">Lü S, Zheng W, Ji L, et al. Synthesis, characterization, screening and docking analysis of 4-anilinoquinazoline derivatives as tyrosine kinase inhibitors. <em>European Journal of Medicinal Chemistry</em>. 2013;61:84–94. <a href="https://doi.org/10.1016/j.ejmech.2012.07.036">DOI: 10.1016/j.ejmech.2012.07.036</a>.</li>
<li id="reference-58">Todsaporn D, Zubenko A, Kartsev V, et al. Discovery of Novel EGFR Inhibitor Targeting Wild-Type and Mutant Forms of EGFR: In Silico and In Vitro Study. <em>Molecules</em>. 2023;28(7):3014. <a href="https://doi.org/10.3390/molecules28073014">DOI: 10.3390/molecules28073014</a>.</li>
<li id="reference-59">Morese PA, Ahmad A, Martin MP, et al. Factors affecting irreversible inhibition of EGFR and influence of chirality on covalent binding. <em>Communications Chemistry</em>. 2025;8(1):111. <a href="https://doi.org/10.1038/s42004-025-01501-6">DOI: 10.1038/s42004-025-01501-6</a>.</li>
<li id="reference-60">Wood ER, Truesdale AT, McDonald OB, et al. A Unique Structure for Epidermal Growth Factor Receptor Bound to GW572016 (Lapatinib). <em>Cancer Research</em>. 2004;64(18):6652–6659. <a href="https://doi.org/10.1158/0008-5472.can-04-1168">DOI: 10.1158/0008-5472.can-04-1168</a>.</li>
<li id="reference-61">Li M, Xue N, Liu X, et al. Discovery of Potent EGFR Inhibitors With 6-Arylureido-4-anilinoquinazoline Derivatives. <em>Frontiers in Pharmacology</em>. 2021;12:647591. <a href="https://doi.org/10.3389/fphar.2021.647591">DOI: 10.3389/fphar.2021.647591</a>.</li>
<li id="reference-62">Zhu SJ, Zhao P, Yang J, et al. Structural insights into drug development strategy targeting EGFR T790M/C797S. <em>Oncotarget</em>. 2018;9(17):13652–13665. <a href="https://doi.org/10.18632/oncotarget.24113">DOI: 10.18632/oncotarget.24113</a>.</li>
<li id="reference-63">Solca F, Dahl G, Zoephel A, et al. Target Binding Properties and Cellular Activity of Afatinib (BIBW 2992), an Irreversible ErbB Family Blocker. <em>The Journal of Pharmacology and Experimental Therapeutics</em>. 2012;343(2):342–350. <a href="https://doi.org/10.1124/jpet.112.197756">DOI: 10.1124/jpet.112.197756</a>.</li>
<li id="reference-64">Li DD, Qin YJ, Sun J, et al. Optimization of Substituted 6-Salicyl-4-Anilinoquinazoline Derivatives as Dual EGFR/HER2 Tyrosine Kinase Inhibitors. <em>PLOS ONE</em>. 2013;8(8):e69427. <a href="https://doi.org/10.1371/journal.pone.0069427">DOI: 10.1371/journal.pone.0069427</a>.</li>
<li id="reference-65">Hou W, Ren Y, Zhang Z, et al. Novel quinazoline derivatives bearing various 6-benzamide moieties as highly selective and potent EGFR inhibitors. <em>Bioorganic &amp; Medicinal Chemistry</em>. 2018;26(8):1740–1750. <a href="https://doi.org/10.1016/j.bmc.2018.02.022">DOI: 10.1016/j.bmc.2018.02.022</a>.</li>
<li id="reference-66">Hamed MM, Abou El Ella DA, Keeton AB, et al. 6‐Aryl and Heterocycle Quinazoline Derivatives as Potent EGFR Inhibitors with Improved Activity toward Gefitinib‐Sensitive and‐Resistant Tumor Cell Lines. <em>ChemMedChem</em>. 2013;8(9):1495–1504. <a href="https://doi.org/10.1002/cmdc.201300147">DOI: 10.1002/cmdc.201300147</a>.</li>
<li id="reference-67">Li DD, Fang F, Li JR, et al. Discovery of 6-substituted 4-anilinoquinazolines with dioxygenated rings as novel EGFR tyrosine kinase inhibitors. <em>Bioorganic &amp; Medicinal Chemistry Letters</em>. 2012;22(18):5870–5875. <a href="https://doi.org/10.1016/j.bmcl.2012.07.079">DOI: 10.1016/j.bmcl.2012.07.079</a>.</li>
<li id="reference-68">Qin X, Lv Y, Liu P, et al. Novel morpholin-3-one fused quinazoline derivatives as EGFR tyrosine kinase inhibitors. <em>Bioorganic &amp; Medicinal Chemistry Letters</em>. 2016;26(6):1571–1575. <a href="https://doi.org/10.1016/j.bmcl.2016.02.009">DOI: 10.1016/j.bmcl.2016.02.009</a>.</li>
<li id="reference-69">Park JH, Liu Y, Lemmon MA, et al. Erlotinib binds both inactive and active conformations of the EGFR tyrosine kinase domain. <em>Biochemical Journal</em>. 2012;448(3):417–423. <a href="https://doi.org/10.1042/bj20121513">DOI: 10.1042/bj20121513</a>.</li>
<li id="reference-70">Huang Y, Rizzo RC. A Water-Based Mechanism of Specificity and Resistance for Lapatinib with ErbB Family Kinases. <em>Biochemistry</em>. 2012;51(12):2390–2406. <a href="https://doi.org/10.1021/bi2016553">DOI: 10.1021/bi2016553</a>.</li>
<li id="reference-71">Bugge S, Kaspersen SJ, Larsen S, et al. Structure–activity study leading to identification of a highly active thienopyrimidine based EGFR inhibitor. <em>European Journal of Medicinal Chemistry</em>. 2014;75:354–374. <a href="https://doi.org/10.1016/j.ejmech.2014.01.042">DOI: 10.1016/j.ejmech.2014.01.042</a>.</li>
<li id="reference-72">Wu J, Chen W, Xia G, et al. Design, Synthesis, and Biological Evaluation of Novel Conformationally Constrained Inhibitors Targeting EGFR. <em>ACS Medicinal Chemistry Letters</em>. 2013;4(10):974–978. <a href="https://doi.org/10.1021/ml4002437">DOI: 10.1021/ml4002437</a>.</li>
<li id="reference-73">Wu CH, Coumar MS, Chu CY, et al. Design and Synthesis of Tetrahydropyridothieno[2,3-d]pyrimidine Scaffold Based Epidermal Growth Factor Receptor (EGFR) Kinase Inhibitors: The Role of Side Chain Chirality and Michael Acceptor Group for Maximal Potency. <em>Journal of Medicinal Chemistry</em>. 2010;53(20):7316–7326. <a href="https://doi.org/10.1021/jm100607r">DOI: 10.1021/jm100607r</a>.</li>
<li id="reference-74">Zhang Q, Liu Y, Gao F, et al. Discovery of EGFR Selective 4,6-Disubstituted Pyrimidines from a Combinatorial Kinase-Directed Heterocycle Library. <em>Journal of the American Chemical Society</em>. 2006;128(7):2182–2183. <a href="https://doi.org/10.1021/ja0567485">DOI: 10.1021/ja0567485</a>.</li>
<li id="reference-75">Kumar M, Joshi G, Arora S, et al. Design and Synthesis of Non-Covalent Imidazo[1,2-a]quinoxaline-Based Inhibitors of EGFR and Their Anti-Cancer Assessment. <em>Molecules</em>. 2021;26(5):1490. <a href="https://doi.org/10.3390/molecules26051490">DOI: 10.3390/molecules26051490</a>.</li>
<li id="reference-76">Abo Al-Hamd MG, Tawfik HO, Abdullah O, et al. Recruitment of hexahydroquinoline as anticancer scaffold targeting inhibition of wild and mutants EGFR (EGFR WT , EGFR T790M , and EGFR L858R). <em>Journal of Enzyme Inhibition and Medicinal Chemistry</em>. 2023;38(1):2241674. <a href="https://doi.org/10.1080/14756366.2023.2241674">DOI: 10.1080/14756366.2023.2241674</a>.</li>
<li id="reference-77">Morese PA, Anthony N, Bodnarchuk M, et al. Targeting Cytotoxic Agents through EGFR-Mediated Covalent Binding and Release. <em>Journal of Medicinal Chemistry</em>. 2023;66(17):12324–12341. <a href="https://doi.org/10.1021/acs.jmedchem.3c00845">DOI: 10.1021/acs.jmedchem.3c00845</a>.</li>
<li id="reference-78">Pemberton N, Compagne N, Argyrou A, et al. Vinylpyridine as a Tunable Covalent Warhead Targeting C797 in EGFR. <em>ACS Medicinal Chemistry Letters</em>. 2024;15(5):583–589. <a href="https://doi.org/10.1021/acsmedchemlett.3c00425">DOI: 10.1021/acsmedchemlett.3c00425</a>.</li>
<li id="reference-79">Xia G, Chen W, Zhang J, et al. A Chemical Tuned Strategy to Develop Novel Irreversible EGFR-TK Inhibitors with Improved Safety and Pharmacokinetic Profiles. <em>Journal of Medicinal Chemistry</em>. 2014;57(23):9889–9900. <a href="https://doi.org/10.1021/jm5014659">DOI: 10.1021/jm5014659</a>.</li>
<li id="reference-80">Schwartz PA, Kuzmic P, Solowiej J, et al. Covalent EGFR inhibitor analysis reveals importance of reversible interactions to potency and mechanisms of drug resistance. <em>Proceedings of the National Academy of Sciences</em>. 2014;111(1):173–178. <a href="https://doi.org/10.1073/pnas.1313733111">DOI: 10.1073/pnas.1313733111</a>.</li>
<li id="reference-81">Carmi C, Galvani E, Vacondio F, et al. Irreversible Inhibition of Epidermal Growth Factor Receptor Activity by 3-Aminopropanamides. <em>Journal of Medicinal Chemistry</em>. 2012;55(5):2251–2264. <a href="https://doi.org/10.1021/jm201507x">DOI: 10.1021/jm201507x</a>.</li>
<li id="reference-82">Zhao Z, Bourne PE. How Ligands Interact with the Kinase Hinge. <em>ACS Medicinal Chemistry Letters</em>. 2023;14(11):1503–1508. <a href="https://doi.org/10.1021/acsmedchemlett.3c00212">DOI: 10.1021/acsmedchemlett.3c00212</a>.</li>
<li id="reference-83">Irie T, Sawa M. 7-Azaindole: A Versatile Scaffold for Developing Kinase Inhibitors. <em>Chemical and Pharmaceutical Bulletin</em>. 2018;66(1):29–36. <a href="https://doi.org/10.1248/cpb.c17-00380">DOI: 10.1248/cpb.c17-00380</a>.</li>
<li id="reference-84">Cui JJ, Tran-Dubé M, Shen H, et al. Structure Based Drug Design of Crizotinib (PF-02341066), a Potent and Selective Dual Inhibitor of Mesenchymal–Epithelial Transition Factor (c-MET) Kinase and Anaplastic Lymphoma Kinase (ALK). <em>Journal of Medicinal Chemistry</em>. 2011;54(18):6342–6363. <a href="https://doi.org/10.1021/jm2007613">DOI: 10.1021/jm2007613</a>.</li>
<li id="reference-85">Klein T, Tucker J, Holdgate GA, et al. FGFR1 Kinase Inhibitors: Close Regioisomers Adopt Divergent Binding Modes and Display Distinct Biophysical Signatures. <em>ACS Medicinal Chemistry Letters</em>. 2014;5(2):166–171. <a href="https://doi.org/10.1021/ml4004205">DOI: 10.1021/ml4004205</a>.</li>
<li id="reference-86">Norman RA, Schott AK, Andrews DM, et al. Protein–Ligand Crystal Structures Can Guide the Design of Selective Inhibitors of the FGFR Tyrosine Kinase. <em>Journal of Medicinal Chemistry</em>. 2012;55(11):5003–5012. <a href="https://doi.org/10.1021/jm3004043">DOI: 10.1021/jm3004043</a>.</li>
<li id="reference-87">Ballard P, Bradbury RH, Harris CS, et al. Inhibitors of epidermal growth factor receptor tyrosine kinase: Novel C-5 substituted anilinoquinazolines designed to target the ribose pocket. <em>Bioorganic &amp; Medicinal Chemistry Letters</em>. 2006;16(6):1633–1637. <a href="https://doi.org/10.1016/j.bmcl.2005.12.028">DOI: 10.1016/j.bmcl.2005.12.028</a>.</li>
<li id="reference-88">Murray CW, Berdini V, Buck IM, et al. Fragment-Based Discovery of Potent and Selective DDR1/2 Inhibitors. <em>ACS Medicinal Chemistry Letters</em>. 2015;6(7):798–803. <a href="https://doi.org/10.1021/acsmedchemlett.5b00143">DOI: 10.1021/acsmedchemlett.5b00143</a>.</li>
<li id="reference-89">Arter C, Trask L, Ward S, et al. Structural features of the protein kinase domain and targeted binding by small-molecule inhibitors. <em>Journal of Biological Chemistry</em>. 2022;298(8):102247. <a href="https://doi.org/10.1016/j.jbc.2022.102247">DOI: 10.1016/j.jbc.2022.102247</a>.</li>
<li id="reference-90">Cowan-Jacob SW, Fendrich G, Floersheimer A, et al. Structural biology contributions to the discovery of drugs to treat chronic myelogenous leukaemia. <em>Acta Crystallographica Section D Biological Crystallography</em>. 2007;63(1):80–93. <a href="https://doi.org/10.1107/s0907444906047287">DOI: 10.1107/s0907444906047287</a>.</li>
<li id="reference-91">Zhou T, Commodore L, Huang WS, et al. Structural Mechanism of the Pan‐BCR‐ABL Inhibitor Ponatinib (AP24534): Lessons for Overcoming Kinase Inhibitor Resistance. <em>Chemical Biology &amp; Drug Design</em>. 2011;77(1):1–11. <a href="https://doi.org/10.1111/j.1747-0285.2010.01054.x">DOI: 10.1111/j.1747-0285.2010.01054.x</a>.</li>
<li id="reference-92">Lafleur K, Dong J, Huang D, et al. Optimization of Inhibitors of the Tyrosine Kinase EphB4. 2. Cellular Potency Improvement and Binding Mode Validation by X‑ray Crystallography. <em>Journal of Medicinal Chemistry</em>. 2013;56(1):84–96. <a href="https://doi.org/10.1021/jm301187e">DOI: 10.1021/jm301187e</a>.</li>
<li id="reference-93">Heroven C, Georgi V, Ganotra GK, et al. Halogen–Aromatic π Interactions Modulate Inhibitor Residence Times. <em>Angewandte Chemie International Edition</em>. 2018;57(24):7220–7224. <a href="https://doi.org/10.1002/anie.201801666">DOI: 10.1002/anie.201801666</a>.</li>
<li id="reference-94">Bissantz C, Kuhn B, Stahl M. A Medicinal Chemist’s Guide to Molecular Interactions. <em>Journal of Medicinal Chemistry</em>. 2010;53(14):5061–5084. <a href="https://doi.org/10.1021/jm100112j">DOI: 10.1021/jm100112j</a>.</li>
<li id="reference-95">Wood ER, Truesdale AT, McDonald OB, et al. A Unique Structure for Epidermal Growth Factor Receptor Bound to GW572016 (Lapatinib). <em>Cancer Research</em>. 2004;64(18):6652–6659. <a href="https://doi.org/10.1158/0008-5472.can-04-1168">DOI: 10.1158/0008-5472.can-04-1168</a>.</li>
<li id="reference-96">Horbert R, Pinchuk B, Johannes E, et al. Optimization of Potent DFG-in Inhibitors of Platelet Derived Growth Factor Receptorβ (PDGF-Rβ) Guided by Water Thermodynamics. <em>Journal of Medicinal Chemistry</em>. 2015;58(1):170–182. <a href="https://doi.org/10.1021/jm500373x">DOI: 10.1021/jm500373x</a>.</li>
<li id="reference-97">Zhao H, Huang D, Caflisch A. Discovery of Tyrosine Kinase Inhibitors by Docking into an Inactive Kinase Conformation Generated by Molecular Dynamics. <em>ChemMedChem</em>. 2012;7(11):1983–1990. <a href="https://doi.org/10.1002/cmdc.201200331">DOI: 10.1002/cmdc.201200331</a>.</li>
<li id="reference-98">Ellis JM, Altman MD, Cash B, et al. Carboxamide Spleen Tyrosine Kinase (Syk) Inhibitors: Leveraging Ground State Interactions To Accelerate Optimization. <em>ACS Medicinal Chemistry Letters</em>. 2016;7(12):1151–1155. <a href="https://doi.org/10.1021/acsmedchemlett.6b00353">DOI: 10.1021/acsmedchemlett.6b00353</a>.</li>
<li id="reference-99">Lopez-Tapia F, Lou Y, Brotherton-Pleiss C, et al. A potent seven-membered cyclic BTK (Bruton's tyrosine Kinase) chiral inhibitor conceived by structure-based drug design to lock its bioactive conformation. <em>Bioorganic &amp; Medicinal Chemistry Letters</em>. 2019;29(9):1074–1078. <a href="https://doi.org/10.1016/j.bmcl.2019.03.001">DOI: 10.1016/j.bmcl.2019.03.001</a>.</li>
<li id="reference-100">Johnson TW, Richardson PF, Bailey S, et al. Discovery of (10R)-7-Amino-12-fluoro-2,10,16-trimethyl-15-oxo-10,15,16,17-tetrahydro-2H-8,4-(metheno)pyrazolo[4,3-h][2,5,11]-benzoxadiazacyclotetradecine-3-carbonitrile (PF-06463922), a Macrocyclic Inhibitor of Anaplastic Lymphoma Kinase (ALK) and c-ros Oncogene 1 (ROS1) with Preclinical Brain Exposure and Broad-Spectrum Potency against ALK-Resistant Mutations. <em>Journal of Medicinal Chemistry</em>. 2014;57(11):4720–4744. <a href="https://doi.org/10.1021/jm500261q">DOI: 10.1021/jm500261q</a>.</li>
<li id="reference-101">Xu C, Han Y, Xu S, et al. Design, synthesis and biological evaluation of new Axl kinase inhibitors containing 1,3,4-oxadiazole acetamide moiety as novel linker. <em>European Journal of Medicinal Chemistry</em>. 2020;186:111867. <a href="https://doi.org/10.1016/j.ejmech.2019.111867">DOI: 10.1016/j.ejmech.2019.111867</a>.</li>
<li id="reference-102">Zhao Z, Wu H, Wang L, et al. Exploration of Type II Binding Mode: A Privileged Approach for Kinase Inhibitor Focused Drug Discovery?. <em>ACS Chemical Biology</em>. 2014;9(6):1230–1241. <a href="https://doi.org/10.1021/cb500129t">DOI: 10.1021/cb500129t</a>.</li>
<li id="reference-103">Iwata H, Oki H, Okada K, et al. A Back-to-Front Fragment-Based Drug Design Search Strategy Targeting the DFG-Out Pocket of Protein Tyrosine Kinases. <em>ACS Medicinal Chemistry Letters</em>. 2012;3(4):342–346. <a href="https://doi.org/10.1021/ml3000403">DOI: 10.1021/ml3000403</a>.</li>
<li id="reference-104">Okaniwa M, Hirose M, Imada T, et al. Design and Synthesis of Novel DFG-Out RAF/Vascular Endothelial Growth Factor Receptor 2 (VEGFR2) Inhibitors. 1. Exploration of [5,6]-Fused Bicyclic Scaffolds. <em>Journal of Medicinal Chemistry</em>. 2012;55(7):3452–3478. <a href="https://doi.org/10.1021/jm300126x">DOI: 10.1021/jm300126x</a>.</li>
<li id="reference-105">Levinson NM, Boxer SG. A conserved water-mediated hydrogen bond network defines bosutinib's kinase selectivity. <em>Nature Chemical Biology</em>. 2014;10(2):127–132. <a href="https://doi.org/10.1038/nchembio.1404">DOI: 10.1038/nchembio.1404</a>.</li>
<li id="reference-106">Stachel SJ, Sanders JM, Henze DA, et al. Maximizing Diversity from a Kinase Screen: Identification of Novel and Selective pan-Trk Inhibitors for Chronic Pain. <em>Journal of Medicinal Chemistry</em>. 2014;57(13):5800–5816. <a href="https://doi.org/10.1021/jm5006429">DOI: 10.1021/jm5006429</a>.</li>
<li id="reference-107">Kohlmann A, Zhu X, Dalgarno D. Application of MM-GB/SA and WaterMap to SRC Kinase Inhibitor Potency Prediction. <em>ACS Medicinal Chemistry Letters</em>. 2012;3(2):94–99. <a href="https://doi.org/10.1021/ml200222u">DOI: 10.1021/ml200222u</a>.</li>
<li id="reference-108">Xing L, Rai B, Lunney EA. Scaffold mining of kinase hinge binders in crystal structure database. <em>Journal of Computer-Aided Molecular Design</em>. 2014;28(1):13–23. <a href="https://doi.org/10.1007/s10822-013-9700-4">DOI: 10.1007/s10822-013-9700-4</a>.</li>
<li id="reference-109">Zhan Z, Ji Y, Su H, et al. Discovery of 10H-Benzo[b]pyrido[2,3-e][1,4]oxazine AXL Inhibitors via Structure-Based Drug Design Targeting c-Met Kinase. <em>Journal of Medicinal Chemistry</em>. 2023;66(1):220–234. <a href="https://doi.org/10.1021/acs.jmedchem.2c00962">DOI: 10.1021/acs.jmedchem.2c00962</a>.</li>
<li id="reference-110">Zhou Y, Kang J, Lu X. Targeting Solvent-Front Mutations for Kinase Drug Discovery: From Structural Basis to Design Strategies. <em>Journal of Medicinal Chemistry</em>. 2024;67(17):14702–14722. <a href="https://doi.org/10.1021/acs.jmedchem.4c00361">DOI: 10.1021/acs.jmedchem.4c00361</a>.</li>
<li id="reference-111">Ranepura GA, Chowdhury SI, Rosenzweig EA, et al. Kinase inhibitors can change protonation or tautomeric state upon binding. <em>bioRxiv</em> [Preprint]. 2026. <a href="https://doi.org/10.64898/2026.07.27.741060">DOI: 10.64898/2026.07.27.741060</a>.</li>
<li id="reference-112">Crawford JJ, Lee W, Johnson AR, et al. Stereochemical Differences in Fluorocyclopropyl Amides Enable Tuning of Btk Inhibition and Off-Target Activity. <em>ACS Medicinal Chemistry Letters</em>. 2020;11(8):1588–1597. <a href="https://doi.org/10.1021/acsmedchemlett.0c00249">DOI: 10.1021/acsmedchemlett.0c00249</a>.</li>
<li id="reference-113">Zhang Q, Liu Y, Gao F, et al. Discovery of EGFR Selective 4,6-Disubstituted Pyrimidines from a Combinatorial Kinase-Directed Heterocycle Library. <em>Journal of the American Chemical Society</em>. 2006;128(7):2182–2183. <a href="https://doi.org/10.1021/ja0567485">DOI: 10.1021/ja0567485</a>.</li>
<li id="reference-114">Liu J, Guiadeen D, Krikorian A, et al. Discovery of 8-Amino-imidazo[1,5-a]pyrazines as Reversible BTK Inhibitors for the Treatment of Rheumatoid Arthritis. <em>ACS Medicinal Chemistry Letters</em>. 2016;7(2):198–203. <a href="https://doi.org/10.1021/acsmedchemlett.5b00463">DOI: 10.1021/acsmedchemlett.5b00463</a>.</li>
<li id="reference-115">Zhao B, Li Y, Xu P, et al. Discovery of Substituted 1H-Pyrazolo[3,4-b]pyridine Derivatives as Potent and Selective FGFR Kinase Inhibitors. <em>ACS Medicinal Chemistry Letters</em>. 2016;7(6):629–634. <a href="https://doi.org/10.1021/acsmedchemlett.6b00066">DOI: 10.1021/acsmedchemlett.6b00066</a>.</li>
<li id="reference-116">Wang T, Lamb ML, Block MH, et al. Discovery of Disubstituted Imidazo[4,5-b]pyridines and Purines as Potent TrkA Inhibitors. <em>ACS Medicinal Chemistry Letters</em>. 2012;3(9):705–709. <a href="https://doi.org/10.1021/ml300074j">DOI: 10.1021/ml300074j</a>.</li>
<li id="reference-117">Xu D, Sun D, Wang W, et al. Discovery of pyrrolo[2,3-d]pyrimidine derivatives as potent Axl inhibitors: Design, synthesis and biological evaluation. <em>European Journal of Medicinal Chemistry</em>. 2021;220:113497. <a href="https://doi.org/10.1016/j.ejmech.2021.113497">DOI: 10.1016/j.ejmech.2021.113497</a>.</li>
<li id="reference-118">Thomas M, Huang WS, Wen D, et al. Discovery of 5-(arenethynyl) hetero-monocyclic derivatives as potent inhibitors of BCR–ABL including the T315I gatekeeper mutant. <em>Bioorganic &amp; Medicinal Chemistry Letters</em>. 2011;21(12):3743–3748. <a href="https://doi.org/10.1016/j.bmcl.2011.04.060">DOI: 10.1016/j.bmcl.2011.04.060</a>.</li>
<li id="reference-119">Zhao H, Dong J, Lafleur K, et al. Discovery of a Novel Chemotype of Tyrosine Kinase Inhibitors by Fragment-Based Docking and Molecular Dynamics. <em>ACS Medicinal Chemistry Letters</em>. 2012;3(10):834–838. <a href="https://doi.org/10.1021/ml3001984">DOI: 10.1021/ml3001984</a>.</li>
<li id="reference-120">Wu S, Liao M, Li M, et al. Structure-based discovery of potent inhibitors of Axl: design, synthesis, and biological evaluation. <em>RSC Medicinal Chemistry</em>. 2022;13(10):1246–1264. <a href="https://doi.org/10.1039/d2md00153e">DOI: 10.1039/d2md00153e</a>.</li>
<li id="reference-121">Tsang JE, Urner LM, Kim G, et al. Development of a Potent Brain-Penetrant EGFR Tyrosine Kinase Inhibitor against Malignant Brain Tumors. <em>ACS Medicinal Chemistry Letters</em>. 2020;11(10):1799–1809. <a href="https://doi.org/10.1021/acsmedchemlett.9b00599">DOI: 10.1021/acsmedchemlett.9b00599</a>.</li>
<li id="reference-122">Saha D, Kharbanda A, Yan W, et al. The Exploration of Chirality for Improved Druggability within the Human Kinome. <em>Journal of Medicinal Chemistry</em>. 2020;63(2):441–469. <a href="https://doi.org/10.1021/acs.jmedchem.9b00640">DOI: 10.1021/acs.jmedchem.9b00640</a>.</li>
<li id="reference-123">Elkamhawy A, Ali EMH, Lee K. New horizons in drug discovery of lymphocyte-specific protein tyrosine kinase (Lck) inhibitors: a decade review (2011–2021) focussing on structure–activity relationship (SAR) and docking insights. <em>Journal of Enzyme Inhibition and Medicinal Chemistry</em>. 2021;36(1):1572–1600. <a href="https://doi.org/10.1080/14756366.2021.1937143">DOI: 10.1080/14756366.2021.1937143</a>.</li>
<li id="reference-124">A M Subbaiah M, Surendran S, Saini G, et al. From Flat to 3D: Replacing Phenyl Rings with Saturated Bridged Bicyclic Mimetics to Mitigate Bioactivation and Optimize ADME Properties and Oral Bioavailability in Reverse Amide Orientation. <em>Journal of Medicinal Chemistry</em>. 2026;69(7):8215–8236. <a href="https://doi.org/10.1021/acs.jmedchem.5c03656">DOI: 10.1021/acs.jmedchem.5c03656</a>.</li>
<li id="reference-125">Venkanna A, Subedi L, Teli MK, et al. Positioning of an unprecedented spiro[5.5]undeca ring system into kinase inhibitor space. <em>Scientific Reports</em>. 2020;10(1):21265. <a href="https://doi.org/10.1038/s41598-020-78158-9">DOI: 10.1038/s41598-020-78158-9</a>.</li>
<li id="reference-126">Mulliri K, Meier K, Feuchter JD, et al. Diversifying the triquinazine scaffold of a Janus kinase inhibitor. <em>RSC Medicinal Chemistry</em>. 2026;17(1):310–316. <a href="https://doi.org/10.1039/d5md00921a">DOI: 10.1039/d5md00921a</a>.</li>
<li id="reference-127">Zhou Y, Xiang S, Yang F, et al. Targeting Gatekeeper Mutations for Kinase Drug Discovery. <em>Journal of Medicinal Chemistry</em>. 2022;65(23):15540–15558. <a href="https://doi.org/10.1021/acs.jmedchem.2c01361">DOI: 10.1021/acs.jmedchem.2c01361</a>.</li>
<li id="reference-128">Shvartsbart A, Roach JJ, Witten MR, et al. Discovery of Potent and Selective Inhibitors of Wild-Type and Gatekeeper Mutant Fibroblast Growth Factor Receptor (FGFR) 2/3. <em>Journal of Medicinal Chemistry</em>. 2022;65(22):15433–15442. <a href="https://doi.org/10.1021/acs.jmedchem.2c01366">DOI: 10.1021/acs.jmedchem.2c01366</a>.</li>
<li id="reference-129">Lou Y, Sweeney ZK, Kuglstatter A, et al. Finding the perfect spot for fluorine: Improving potency up to 40-fold during a rational fluorine scan of a Bruton’s Tyrosine Kinase (BTK) inhibitor scaffold. <em>Bioorganic &amp; Medicinal Chemistry Letters</em>. 2015;25(2):367–371. <a href="https://doi.org/10.1016/j.bmcl.2014.11.030">DOI: 10.1016/j.bmcl.2014.11.030</a>.</li>
<li id="reference-130">Liu X, Kung A, Malinoski B, et al. Development of Alkyne-Containing Pyrazolopyrimidines To Overcome Drug Resistance of Bcr-Abl Kinase. <em>Journal of Medicinal Chemistry</em>. 2015;58(23):9228–9237. <a href="https://doi.org/10.1021/acs.jmedchem.5b01125">DOI: 10.1021/acs.jmedchem.5b01125</a>.</li>
<li id="reference-131">Natesan S, Subramaniam R, Bergeron C, et al. Binding Affinity Prediction for Ligands and Receptors Forming Tautomers and Ionization Species: Inhibition of Mitogen-Activated Protein Kinase-Activated Protein Kinase 2 (MK2). <em>Journal of Medicinal Chemistry</em>. 2012;55(5):2035–2047. <a href="https://doi.org/10.1021/jm201217q">DOI: 10.1021/jm201217q</a>.</li>
<li id="reference-132">Zhang W, Zhang D, Stashko MA, et al. Pseudo-Cyclization through Intramolecular Hydrogen Bond Enables Discovery of Pyridine Substituted Pyrimidines as New Mer Kinase Inhibitors. <em>Journal of Medicinal Chemistry</em>. 2013;56(23):9683–9692. <a href="https://doi.org/10.1021/jm401387j">DOI: 10.1021/jm401387j</a>.</li>
<li id="reference-133">Lei H, Jia F, Cao M, et al. An exploration of solvent-front region high affinity moiety leading to novel potent ALK &amp; ROS1 dual inhibitors with mutant-combating effects. <em>Bioorganic &amp; Medicinal Chemistry</em>. 2019;27(20):115051. <a href="https://doi.org/10.1016/j.bmc.2019.115051">DOI: 10.1016/j.bmc.2019.115051</a>.</li>
<li id="reference-134">Yu Y, Jang M, Miyashiro J, et al. Discovery of A-910, a Highly Potent and Orally Bioavailable Dual MerTK/Axl-Selective Tyrosine Kinase Inhibitor. <em>Journal of Medicinal Chemistry</em>. 2024;67(19):17000–17032. <a href="https://doi.org/10.1021/acs.jmedchem.4c01450">DOI: 10.1021/acs.jmedchem.4c01450</a>.</li>
<li id="reference-135">Pulz R, Angst D, Dawson J, et al. Design of Potent and Selective Covalent Inhibitors of Bruton’s Tyrosine Kinase Targeting an Inactive Conformation. <em>ACS Medicinal Chemistry Letters</em>. 2019;10(10):1467–1472. <a href="https://doi.org/10.1021/acsmedchemlett.9b00317">DOI: 10.1021/acsmedchemlett.9b00317</a>.</li>
<li id="reference-136">Zhou W, Hur W, McDermott U, et al. A Structure-Guided Approach to Creating Covalent FGFR Inhibitors. <em>Chemistry &amp; Biology</em>. 2010;17(3):285–295. <a href="https://doi.org/10.1016/j.chembiol.2010.02.007">DOI: 10.1016/j.chembiol.2010.02.007</a>.</li>
<li id="reference-137">Dossetter AG. A statistical analysis of in vitro human microsomal metabolic stability of small phenyl group substituents, leading to improved design sets for parallel SAR exploration of a chemical series. <em>Bioorganic &amp; Medicinal Chemistry</em>. 2010;18(12):4405–4414. <a href="https://doi.org/10.1016/j.bmc.2010.04.077">DOI: 10.1016/j.bmc.2010.04.077</a>.</li>
<li id="reference-138">Dossetter AG. A matched molecular pair analysis of in vitro human microsomal metabolic stability measurements for methylene substitution or replacements – identification of those transforms more likely to have beneficial effects. <em>MedChemComm</em>. 2012;3(12):1518–1525. <a href="https://doi.org/10.1039/c2md20226c">DOI: 10.1039/c2md20226c</a>.</li>
<li id="reference-139">Lumley JA, Desai P, Wang J, et al. The Derivation of a Matched Molecular Pairs Based ADME/Tox Knowledge Base for Compound Optimization. <em>Journal of Chemical Information and Modeling</em>. 2020;60(10):4757–4771. <a href="https://doi.org/10.1021/acs.jcim.0c00583">DOI: 10.1021/acs.jcim.0c00583</a>.</li>
<li id="reference-140">Kramer C, Ting A, Zheng H, et al. Learning Medicinal Chemistry Absorption, Distribution, Metabolism, Excretion, and Toxicity (ADMET) Rules from Cross-Company Matched Molecular Pairs Analysis (MMPA). <em>Journal of Medicinal Chemistry</em>. 2018;61(8):3277–3292. <a href="https://doi.org/10.1021/acs.jmedchem.7b00935">DOI: 10.1021/acs.jmedchem.7b00935</a>.</li>
<li id="reference-141">Dossetter AG, Douglas A, O'Donnell C. A matched molecular pair analysis of in vitro human microsomal metabolic stability measurements for heterocyclic replacements of di-substituted benzene containing compounds – identification of those isosteres more likely to have beneficial effects. <em>MedChemComm</em>. 2012;3(9):1164–1169. <a href="https://doi.org/10.1039/c2md20155k">DOI: 10.1039/c2md20155k</a>.</li>
<li id="reference-142">Hill J, Crich D. The N,N,O-Trisubstituted Hydroxylamine Isostere and Its Influence on Lipophilicity and Related Parameters. <em>ACS Medicinal Chemistry Letters</em>. 2022;13(5):799–806. <a href="https://doi.org/10.1021/acsmedchemlett.1c00713">DOI: 10.1021/acsmedchemlett.1c00713</a>.</li>
<li id="reference-143">Nguyen ST, Kwasny SM, Ding X, et al. Structure–activity relationships of a novel pyranopyridine series of Gram-negative bacterial efflux pump inhibitors. <em>Bioorganic &amp; Medicinal Chemistry</em>. 2015;23(9):2024–2034. <a href="https://doi.org/10.1016/j.bmc.2015.03.016">DOI: 10.1016/j.bmc.2015.03.016</a>.</li>
<li id="reference-144">Barnes-Seeman D, Jain M, Bell L, et al. Metabolically Stable tert-Butyl Replacement. <em>ACS Medicinal Chemistry Letters</em>. 2013;4(6):514–516. <a href="https://doi.org/10.1021/ml400045j">DOI: 10.1021/ml400045j</a>.</li>
<li id="reference-145">Staveness D, Sodano TM, Li K, et al. Providing a New Aniline Bioisostere through the Photochemical Production of 1-Aminonorbornanes. <em>Chem</em>. 2019;5(1):215–226. <a href="https://doi.org/10.1016/j.chempr.2018.10.017">DOI: 10.1016/j.chempr.2018.10.017</a>.</li>
<li id="reference-146">He M, Rettie AE, Neal J, et al. Metabolism of sulfinpyrazone sulfide and sulfinpyrazone by human liver microsomes and cDNA-expressed cytochrome P450s. <em>Drug Metabolism and Disposition</em>. 2001;29(5):701–711. <a href="https://pubmed.ncbi.nlm.nih.gov/11302937/">PMID: 11302937</a>.</li>
<li id="reference-147">D’Erasmo MP, Sharma SK, Pribut N, et al. Building Metabolically Stable and Potent Anti-HIV Thioether-Lipid Analogues of Tenofovir Exalidex: A thorough Pharmacological Analysis. <em>Journal of Medicinal Chemistry</em>. 2024;67(20):18204–18220. <a href="https://doi.org/10.1021/acs.jmedchem.4c01510">DOI: 10.1021/acs.jmedchem.4c01510</a>.</li>
<li id="reference-148">Lang M, Ganapathy US, Mann L, et al. Synthesis and in vitro Metabolic Stability of Sterically Shielded Antimycobacterial Phenylalanine Amides. <em>ChemMedChem</em>. 2024;19(6):e202300593. <a href="https://doi.org/10.1002/cmdc.202300593">DOI: 10.1002/cmdc.202300593</a>.</li>
<li id="reference-149">Padilha EC, Wang J, Kerns E, et al. Application of in vitro Drug Metabolism Studies in Chemical Structure Optimization for the Treatment of Fibrodysplasia Ossificans Progressiva (FOP). <em>Frontiers in Pharmacology</em>. 2019;10:234. <a href="https://doi.org/10.3389/fphar.2019.00234">DOI: 10.3389/fphar.2019.00234</a>.</li>
<li id="reference-150">Llona-Minguez S, Ghassemian A, Baranczewski P, et al. Structure–metabolism-relationships in the microsomal clearance of piperazin-1-ylpyridazines. <em>MedChemComm</em>. 2017;8(7):1553–1560. <a href="https://doi.org/10.1039/c7md00230k">DOI: 10.1039/c7md00230k</a>.</li>
<li id="reference-151">Landry ML, Trager R, Broccatelli F, et al. When Cofactors Aren’t X Factors: Functional Groups That Are Labile in Human Liver Microsomes in the Absence of NADPH. <em>ACS Medicinal Chemistry Letters</em>. 2022;13(4):727–733. <a href="https://doi.org/10.1021/acsmedchemlett.2c00071">DOI: 10.1021/acsmedchemlett.2c00071</a>.</li>
<li id="reference-152">Namjoshi OA, Wang ZJ, Rallapalli SK, et al. Search for α3β2/3γ2 subtype selective ligands that are stable on human liver microsomes. <em>Bioorganic &amp; Medicinal Chemistry</em>. 2013;21(1):93–101. <a href="https://doi.org/10.1016/j.bmc.2012.10.057">DOI: 10.1016/j.bmc.2012.10.057</a>.</li>
<li id="reference-153">Zimmermann SC, Rais R, Alt J, et al. Structure–Metabolism Relationships in the Glucuronidation of d-Amino Acid Oxidase Inhibitors. <em>ACS Medicinal Chemistry Letters</em>. 2014;5(11):1251–1253. <a href="https://doi.org/10.1021/ml500335z">DOI: 10.1021/ml500335z</a>.</li>
<li id="reference-154">Ohwada J, Ebiike H, Kawada H, et al. Discovery and biological activity of a novel class I PI3K inhibitor, CH5132799. <em>Bioorganic &amp; Medicinal Chemistry Letters</em>. 2011;21(6):1767–1772. <a href="https://doi.org/10.1016/j.bmcl.2011.01.065">DOI: 10.1016/j.bmcl.2011.01.065</a>.</li>
<li id="reference-155">Murugesan D, Mital A, Kaiser M, et al. Discovery and Structure–Activity Relationships of Pyrrolone Antimalarials. <em>Journal of Medicinal Chemistry</em>. 2013;56(7):2975–2990. <a href="https://doi.org/10.1021/jm400009c">DOI: 10.1021/jm400009c</a>.</li>
<li id="reference-156">A M Subbaiah M, Surendran S, Saini G, et al. From Flat to 3D: Replacing Phenyl Rings with Saturated Bridged Bicyclic Mimetics to Mitigate Bioactivation and Optimize ADME Properties and Oral Bioavailability in Reverse Amide Orientation. <em>Journal of Medicinal Chemistry</em>. 2026;69(7):8215–8236. <a href="https://doi.org/10.1021/acs.jmedchem.5c03656">DOI: 10.1021/acs.jmedchem.5c03656</a>.</li>
<li id="reference-157">Hewlett E, Toma M, Sullivan-Reed K, et al. Novel allosteric PARP1 inhibitors for the treatment of BRCA-deficient leukemia. <em>Medicinal Chemistry Research</em>. 2020;29(6):962–978. <a href="https://doi.org/10.1007/s00044-020-02537-0">DOI: 10.1007/s00044-020-02537-0</a>.</li>
<li id="reference-158">Ulenberg S, Belka M, Król M, et al. Prediction of Overall In Vitro Microsomal Stability of Drug Candidates Based on Molecular Modeling and Support Vector Machines. Case Study of Novel Arylpiperazines Derivatives. <em>PLOS ONE</em>. 2015;10(3):e0122772. <a href="https://doi.org/10.1371/journal.pone.0122772">DOI: 10.1371/journal.pone.0122772</a>.</li>
<li id="reference-159">Gioé-Gallo C, Ortigueira S, Prieto-Díaz R, et al. Conformational Restriction of Designer Drugs Reveals Subtype-Selective and Biased CB2 Agonists with Neuroprotective Effects. <em>Journal of Medicinal Chemistry</em>. 2025;68(16):17103–17129. <a href="https://doi.org/10.1021/acs.jmedchem.5c00604">DOI: 10.1021/acs.jmedchem.5c00604</a>.</li>
<li id="reference-160">Gan X, Wilson MW, Beyett TS, et al. Synthesis of deuterium‐labelled amlexanox and its metabolic stability against mouse, rat, and human microsomes. <em>Journal of Labelled Compounds and Radiopharmaceuticals</em>. 2019;62(5):202–208. <a href="https://doi.org/10.1002/jlcr.3716">DOI: 10.1002/jlcr.3716</a>.</li>
<li id="reference-161">Jiang J, Pang X, Dai X, et al. Effect of N-methyl deuteration on metabolism and pharmacokinetics of enzalutamide. <em>Drug Design, Development and Therapy</em>. 2016;Volume 10:2181–2191. <a href="https://doi.org/10.2147/dddt.s111352">DOI: 10.2147/dddt.s111352</a>.</li>
<li id="reference-162">Greenwood NS, Boyer ZW, Ellman JA, et al. Sulfilimines from a Medicinal Chemist’s Perspective: Physicochemical and in Vitro Parameters Relevant for Drug Discovery. <em>Journal of Medicinal Chemistry</em>. 2025;68(4):4079–4100. <a href="https://doi.org/10.1021/acs.jmedchem.4c02714">DOI: 10.1021/acs.jmedchem.4c02714</a>.</li>
<li id="reference-163">Jin X, Wang S, Zhao L, et al. Development of fluorine-substituted NH2-biphenyl-diarylpyrimidines as highly potent non-nucleoside reverse transcriptase inhibitors: Boosting the safety and metabolic stability. <em>Acta Pharmaceutica Sinica B</em>. 2023;13(3):1192–1203. <a href="https://doi.org/10.1016/j.apsb.2022.08.017">DOI: 10.1016/j.apsb.2022.08.017</a>.</li>
<li id="reference-164">Hamaguchi W, Masuda N, Samizu K, et al. Synthesis and in Vivo Evaluation of Novel Quinoline Derivatives as Phosphodiesterase 10A Inhibitors. <em>Chemical and Pharmaceutical Bulletin</em>. 2014;62(12):1200–1213. <a href="https://doi.org/10.1248/cpb.c14-00509">DOI: 10.1248/cpb.c14-00509</a>.</li>
<li id="reference-165">Denisenko A, Garbuz P, Voloshchuk NM, et al. 2-Oxabicyclo[2.1.1]hexanes as saturated bioisosteres of the ortho-substituted phenyl ring. <em>Nature Chemistry</em>. 2023;15(8):1155–1163. <a href="https://doi.org/10.1038/s41557-023-01222-0">DOI: 10.1038/s41557-023-01222-0</a>.</li>
<li id="reference-166">Wang Y, Lee W, Chen YC, et al. Turning the Other Cheek: Influence of the cis-Tetrafluorocyclohexyl Motif on Physicochemical and Metabolic Properties. <em>ACS Medicinal Chemistry Letters</em>. 2022;13(9):1517–1523. <a href="https://doi.org/10.1021/acsmedchemlett.2c00312">DOI: 10.1021/acsmedchemlett.2c00312</a>.</li>
<li id="reference-167">Melnykov KP, Nazar K, Smyrnov O, et al. Mono‐ and Difluorinated Saturated Heterocyclic Amines for Drug Discovery: Systematic Study of Their Physicochemical Properties. <em>Chemistry – A European Journal</em>. 2023;29(47):e202301383. <a href="https://doi.org/10.1002/chem.202301383">DOI: 10.1002/chem.202301383</a>.</li>
<li id="reference-168">Arutyunova E, Belovodskiy A, Chen P, et al. The Effect of Deuteration and Homologation of the Lactam Ring of Nirmatrelvir on Its Biochemical Properties and Oxidative Metabolism. <em>ACS Bio &amp; Med Chem Au</em>. 2023;3(6):528–541. <a href="https://doi.org/10.1021/acsbiomedchemau.3c00039">DOI: 10.1021/acsbiomedchemau.3c00039</a>.</li>
<li id="reference-169">Awalt JK, Su W, Nguyen W, et al. Exploration and characterization of the antimalarial activity of cyclopropyl carboxamides that target the mitochondrial protein, cytochrome b. <em>European Journal of Medicinal Chemistry</em>. 2024;280:116921. <a href="https://doi.org/10.1016/j.ejmech.2024.116921">DOI: 10.1016/j.ejmech.2024.116921</a>.</li>
<li id="reference-170">McGillan P, Berry NG, Nixon GL, et al. Development of Pyrazolopyrimidine Anti-Wolbachia Agents for the Treatment of Filariasis. <em>ACS Medicinal Chemistry Letters</em>. 2021;12(9):1421–1426. <a href="https://doi.org/10.1021/acsmedchemlett.1c00216">DOI: 10.1021/acsmedchemlett.1c00216</a>.</li>
<li id="reference-171">Baker JA, Altman MD, Martin IJ. Interpretation of in Vitro Metabolic Stability Studies for Racemic Mixtures. <em>ACS Medicinal Chemistry Letters</em>. 2018;9(8):843–847. <a href="https://doi.org/10.1021/acsmedchemlett.8b00259">DOI: 10.1021/acsmedchemlett.8b00259</a>.</li>
<li id="reference-172">Unresolved reference. The retained research record describes a primary isoxazole chiral-amide antimalarial series, but does not provide an identifiable title, author list, publication year, journal, pagination, DOI, PMID, or PMCID. Bibliographic identity remains unverified.</li>
<li id="reference-173">Aprile S, Del Grosso E, Tron GC, et al. In Vitro Metabolism Study of Combretastatin A-4 in Rat and Human Liver Microsomes. <em>Drug Metabolism and Disposition</em>. 2007;35(12):2252–2261. <a href="https://doi.org/10.1124/dmd.107.016998">DOI: 10.1124/dmd.107.016998</a>.</li>
<li id="reference-174">Sorrentino JP, Ambler BR, Altman RA. Late-Stage Conversion of a Metabolically Labile Aryl Methyl Ether-Containing Natural Product to Fluoroalkyl Analogues. <em>The Journal of Organic Chemistry</em>. 2020;85(8):5416–5427. <a href="https://doi.org/10.1021/acs.joc.0c00125">DOI: 10.1021/acs.joc.0c00125</a>.</li>
<li id="reference-175">Cho-Schultz S, Patten MJ, Huang B, et al. Solution-Phase Parallel Synthesis of Hsp90 Inhibitors. <em>Journal of Combinatorial Chemistry</em>. 2009;11(5):860–874. <a href="https://doi.org/10.1021/cc900056d">DOI: 10.1021/cc900056d</a>.</li>
<li id="reference-176">Henry S, Anand JP, Twarozynski JJ, et al. Aromatic–Amine Pendants Produce Highly Potent and Efficacious Mixed Efficacy μ-Opioid Receptor (MOR)/δ-Opioid Receptor (DOR) Peptidomimetics with Enhanced Metabolic Stability. <em>Journal of Medicinal Chemistry</em>. 2020;63(4):1671–1683. <a href="https://doi.org/10.1021/acs.jmedchem.9b01818">DOI: 10.1021/acs.jmedchem.9b01818</a>.</li>
<li id="reference-177">Julian LD, Wang Z, Bostick T, et al. Discovery of Novel, Potent Benzamide Inhibitors of 11β-Hydroxysteroid Dehydrogenase Type 1 (11β-HSD1) Exhibiting Oral Activity in an Enzyme Inhibition ex Vivo Model. <em>Journal of Medicinal Chemistry</em>. 2008;51(13):3953–3960. <a href="https://doi.org/10.1021/jm800310g">DOI: 10.1021/jm800310g</a>.</li>
<li id="reference-178">Kirichok AA, Tkachuk H, Kozyriev Y, et al. 1‐Azaspiro[3.3]heptane as a Bioisostere of Piperidine. <em>Angewandte Chemie International Edition</em>. 2023;62(51):e202311583. <a href="https://doi.org/10.1002/anie.202311583">DOI: 10.1002/anie.202311583</a>.</li>
<li id="reference-179">Taft BR, Yokokawa F, Kirrane T, et al. Discovery and Preclinical Pharmacology of INE963, a Potent and Fast-Acting Blood-Stage Antimalarial with a High Barrier to Resistance and Potential for Single-Dose Cures in Uncomplicated Malaria. <em>Journal of Medicinal Chemistry</em>. 2022;65(5):3798–3813. <a href="https://doi.org/10.1021/acs.jmedchem.1c01995">DOI: 10.1021/acs.jmedchem.1c01995</a>.</li>
<li id="reference-180">Aprile S, Riva B, Bhela IP, et al. 1,2,4-Oxadiazole-Bearing Pyrazoles as Metabolically Stable Modulators of Store-Operated Calcium Entry. <em>ACS Medicinal Chemistry Letters</em>. 2021;12(4):640–646. <a href="https://doi.org/10.1021/acsmedchemlett.1c00034">DOI: 10.1021/acsmedchemlett.1c00034</a>.</li>
<li id="reference-181">Ong HW, Yang X, Smith JL, et al. More than an Amide Bioisostere: Discovery of 1,2,4-Triazole-containing Pyrazolo[1,5-a]pyrimidine Host CSNK2 Inhibitors for Combatting β-Coronavirus Replication. <em>Journal of Medicinal Chemistry</em>. 2024;67(14):12261–12313. <a href="https://doi.org/10.1021/acs.jmedchem.4c00962">DOI: 10.1021/acs.jmedchem.4c00962</a>.</li>
<li id="reference-182">Elsheikh A, Bist G, Kim S, et al. Design, Synthesis, and Pharmacological Evaluation of Metabolically Stable Apelin Receptor Antagonists with Improved In Vivo Exposure and Efficacy in Ovarian Cancer. <em>Journal of Medicinal Chemistry</em>. 2026;69(3):3404–3423. <a href="https://doi.org/10.1021/acs.jmedchem.5c03424">DOI: 10.1021/acs.jmedchem.5c03424</a>.</li>
<li id="reference-183">Hainzl D, Cole LM, Casida JE. Mechanisms for Selective Toxicity of Fipronil Insecticide and Its Sulfone Metabolite and Desulfinyl Photoproduct. <em>Chemical Research in Toxicology</em>. 1998;11(12):1529–1535. <a href="https://doi.org/10.1021/tx980157t">DOI: 10.1021/tx980157t</a>.</li>
<li id="reference-184">Stepan AF, Tran TP, Helal CJ, et al. Late-Stage Microsomal Oxidation Reduces Drug–Drug Interaction and Identifies Phosphodiesterase 2A Inhibitor PF-06815189. <em>ACS Medicinal Chemistry Letters</em>. 2018;9(2):68–72. <a href="https://doi.org/10.1021/acsmedchemlett.7b00343">DOI: 10.1021/acsmedchemlett.7b00343</a>.</li>
<li id="reference-185">Guedes JDS, Carneiro TR, Pinheiro PDSM, et al. Methyl Effect on the Metabolism, Chemical Stability, and Permeability Profile of Bioactive N‑Sulfonylhydrazones. <em>ACS Omega</em>. 2022;7(43):38752–38765. <a href="https://doi.org/10.1021/acsomega.2c04368">DOI: 10.1021/acsomega.2c04368</a>.</li>
<li id="reference-186">Barraza SJ, Denmark SE. Synthesis, Reactivity, Functionalization, and ADMET Properties of Silicon-Containing Nitrogen Heterocycles. <em>Journal of the American Chemical Society</em>. 2018;140(21):6668–6684. <a href="https://doi.org/10.1021/jacs.8b03187">DOI: 10.1021/jacs.8b03187</a>.</li>
<li id="reference-187">Goodwin JT, Conradi RA, Ho NFH, et al. Physicochemical Determinants of Passive Membrane Permeability: Role of Solute Hydrogen-Bonding Potential and Volume. <em>Journal of Medicinal Chemistry</em>. 2001;44(22):3721–3729. <a href="https://doi.org/10.1021/jm010253i">DOI: 10.1021/jm010253i</a>.</li>
<li id="reference-188">Ritchie TJ, Macdonald SJF, Pickett SD. Insights into the impact of N-and O-methylation on aqueous solubility and lipophilicity using matched molecular pair analysis. <em>MedChemComm</em>. 2015;6(10):1787–1797. <a href="https://doi.org/10.1039/c5md00309a">DOI: 10.1039/c5md00309a</a>.</li>
<li id="reference-189">Wang D, Jin J, Shi G, et al. ADMET evaluation in drug discovery: 21. Application and industrial validation of machine learning algorithms for Caco-2 permeability prediction. <em>Journal of Cheminformatics</em>. 2025;17(1):3. <a href="https://doi.org/10.1186/s13321-025-00947-z">DOI: 10.1186/s13321-025-00947-z</a>.</li>
<li id="reference-190">Ecker AK, Levorse DA, Victor DA, et al. Bioisostere Effects on the EPSA of Common Permeability-Limiting Groups. <em>ACS Medicinal Chemistry Letters</em>. 2022;13(6):964–971. <a href="https://doi.org/10.1021/acsmedchemlett.2c00114">DOI: 10.1021/acsmedchemlett.2c00114</a>.</li>
<li id="reference-191">Goetz GH, Shalaeva M, Caron G, et al. Relationship between Passive Permeability and Molecular Polarity Using Block Relevance Analysis. <em>Molecular Pharmaceutics</em>. 2017;14(2):386–393. <a href="https://doi.org/10.1021/acs.molpharmaceut.6b00724">DOI: 10.1021/acs.molpharmaceut.6b00724</a>.</li>
<li id="reference-192">Morgenthaler M, Schweizer E, Hoffmann‐Röder A, et al. Predicting and Tuning Physicochemical Properties in Lead Optimization: Amine Basicities. <em>ChemMedChem</em>. 2007;2(8):1100–1115. <a href="https://doi.org/10.1002/cmdc.200700059">DOI: 10.1002/cmdc.200700059</a>.</li>
<li id="reference-193">Gleeson MP. Generation of a Set of Simple, Interpretable ADMET Rules of Thumb. <em>Journal of Medicinal Chemistry</em>. 2008;51(4):817–834. <a href="https://doi.org/10.1021/jm701122q">DOI: 10.1021/jm701122q</a>.</li>
<li id="reference-194">Charifson PS, Walters WP. Acidic and Basic Drugs in Medicinal Chemistry: A Perspective. <em>Journal of Medicinal Chemistry</em>. 2014;57(23):9701–9717. <a href="https://doi.org/10.1021/jm501000a">DOI: 10.1021/jm501000a</a>.</li>
<li id="reference-195">Alle T, Joyasawal S, Oukoloff K, et al. Structure-property relationships of fluorinated carboxylic acid bioisosteres. <em>Bioorganic &amp; Medicinal Chemistry Letters</em>. 2023;91:129363. <a href="https://doi.org/10.1016/j.bmcl.2023.129363">DOI: 10.1016/j.bmcl.2023.129363</a>.</li>
<li id="reference-196">Labby KJ, Xue F, Kraus JM, et al. Intramolecular hydrogen bonding: A potential strategy for more bioavailable inhibitors of neuronal nitric oxide synthase. <em>Bioorganic &amp; Medicinal Chemistry</em>. 2012;20(7):2435–2443. <a href="https://doi.org/10.1016/j.bmc.2012.01.037">DOI: 10.1016/j.bmc.2012.01.037</a>.</li>
<li id="reference-197">Tyagi M, Poongavanam V, Zich S, et al. What Is in a Structure? Cell Permeability and Solubility of Series of Macrocycles and Linear Matched Pairs. <em>Journal of Medicinal Chemistry</em>. 2026;69(13):15702–15730. <a href="https://doi.org/10.1021/acs.jmedchem.6c00830">DOI: 10.1021/acs.jmedchem.6c00830</a>.</li>
<li id="reference-198">Camenisch G, Alsenz J, van de Waterbeemd H, et al. Estimation of permeability by passive diffusion through Caco-2 cell monolayers using the drugs' lipophilicity and molecular weight. <em>European Journal of Pharmaceutical Sciences</em>. 1998;6(4):313–319. <a href="https://doi.org/10.1016/s0928-0987%2897%2910019-7">DOI: 10.1016/s0928-0987(97)10019-7</a>.</li>
<li id="reference-199">Rzepiela AA, Viarengo-Baker LA, Tatarskii V, et al. Conformational Effects on the Passive Membrane Permeability of Synthetic Macrocycles. <em>Journal of Medicinal Chemistry</em>. 2022;65(15):10300–10317. <a href="https://doi.org/10.1021/acs.jmedchem.1c02090">DOI: 10.1021/acs.jmedchem.1c02090</a>.</li>
<li id="reference-200">Hill J, Jones RM, Crich D. Discovery of a Hydroxylamine-Based Brain-Penetrant EGFR Inhibitor for Metastatic Non-Small-Cell Lung Cancer. <em>Journal of Medicinal Chemistry</em>. 2023;66(22):15477–15492. <a href="https://doi.org/10.1021/acs.jmedchem.3c01669">DOI: 10.1021/acs.jmedchem.3c01669</a>.</li>
<li id="reference-201">Desai PV, Raub TJ, Blanco MJ. How hydrogen bonds impact P-glycoprotein transport and permeability. <em>Bioorganic &amp; Medicinal Chemistry Letters</em>. 2012;22(21):6540–6548. <a href="https://doi.org/10.1016/j.bmcl.2012.08.059">DOI: 10.1016/j.bmcl.2012.08.059</a>.</li>
<li id="reference-202">Ronchetti R, Moroni G, Carotti A, et al. Recent advances in urea-and thiourea-containing compounds: focus on innovative approaches in medicinal chemistry and organic synthesis. <em>RSC Medicinal Chemistry</em>. 2021;12(7):1046–1064. <a href="https://doi.org/10.1039/d1md00058f">DOI: 10.1039/d1md00058f</a>.</li>
<li id="reference-203">Saphier S, Katalan S, Yacov G, et al. Placing CF2 in the Center: Major Physicochemical Changes Upon a Minor Structural Alteration in Gem‐Difunctional Compounds. <em>Chemistry – A European Journal</em>. 2023;29(7):e202202939. <a href="https://doi.org/10.1002/chem.202202939">DOI: 10.1002/chem.202202939</a>.</li>
<li id="reference-204">Md Arshad AS, Singh R, Wiemer AJ. Turning the Sulfur Dial: Strategic Oxidation-State Manipulation in Modern Drug Discovery. <em>Journal of Medicinal Chemistry</em>. 2026;69(15):17697–17713. <a href="https://doi.org/10.1021/acs.jmedchem.6c01226">DOI: 10.1021/acs.jmedchem.6c01226</a>.</li>
<li id="reference-205">Kulén M, Núñez-Otero C, Cairns AG, et al. Methyl sulfonamide substituents improve the pharmacokinetic properties of bicyclic 2-pyridone based Chlamydia trachomatis inhibitors. <em>MedChemComm</em>. 2019;10(11):1966–1987. <a href="https://doi.org/10.1039/c9md00405j">DOI: 10.1039/c9md00405j</a>.</li>
<li id="reference-206">Dunkern T, Chavan S, Bankar D, et al. Design, synthesis and biological evaluation of novel inosine 5′-monophosphate dehydrogenase (IMPDH) inhibitors. <em>Journal of Enzyme Inhibition and Medicinal Chemistry</em>. 2014;29(3):408–419. <a href="https://doi.org/10.3109/14756366.2013.793184">DOI: 10.3109/14756366.2013.793184</a>.</li>
<li id="reference-207">Avdeef A, Artursson P, Neuhoff S, et al. Caco-2 permeability of weakly basic drugs predicted with the Double-Sink PAMPA method. <em>European Journal of Pharmaceutical Sciences</em>. 2005;24(4):333–349. <a href="https://doi.org/10.1016/j.ejps.2004.11.011">DOI: 10.1016/j.ejps.2004.11.011</a>.</li>
<li id="reference-208">Shah P, Westwell AD. The role of fluorine in medicinal chemistry. <em>Journal of Enzyme Inhibition and Medicinal Chemistry</em>. 2007;22(5):527–540. <a href="https://doi.org/10.1080/14756360701425014">DOI: 10.1080/14756360701425014</a>.</li>
<li id="reference-209">Melnykov KP, Tavlui O, Skreminskiy A, et al. Impact of Fluoroalkyl Substituents on the Physicochemical Properties of Saturated Heterocyclic Amines. <em>Chemistry – A European Journal</em>. 2022;28(55):e202201601. <a href="https://doi.org/10.1002/chem.202201601">DOI: 10.1002/chem.202201601</a>.</li>
<li id="reference-210">Giordanetto F, Tyrchan C, Ulander J. Intramolecular Hydrogen Bond Expectations in Medicinal Chemistry. <em>ACS Medicinal Chemistry Letters</em>. 2017;8(2):139–142. <a href="https://doi.org/10.1021/acsmedchemlett.7b00002">DOI: 10.1021/acsmedchemlett.7b00002</a>.</li>
<li id="reference-211">Zafrani Y, Parvari G, Amir D, et al. Modulation of the H-Bond Basicity of Functional Groups by α-Fluorine-Containing Functions and its Implications for Lipophilicity and Bioisosterism. <em>Journal of Medicinal Chemistry</em>. 2021;64(8):4516–4531. <a href="https://doi.org/10.1021/acs.jmedchem.0c01868">DOI: 10.1021/acs.jmedchem.0c01868</a>.</li>
<li id="reference-212">Degorce SL, Bodnarchuk MS, Cumming IA, et al. Lowering Lipophilicity by Adding Carbon: One-Carbon Bridges of Morpholines and Piperazines. <em>Journal of Medicinal Chemistry</em>. 2018;61(19):8934–8943. <a href="https://doi.org/10.1021/acs.jmedchem.8b01148">DOI: 10.1021/acs.jmedchem.8b01148</a>.</li>
<li id="reference-213">Xue CB, Wang A, Han Q, et al. Discovery of INCB8761/PF-4136309, a Potent, Selective, and Orally Bioavailable CCR2 Antagonist. <em>ACS Medicinal Chemistry Letters</em>. 2011;2(12):913–918. <a href="https://doi.org/10.1021/ml200199c">DOI: 10.1021/ml200199c</a>.</li>
<li id="reference-214">Meanwell NA. The pyridazine heterocycle in molecular recognition and drug discovery. <em>Medicinal Chemistry Research</em>. 2023;32(9):1853–1921. <a href="https://doi.org/10.1007/s00044-023-03035-9">DOI: 10.1007/s00044-023-03035-9</a>.</li>
<li id="reference-215">Schiesser S, Chepliaka H, Kollback J, et al. N‑Trifluoromethyl Amines and Azoles: An Underexplored Functional Group in the Medicinal Chemist’s Toolbox. <em>Journal of Medicinal Chemistry</em>. 2020;63(21):13076–13089. <a href="https://doi.org/10.1021/acs.jmedchem.0c01457">DOI: 10.1021/acs.jmedchem.0c01457</a>.</li>
</ol>
