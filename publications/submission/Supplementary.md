# Online Resource 3 Supplementary analyses

MiCucumber — in silico design and evaluation of mitochondrial primers for sea cucumber eDNA metabarcoding

Fei Xia

Correspondence: Fei Xia, Department of Integrated Bioscience, Graduate School of Frontier Sciences, The University of Tokyo, Kashiwa 277-8561, Chiba, Japan, xf@g.ecc.u-tokyo.ac.jp

## Interpreting the catalogue

Online Resource 1 lists the 29 baseline pairs and historical panel counts. Online Resource 2 lists 66 named oligonucleotide records representing 61 distinct sequence strings. These include 58 entries for the pairs, three lineage supplements and five SD5 entries, two of which repeat the SD pair. SD refers only to that pair. The earlier combination of SD and the Dendrochirotida reverse supplement is retained as a historical control. The 16S LD assay includes F-Elasipodida. F-Synallactida remains a separate alternative.

## Reference coverage and additional accessions

**Table S1.** Counts for exact, ≤1 and ≤2 mismatches per primer. The common panel requires all binding regions, including the longest SD5 reverse footprint. The additional 31 records are scored separately.

| Assay | Forward site | Reverse site | Full (174) | Common (166) | Extra (31) |
|---| ---: | ---: | ---: | ---: | ---: |
| 16S S | 954–977 | 1156–1179 | 5/26/110 | 5/26/109 | 0/1/8 |
| 16S SD | 954–977 | 1156–1179 | 0/24/130 | 0/24/127 | 0/4/21 |
| 16S SD5 | 954–977 | 1156–1182 | 5/84/158 | 5/84/155 | 0/9/23 |
| 16S LD | 868–891 | 1152–1169 | 29/66/99 | 29/64/92 | 2/5/16 |
| hol.11 | 960–977 | 1209–1226 | 122/161/163 | 122/161/163 | 20/27/28 |
| Holo3 | 964–983 | 1151–1168 | 150/172/174 | 144/164/166 | 24/30/31 |

Coordinates are one-based positions in the ungapped 16S sequence of AB525437.1. SD5 reverse sites end at 1178 (R14), 1179 (R0) or 1182 (R83). The full panel lacked complete hol.11 sites for seven Elasipodida and one Synallactida representative. The excluded accessions were KM048323.1, MZ563445.1, MZ563446.1, MZ563447.1, MZ563448.1, MZ563451.1, MZ563452.1 and MZ563456.1.

The 31 additional 16S records represent one accession per species. The project removed previously used accession stems, exact sequence duplicates in either orientation and contained fragments spanning at least 85% of the longer sequence. Species already represented in the design set can recur. Short records lacking a complete site can count as non-retrievals. We examined these records during candidate selection, so this comparison does not provide independent validation.

## Sensitivity to reference length

**Table S2.** MIDORI2 16S matches among the longest sequences per species label after restricting the set to records of at least 1,200 bp. Cells show target / non-target label counts. There were 50 target and 33,551 non-target labels. The length filter reduces the contribution of short fragments but does not verify the location of either binding site.

| Assay | Exact | ≤1 mismatch | ≤2 mismatches |
|---| ---: | ---: | ---: |
| 16S SD | 0 / 0 | 7 / 0 | 37 / 1 |
| 16S SD5 | 1 / 0 | 19 / 0 | 44 / 1 |
| 16S LD | 6 / 0 | 15 / 0 | 19 / 3 |
| hol.11 | 33 / 0 | 46 / 240 | 48 / 20,808 |
| Holo3 | 39 / 95 | 48 / 2,088 | 50 / 16,045 |

## Taxonomic resolution of reference inserts

**Table S3.** Distinct inserts assigned to one taxon / evaluable distinct inserts at ≤2 mismatches per primer. Sharing counts species sharing at least one insert / species represented. “Shared” restricts the five 16S assays to the same 455 accessions. “One ID” excludes COI labels with more than one valid AphiaID.

| Set | Assay | Records | Species | Genus | Family | Sharing |
|---| ---: | ---: | ---: | ---: | ---: | ---: |
| All | 16S SD | 1,255 | 417/427 | 424/427 | 427/427 | 19/134 |
| All | 16S SD5 | 1,351 | 480/490 | 487/490 | 490/490 | 19/158 |
| All | 16S LD | 564 | 338/346 | 345/346 | 346/346 | 15/99 |
| All | hol.11 | 1,351 | 516/525 | 522/525 | 525/525 | 18/164 |
| All | Holo3 | 1,398 | 507/518 | 515/518 | 518/518 | 21/174 |
| All | COI LD | 2,614 | 666/683 | 681/683 | 682/683 | 17/137 |
| Shared | 16S SD | 455 | 223/230 | 229/230 | 230/230 | 13/75 |
| Shared | 16S SD5 | 455 | 223/230 | 229/230 | 230/230 | 13/75 |
| Shared | 16S LD | 455 | 263/270 | 269/270 | 270/270 | 13/75 |
| Shared | hol.11 | 455 | 238/244 | 243/244 | 244/244 | 12/75 |
| Shared | Holo3 | 455 | 223/230 | 229/230 | 230/230 | 13/75 |
| One ID | COI LD | 2,600 | 655/672 | 670/672 | 671/672 | 17/134 |

After exclusion of ambiguous inserts, Holo3 shared 1,255 records with SD and 1,351 with SD5. The corresponding sets formed 427 and 490 groups, respectively. For each comparison, grouping the accessions independently by identical insert sequence gave exactly the same membership for both assays. Holo3 inserts lacked six bases at the left end and five at the right relative to the short MiCucumber inserts. The five-assay comparison further required matches to LD and hol.11.

## Taxonomy and alignment checks

The COI screen returned 2,872 labelled records. We excluded 240 without an exact species-level WoRMS match and another 18 containing ambiguous insert bases. For the representative panel, 283 sequences spanned the binding sites, 279 had exact name matches and 274 remained after merging redundant accepted names. The longest representative was retained, with accession as a tie-breaker.

The frozen WoRMS search returned multiple valid identifiers after removal of subgeneric names for *Holothuria fuscopunctata* (EU848272.1), *H. glaberrima* (JN207575.1) and *H. ocellata* (OQ731944.1). Excluding these labels changed COI LD retrieval from 10/58/118 of 274 to 10/57/115 of 271. This check does not resolve specimen identity. The accepted-name audit updated five genus fields and two family fields without changing the order totals.

Figure 1 includes at least one representative of each family and, where possible, four species per order. Additional choices favoured genera not already represented. Within selection tiers, preference was given to more unambiguous bases at reference positions 830–1200, with species name and accession breaking ties. Figures 3 and S5 use MAFFT 7.526 alignments for SD, SD5, hol.11 and Holo3 and the frozen MAFFT 7.525 alignments for the other panels. The COI matrix excludes one matched representative with an ambiguous insert.

## Earlier reference-insert matrices

Figs. S1–S3 show the original 16S, 12S and COI window comparisons, respectively.

![16S reference-insert identity](figures/supp_identity_16S.png)

**Fig. S1** Earlier 16S window comparisons from the original reference panels. These matrices use the original alignment-based analysis and include all five windows.

![12S reference-insert identity](figures/supp_identity_12S.png)

**Fig. S2** Earlier 12S window comparisons from the original reference panels. These matrices use the original alignment-based analysis and include all five windows.

![COI reference-insert identity](figures/supp_identity_COI.png)

**Fig. S3** Earlier COI window comparisons from the original reference panels. These matrices use the original alignment-based analysis and include all five windows.


## 16S SD position screening

Fig. S4 summarizes mismatch frequency by primer position. The principal forward and reverse oligonucleotides were compared with their best full-length ungapped sites in a 15-base flanking window around the reference binding sites.

![SD mismatch frequency](figures/supp_SD_mismatch.png)

**Fig. S4** Position-specific mismatches of the principal 16S SD oligonucleotides. For each reference, the best ungapped match in the homologous binding window and 15-base flanks was used.

The principal forward primer had 138 and 100 mismatches at positions 1 and 2 across the 174 representatives. The principal reverse primer had 126 at position 9. These marginal counts concern single sites, so a given record can contribute to more than one position. These counts refer only to the SD pair.

### Selection of the SD5 pool

We retained the 3′ binding boundaries of SD and examined template sequences, changes in 5′ length and alternative degenerate bases. We screened the 169 non-Apodida representatives for exact and near matches. During selection we required compatibility at the last three bases and considered pools of up to three oligonucleotides and six concrete variants per direction. Candidate ranking favoured more exact and one-mismatch matches, with a smaller contribution from two-mismatch coverage and a penalty for the number of concrete combinations. We inspected the non-target hits and retained the SD pair in the selected pool. This was an exploratory search.

SD5 adds F29, R14 and R83. R83 extends the historical Dendrochirotida supplement by TTA at the 5′ end. Expanding IUPAC bases gives four forward and two reverse sequences for SD, and five forward and four reverse sequences for SD5. Each additional oligonucleotide is non-degenerate.

Under the full-length comparison rules, the earlier three-oligonucleotide formulation matched 1, 46 and 155 of the 169 species. SD matched 0, 24 and 130, and SD5 matched 5, 84 and 158. The counts were unchanged when the five Apodida were included. Omitting F29, R14 or R83 from SD5 in turn reduced one-mismatch retrieval from 84 to 51, 57 or 83. Replacing R83 with its shorter predecessor retained the SD5 target counts but increased non-target matches from three to eight at two mismatches. The accompanying sd_sensitivity.csv reports all component comparisons.

## Additional primer identity matrices

![Pairwise identity of six additional assays](figures/supp_other_identity.png){width=174mm}

**Fig. S5** Pairwise identity of unambiguous primer-free inserts for 16S S, 16S SD, 16S LD, COI LD, hol.11 and Holo3, in reading order. Species are ordered by order, family, genus and species. Solid boxes delineate families and dashed boxes delineate genera. Gap-containing positions are excluded pairwise. Families with at least three species and at least 5% of a panel are labelled. Each panel uses its own matched representatives.

## Retrieval by order

![Order-level matching at each threshold](figures/FigS6.png){width=174mm}

**Fig. S6** Percentage of representatives matched by order. Panels A, B and C show exact matches, ≤1 mismatch and ≤2 mismatches per primer, respectively. Shading indicates the percentage matched. S, SD, SD5 and LD denote 16S formulations. The full 16S panel includes eight records with incomplete hol.11 sites. COI uses the separately reconciled panel. See Table 2 for counts and Table S1 for the common 16S comparison.
