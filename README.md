# MiCucumber, a set of mitochondrial PCR primers for metabarcoding environmental DNA from sea cucumbers: in silico coverage of 166 species across six orders

**Fei Xia**

Department of Integrated Bioscience, Graduate School of Frontier Sciences, The University of Tokyo, Kashiwa 277-8561, Chiba, Japan

*Correspondence* [xf@g.ecc.u-tokyo.ac.jp](mailto:xf@g.ecc.u-tokyo.ac.jp)

[简体中文项目简介](README.zh-CN.md) · [PDF](publications/submission/MiCucumber_revision.pdf) · [Word](publications/submission/MiCucumber_revision.docx) · [Source](publications/submission/MiCucumber_revision.md) · [Supporting Information](publications/submission/Supplementary.pdf) · [Data S1](Data_S1/) · [Cite this revision](publications/submission/MiCucumber.bib)

**Primers** · [Pairs and lengths](Data_S1/sequences/MiCucumber_pairs_with_spans.csv) · [FASTA](Data_S1/sequences/all_testing_primers.fasta) · [CSV](Data_S1/sequences/all_testing_primers.csv) · [SD](Data_S1/sequences/SD.fasta) · [SD5](Data_S1/sequences/SD5.fasta)

**Contents** · [Abstract](#abstract) · [Introduction](#1-introduction) · [Methods](#2-materials-and-methods) · [Results](#3-results) · [Discussion](#4-discussion) · [Conclusions](#5-conclusions) · [References](#references) · [Project resources](#project-resources)

## Abstract

We developed MiCucumber, a set of 17 mitochondrial 16S and 12S primer pairs for metabarcoding environmental DNA (eDNA) from sea cucumbers (Holothuroidea). In an in silico analysis of 174 species, we compared three primer sets flanking the same short 16S barcode. With up to one mismatch per primer, the non-degenerate pair S and the degenerate pair SD matched 26 and 24 species, respectively, with four in common. Adding three primers to SD increased coverage to 84 species, mainly in Holothuriida and Dendrochirotida. Neither SD nor the five-primer pool (SD5) matched any of 118,998 non-target species labels in MIDORI2 at this threshold. With up to two mismatches per primer, SD5 matched 158 species and three non-target labels. Excluding the first 5′ base of each primer from scoring raised these counts to 160 and 261, respectively. Under full-length scoring, a separate search with the long 16S primer set (LD) added eight species, including seven Elasipodida. Together, SD5 and LD covered 166 of 174 species (95.4%) across six orders and matched 48 non-target labels. Of 490 distinct SD5 barcodes, 480 (98.0%) occurred under a single species name, yet 19 of 158 species (12.0%) shared a barcode. We recommend testing S, SD and SD5 in parallel and working with taxonomists to expand regional libraries of voucher-linked sequences.

**Keywords** Holothuroidea · environmental DNA · metabarcoding · mitochondrial DNA · primer specificity · DNA barcoding

## 1 Introduction

Closely related sea cucumbers can look alike, and both colour and body shape vary within species. Mitochondrial barcodes have helped resolve species identities in Stichopodidae and distinguish commercially important species (Byrne et al. 2010, Uthicke et al. 2010, Wen et al. 2011). Even short barcodes can identify sea cucumbers in processed products (Xing et al. 2021).

Environmental DNA (eDNA) surveys have tracked the sandfish *Holothuria scabra* in coastal waters (E et al. 2023). Detecting sea cucumbers in broader surveys depends on both the primers and the reference library. In East Java, sea urchins dominated the echinoderms detected at all three coastal sites surveyed (Nugroho et al. 2026). At Helgoland Roads, the reference library lacked sea cucumber sequences altogether (Ohnesorge et al. 2023). A survey targeting Holothuroidea must account for sequence variation across seven orders (Miller et al. 2017).

Taxon-specific primers have enabled eDNA surveys of fishes and anthozoans (Miya et al. 2015, McCartin et al. 2024). Aquatic insect surveys in Germany and Switzerland used the same primer pair, fwhF2/EPTDr2n (Leese et al. 2021, Brantschen et al. 2022).

Moving primer sites can change both taxonomic coverage and the variable sites within a barcode (Ficetola et al. 2010, Doorenspleet et al. 2025). We designed MiCucumber primers for mitochondrial 16S and 12S (Tables 1 and 2). We compared target and non-target matches at a fixed short 16S interval, then asked whether a longer, overlapping region improved coverage or species resolution.

We invite researchers worldwide to test MiCucumber across marine habitats and share their findings. By comparing results across regions, we can identify sea cucumber lineages that the primers consistently miss and use that evidence to refine MiCucumber.

**Table 1.** MiCucumber primer pairs by gene and size class. Product lengths include both primers and refer to the mitochondrial genome of *Apostichopus japonicus* (AB525437.1).

| Gene | Class | Pair | Forward (5′–3′) | Reverse (5′–3′) | bp |
| --- | --- | --- | --- | --- | --- |
| 16S | XS | XS | AACTTTGGTTGGGGYAAC | TTTCCCCAATCCAACATCGA | 191 |
| 16S | S | S | CCAGAAAGACGAGAAGACCCTGTC | GAGGAGATAACGCTGTTATCCCTG | 226 |
| 16S | S | SD | TAAGAAAGACGARAAGACCCTRTC | GAGAAGATGACGCTGTTATCCCTR | 226 |
| 16S | M | M | AAACTTCTATTAACGTGAAGAA | GTTATCCCTGCGGTAACT | 245 |
| 16S | M | MD | AAACTTCTATTHAYGTGAAGAA | GTTATCCCTGCGGTAACT | 245 |
| 16S | L | L | AGACTCGTATGAACGGCAAAACCT | CGCTGTTATCCCTGCGGT | 302 |
| 16S | L | LD | AGACTTGTATGAAYGGCRAAACMT | CGCTGTTATCCCTGCRGT | 302 |
| 16S | XL | XL | GGTCACGCCTGCCCAGTGGA | AAGATAACGCTGTTATCCCTGCGGTAACTT | 396 |
| 16S | XL | XLD | GGTAACGCCTGCCCARTGGA | GAGATTACGCTGTTATCCCTGCGGTAACTD | 396 |
| 12S | XS | XS | AGATACCCTACTATACCCTTC | CGACGATGGTATACAAACTG | 176 |
| 12S | XS | XSD | AGATACCCTACTATACYYTTC | CGACGATGGTATACWRRCTG | 176 |
| 12S | S | S | AACACCAGAGCAGTACAGCT | CTGCACCTTGATCTGACGT | 207 |
| 12S | S | SD | AACACCAGAGYAGTACARCY | CTGCACCTTGATCTGRHGT | 207 |
| 12S | M | M | AGGAGCTTGTCATTAAATTGAT | TTACTATCGAATCCTCTTTCAT | 228 |
| 12S | M | MD | AGGAGCTTGTCATYRAATYGAT | TTACTATCGAATCCTCTTTCWD | 228 |
| 12S | L | L | AACACCAGAGCAGTACGGCT | GCGATGTGTGCGCATTCTAGAG | 346 |
| 12S | L | LD | AACACCAGAGYAGTACRGYT | GCGATGTGTGCRYATTYTAGAG | 346 |

XS, S, M, L and XL indicate relative product lengths within each gene. D denotes a degenerate alternative. The single 16S XS pair also contains an ambiguity code. Table 3 gives 16S coverage, and Fig. S2 shows the positions of the candidate 12S primers.

**Table 2.** Components of the 16S SD5 pool (first five rows) and lineage-specific primers (last three rows). F and R denote forward and reverse primers, respectively.

| 16S set | Primer | Sequence (5′–3′) | Role or lineage |
| --- | --- | --- | --- |
| SD5 | F0 | TAAGAAAGACGARAAGACCCTRTC | SD forward primer |
| SD5 | F29 | TCAGAAAGACGAGAAGACCCTGTC | Additional forward primer |
| SD5 | R0 | GAGAAGATGACGCTGTTATCCCTR | SD reverse primer |
| SD5 | R14 | AGGAGATGACGCTGTTATCCCTG | Additional reverse primer |
| SD5 | R83 | TTAAAGGAGATTACGCTGTTATCCCTG | Additional reverse primer |
| SD | R | AAGGAGATTACGCTGTTATCCCTG | Dendrochirotida, historical |
| LD | F | GGACCTGTATGAATGGCTTTTCAT | Synallactida, alternative |
| LD | F | AAACTAGTATGAATGGCTTTTCAT | Elasipodida, included in LD |

F0 and R0 are the two primers in SD (Table 1). The 42 entries in Tables 1 and 2 correspond to 39 distinct sequences (Data S1, FASTA and CSV). Tables 3 and S3 report coverage for the full pool and its subsets.

## 2 Materials and methods

### 2.1 Primer catalogue and reference sequences

MiCucumber comprises nine primer pairs for mitochondrial 16S ribosomal RNA and eight for 12S (Table 1). In *Apostichopus japonicus* (AB525437.1), predicted products span 191–396 bp for 16S (XS to XL) and 176–346 bp for 12S (XS to L). Figures 1 and S2 show primer positions and nucleotide frequencies for each gene.

Of 1,848 public 16S records, 253 lacked a species identification, 83 lacked an evaluable window and six had unresolved names (Supporting Information, Section S1). Within species, we ranked the 1,506 eligible records by the number of complete windows, sequence ambiguity and alignment coverage. We selected one representative for each of 174 species without using primer mismatches as a criterion.

We aligned the sequences with MAFFT (Katoh and Standley 2013) and mapped each window to the 16S sequence of AB525437.1 (Fig. 1). A complete binding site spanned both boundaries, covered at least 90% of the reference site and contained no ambiguous bases. For primer pools, we used the outermost boundaries of the component sites.

### 2.2 Short and long 16S primer sets

The non-degenerate pair S and the degenerate pair SD differ in sequence but flank the same 178 bp insert on AB525437.1 (positions 978–1155). SD5 combines SD with one additional forward primer and two additional reverse primers (Table 2). All six forward–reverse combinations retain the same barcode boundaries. The long primer set LD includes a supplementary forward primer for Elasipodida and flanks a partly overlapping region (positions 892–1151).

We selected SD5 using 169 species from six orders and included five Apodida in the final evaluation. Selection criteria included matches at the three terminal 3′ bases and coverage at zero or one mismatch per primer. We also considered matches to 31 additional accessions and to non-target sequences in MIDORI2 (Section S2). We estimated melting temperatures with Primer3 (Untergasser et al. 2012) and assessed each SD5 primer’s contribution by omitting it in turn (Tables S1 and S3).

We compared SD, SD5 and LD with hol.11 (Licuanan and Matias 2022) and Holo3 ([Manuputty et al. 2026, preprint](https://doi.org/10.3897/arphapreprints.e227713)). Eight representatives lacked a complete hol.11 reverse binding site, leaving 166 species for the five-way comparison (Table S2). We used S as a baseline for comparisons within Holothuroidea.

### 2.3 Target and non-target matching

We searched both strands for linked, full-length primer matches with Cutadapt 5.0 (Martin 2011). We applied three mismatch limits per primer (0, ≤1 and ≤2), weighting all positions equally and counting compatible degenerate bases as matches. We excluded alignments with indels and required a product of 150–500 bp with at least 50 bp between the primers. Each accession counted once per primer set at each threshold. We repeated the SD and SD5 searches excluding the first 5′ base of each primer from scoring.

We screened SD, SD5, LD and the two published pairs against mitochondrial 16S sequences in MIDORI2 GB273 (Leray et al. 2022). We retained the longest record per species label, taking the first in a tie. We counted matches outside Holothuroidea, tallied other echinoderms separately and repeated the screen for records ≥1,200 bp (Tables S4 and S5). Combined counts include each species or label once across the separate SD5 and LD searches.

![MiCucumber 16S windows](publications/submission/figures/Fig1.png)

**Fig. 1.** Five 16S windows in *Apostichopus japonicus* (AB525437.1). Arrows mark forward (F) and reverse (R) primer sites. The 31 examples span 21 families and seven orders. Colours show the frequency of each displayed base among all 174 representatives. Gaps count towards the denominator, so partial sequences can lower frequencies near the ends of the alignment. White indicates gaps or ambiguous bases.

### 2.4 Barcode comparisons

We searched all 1,848 records at the two-mismatch limit and retained unambiguous inserts from records identified to species. We counted inserts unique to one species name and species sharing at least one insert. We repeated the counts without one accession reported under two names (Section S4). To compare shared barcodes across regions, we restricted the analysis to accessions common to all five sets in Fig. 2. We calculated pairwise identity from aligned inserts, one per matched representative, omitting sites with a gap in either sequence.

## 3 Results

### 3.1 Species coverage of the short and long 16S regions

S and SD5 each matched five species exactly, with no overlap. SD had no exact matches (Table 3). At the one-mismatch limit, S matched 26 species and SD matched 24, with four in common. SD5 matched 84 species, including all 24 covered by SD and 24 of the 26 covered by S. Relative to SD, SD5 added 35 Holothuriida, 23 Dendrochirotida and two Synallactida. Among the 31 additional accessions, S matched one, SD four and SD5 nine (Table S2).

At the same threshold, LD added 21 Holothuriida and six Elasipodida to the species covered by SD5. With up to two mismatches per primer, SD5 matched 158 species and LD matched 99, with 91 in common. LD added seven Elasipodida and one Holothuriida, bringing the total to 166 of 174 species (95.4%) across six orders. Neither primer set matched any of the five Apodida (Fig. S1).

Among the 166 species with complete sites for all five primer sets, SD matched 127, SD5 matched 155 and LD matched 92 at the two-mismatch limit. The corresponding counts for hol.11 and Holo3 were 163 and 166 (Fig. 2A). Together, SD5 and LD covered 158 of these 166 species (95.2%).

![Target coverage and non-target matches](publications/submission/figures/Fig2.png)

**Fig. 2.** Target coverage and non-target matches for five 16S primer sets. (A) Species coverage on the common panel of 166 species with complete binding sites for all five sets. (B) Matches among 118,998 non-target species labels in MIDORI2 GB273. The vertical axis shows log₁₀(count + 1), with tick labels in the original units. Lines connect the three mismatch limits for each primer set.

### 3.2 Non-target matches and sensitivity to scoring

**Table 3.** Matches among 174 target species and 118,998 non-target labels under full-length scoring. Percentages refer to target species. With up to one mismatch per primer, SD, SD5 and LD matched no non-target labels. The final row counts each species or label once across the SD5 and LD searches.

| 16S formulation | Exact | ≤1 mismatch | ≤2 mismatches | Non-targets (≤2) |
| --- | ---: | ---: | ---: | ---: |
| S | 5 (2.9%) | 26 (14.9%) | 110 (63.2%) | Not screened |
| SD | 0 (0.0%) | 24 (13.8%) | 130 (74.7%) | 2 |
| SD5 | 5 (2.9%) | 84 (48.3%) | 158 (90.8%) | 3 |
| LD | 29 (16.7%) | 66 (37.9%) | 99 (56.9%) | 45 |
| SD5 or LD | 31 (17.8%) | 111 (63.8%) | 166 (95.4%) | 48 |

At the two-mismatch limit, SD matched the barnacle *Capitulum mitella* and the bivalve *Chionopsis intapurpurea*. SD5 matched both species and a second bivalve, *Tapes platyptycha*. LD matched 39 arthropod and six chordate labels, bringing the combined SD5 and LD count to 48. None of the three sets matched any of the 1,079 other echinoderm labels (Tables S4 and S5).

At the same limit, hol.11 matched 49,352 non-target labels and Holo3 matched 34,148 (Fig. 2B). Among the 33,551 non-target records at least 1,200 bp long, hol.11 matched 20,808, Holo3 matched 16,045 and SD5 matched one (Table S4).

At the one-mismatch limit, removing F29, R14 or R83 from SD5 reduced coverage from 84 species to 51, 57 or 83, respectively (Table S3). At the two-mismatch limit, excluding the first 5′ base of each primer from scoring increased target matches from 158 to 160. Non-target matches rose from three to 261 under the same rule.

### 3.3 Barcode sharing among species

S, SD and SD5 yielded 379, 427 and 490 distinct barcodes, respectively (Table S6). The 1,351 SD5 records covered 158 species, including 65 with a single record. Of the 490 barcodes, 480 (98.0%) occurred under a single species name. The ten shared barcodes accounted for 87 records and involved 19 of the 158 species (12.0%). Figure 3 shows pairwise sequence identity within each of the six orders.

All five primer sets in Fig. 2 matched a common set of 455 accessions from 75 species. On these accessions, LD yielded 270 distinct barcodes, compared with 230 each for SD and SD5. The same seven pairs of species shared barcodes with SD, SD5 and LD, involving 13 species in total (Table 4).

**Table 4.** Barcode sharing among 75 species represented by 455 accessions common to all five primer sets in Fig. 2. Each distinct insert counts once. The last column gives the fraction of species sharing at least one insert with another species.

| Formulation | Distinct inserts | One species name | Multiple names | Species sharing an insert |
| --- | --- | --- | --- | --- |
| 16S SD | 230 | 223 | 7 | 13/75 |
| 16S SD5 | 230 | 223 | 7 | 13/75 |
| 16S LD | 270 | 263 | 7 | 13/75 |
| hol.11 | 244 | 238 | 6 | 12/75 |
| Holo3 | 230 | 223 | 7 | 13/75 |

![Within-order SD5 sequence identities](publications/submission/figures/Fig3.png)

**Fig. 3.** Pairwise sequence identity of SD5 inserts from the 158 species matched in the full panel of 174. Both axes follow the same taxonomic order. Solid boxes delimit families and dashed boxes delimit genera, following McCartin et al. (2024). Labels identify the most widely represented families in each order. All six panels use the same scale (50–100%).

## 4 Discussion

### 4.1 International collaboration to test and refine MiCucumber

We invite laboratories across ocean basins to begin by testing S, SD and SD5 in separate reactions on the same samples. At the one-mismatch limit, S and SD matched similar numbers of species but had only four in common. SD5 covered every species matched by SD and all but two matched by S. Testing all three sets would reveal whether these differences persist across regions. We suggest KOD One PCR Master Mix (TOYOBO) for all three sets, as used with MiFish primers by Kogayu et al. (2023).

Local taxonomists can help assemble mock communities of known composition. We encourage teams to share the full species list and report which species each primer set detects or misses. For seawater samples, sharing the sampling locality, habitat, reference library and proportion of non-target reads would help other teams interpret differences among regions.

Repeated gaps in coverage across independent studies would guide successive revisions of MiCucumber. We propose that participating laboratories compare each revision with its predecessor on new samples and publish the results alongside the primer versions tested. This would allow teams to track gains in species recovery and any increase in non-target amplification across regions.

### 4.2 Target coverage and non-target matches

LD added mainly Holothuriida at the one-mismatch limit and mainly Elasipodida at the two-mismatch limit. At the latter threshold, adding LD extended coverage of Elasipodida from 14 to 21 of 22 species and added 45 non-target labels. The two published pairs each covered more species on the common panel than any single MiCucumber set in Fig. 2. Both also matched hundreds of other echinoderm labels (Table S4). Such differences in taxonomic breadth shape the assemblages recovered in marine invertebrate surveys (Chen et al. 2025, Murray et al. 2026).

The SD5 screen was particularly sensitive to scoring at the 5′ end. Omitting one base per primer added 258 non-target labels and just two sea cucumber species. Primer length also matters because a fixed mismatch allowance represents a larger fraction of a shorter primer.

### 4.3 Barcode sharing and the role of taxonomists

Among the 455 shared accessions, LD distinguished 40 additional sequence variants but left the same seven species pairs unresolved. The short and long regions differ at both ends, so the comparison reflects both length and position. In fishes, the region sequenced and the grouping of reference sequences likewise affect estimates of species resolution (Doorenspleet et al. 2025, Ruiz et al. 2026).

Shared barcodes accounted for 2% of distinct SD5 sequences but involved nearly one in eight species. One barcode occurred in 55 records of *Isostichopus badionotus* and a single record of *Stichopus horrens* (MN128376.1). This last accession appears under two names in the literature (Yang et al. 2019, Drake et al. 2021). Re-examining its voucher could clarify whether the two genera share this barcode (Section S4).

Collaboration with sea cucumber taxonomists and museum curators is central to expanding regional reference libraries (Uthicke et al. 2010, Watts et al. 2026). Priorities include species missing from the library and the 65 species represented by a single SD5 record. Specimens from several localities would help document variation within species.

Taxonomists can examine external morphology and ossicles alongside field photographs and locality data (Mongiardino Koch et al. 2023). Each voucher record should include the catalogue number, identifying taxonomist, original and revised names, and versioned accessions for both 16S and 12S. Canadian invertebrate and Australian fish collections illustrate the scale of reference libraries that such partnerships can build (deWaard et al. 2019, Appleyard et al. 2025).

## 5 Conclusions

SD5 more than tripled the coverage of SD at the one-mismatch limit while preserving the short 16S barcode. The first tests should compare S, SD and SD5 in parallel, with LD evaluated separately for surveys of Elasipodida. Species identification will depend on expanding voucher-based reference libraries with sea cucumber taxonomists.

## Data availability

Data S1 includes the primer catalogue, results for each accession, scripts and checksums. Each record links the accession version to a taxonomic name and the selection decision (Takahashi et al. 2025). Source data are available from the [MiCucumber repository](https://github.com/GUIBA-EX/MiCucumber/tree/d9f920800dfaacf6c5a5b88dc1e1f5f4bcdffc52) and [MIDORI2 GB273](https://doi.org/10.5281/zenodo.22685701).

## Declarations

**Previous presentation.** We first presented MiCucumber at the [2024 meeting of the Japanese Coral Reef Society](https://nissili.co.jp/cms/wp-content/uploads/2024/11/JCRS_NL103.pdf#page=8) (poster P-45).

**Ethics.** All analyses used public sequence records and involved no new animal sampling or sequencing.

**Use of artificial intelligence.** OpenAI Codex assisted with literature searches, scripting, analysis, figure preparation and manuscript drafting.

## References

Appleyard, S. A., R. D. Ward, J. J. Pogonoski, et al. 2025. “Australia’s Marine Fishes DNA Barcode Reference Library for Integrated Taxonomy, Metabarcoding & eDNA Research.” *Scientific Data* 12: 21. <https://doi.org/10.1038/s41597-025-04375-4>

Brantschen, J., L. Pellissier, J.-C. Walser, and F. Altermatt. 2022. “Evaluation of Primer Pairs for eDNA-Based Assessment of Ephemeroptera, Plecoptera, and Trichoptera Across a Biogeographically Diverse Region.” *Environmental DNA* 4: 1356–1368. <https://doi.org/10.1002/edn3.342>

Byrne, M., F. Rowe, and S. Uthicke. 2010. *Molecular Phylogenetics and Evolution* 56: 1068–1081. <https://doi.org/10.1016/j.ympev.2010.04.013>

Chen, X., Z. Yan, S. Li, and M. Yao. 2025. “Advancing Aquatic Biodiversity Assessments of Invertebrates Using eDNA Metabarcoding: A Systematic Evaluation of Primers for Marine and Freshwater Communities.” *Methods in Ecology and Evolution* 16: 2408–2430. <https://doi.org/10.1111/2041-210X.70152>

deWaard, J. R., S. Ratnasingham, E. V. Zakharov, et al. 2019. “A Reference Library for Canadian Invertebrates with 1.5 Million Barcodes, Voucher Specimens, and DNA Samples.” *Scientific Data* 6: 308. <https://doi.org/10.1038/s41597-019-0320-2>

Doorenspleet, K., L. Jansen, S. Oosterbroek, et al. 2025. “The Long and the Short of It: Nanopore-Based eDNA Metabarcoding of Marine Vertebrates Works; Sensitivity and Species-Level Assignment Depend on Amplicon Lengths.” *Molecular Ecology Resources* 25: e14079. <https://doi.org/10.1111/1755-0998.14079>

Drake, V. I., E. Kim, H. G. Nigro, V. E. Bogantes, and A. M. Janosik. 2021. “The Complete Mitochondrial Genome of the Chocolate Chip Sea Cucumber *Isostichopus badionotus* (Echinodermata: Holothuroidea).” *Mitochondrial DNA Part B* 6: 1947–1948. <https://doi.org/10.1080/23802359.2021.1937365>

E, Z., P. Luo, C. Ren, et al. 2023. “Applications of Environmental DNA (eDNA) in Monitoring the Endangered Status and Evaluating the Stock Enhancement Effect of Tropical Sea Cucumber *Holothuria scabra*.” *Marine Biotechnology* 25: 778–789. <https://doi.org/10.1007/s10126-023-10239-y>

Ficetola, G. F., E. Coissac, S. Zundel, et al. 2010. “An In Silico Approach for the Evaluation of DNA Barcodes.” *BMC Genomics* 11: 434. <https://doi.org/10.1186/1471-2164-11-434>

Katoh, K., and D. M. Standley. 2013. “MAFFT Multiple Sequence Alignment Software Version 7: Improvements in Performance and Usability.” *Molecular Biology and Evolution* 30: 772–780. <https://doi.org/10.1093/molbev/mst010>

Kogayu, A., T. Yatsuyanagi, T. Kanbe, S. Inoue, and H. Araki. 2023. “Ecological Effects of Invasive Fishes in Northern Japanese Holding Ponds Based on eDNA Metabarcoding.” *Japanese Journal of Conservation Ecology* 28: 333–345. <https://doi.org/10.18960/2216>

Leese, F., M. Sander, D. Buchner, V. Elbrecht, P. Haase, and V. M. A. Zizka. 2021. “Improved Freshwater Macroinvertebrate Detection from Environmental DNA Through Minimized Nontarget Amplification.” *Environmental DNA* 3: 261–276. <https://doi.org/10.1002/edn3.177>

Leray, M., N. Knowlton, and R. J. Machida. 2022. “MIDORI2: A Collection of Quality Controlled, Preformatted, and Regularly Updated Reference Databases for Taxonomic Assignment of Eukaryotic Mitochondrial Sequences.” *Environmental DNA* 4: 894–907. <https://doi.org/10.1002/edn3.303>

Licuanan, A. M., and A. M. A. Matias. 2022. *Philippine Journal of Science* 151: 955–968. <https://doi.org/10.56899/151.03.14>

Martin, M. 2011. “Cutadapt Removes Adapter Sequences from High-Throughput Sequencing Reads.” *EMBnet.journal* 17: 10–12. <https://doi.org/10.14806/ej.17.1.200>

McCartin, L., E. Saso, S. A. Vohsen, et al. 2024. “Nuclear eDNA Metabarcoding Primers for Anthozoan Coral Biodiversity Assessment.” *PeerJ* 12: e18607. <https://doi.org/10.7717/peerj.18607>

Miller, A. K., A. M. Kerr, G. Paulay, et al. 2017. “Molecular Phylogeny of Extant Holothuroidea (Echinodermata).” *Molecular Phylogenetics and Evolution* 111: 110–131. <https://doi.org/10.1016/j.ympev.2017.02.014>

Miya, M., Y. Sato, T. Fukunaga, et al. 2015. “MiFish, a Set of Universal PCR Primers for Metabarcoding Environmental DNA From Fishes: Detection of More Than 230 Subtropical Marine Species.” *Royal Society Open Science* 2: 150088. <https://doi.org/10.1098/rsos.150088>

Mongiardino Koch, N., E. Tilic, A. K. Miller, J. Stiller, and G. W. Rouse. 2023. “Confusion Will Be My Epitaph: Genome-Scale Discordance Stifles Phylogenetic Resolution of Holothuroidea.” *Proceedings of the Royal Society B: Biological Sciences* 290: 20230988. <https://doi.org/10.1098/rspb.2023.0988>

Murray, A., A. Dischereit, and C. Havermans. 2026. “On the Effectiveness of Two Universal Metabarcoding Primer Pairs in Amplifying Arctic Gelatinous Zooplankton DNA From Tissue and Environmental Samples.” *Frontiers in Marine Science* 13: 1875281. <https://doi.org/10.3389/fmars.2026.1875281>

Nugroho, E. D., R. Ainiyah, R. Ardiansyah, D. A. Rahayu, A. M. Sururi, and A. Setyastuti. 2026. “eDNA Metabarcoding Revealing Echinoderms Diversity in East Java, Indonesia.” *Regional Studies in Marine Science* 100: 105170. <https://doi.org/10.1016/j.rsma.2026.105170>

Ohnesorge, A., U. John, S. Taudien, S. Neuhaus, L. Kuczynski, and S. Laakmann. 2023. “Capturing Drifting Species and Molecules—Lessons Learned from Integrated Approaches to Assess Marine Metazoan Diversity in Highly Dynamic Waters.” *Environmental DNA* 5: 1541–1556. <https://doi.org/10.1002/edn3.478>

Ruiz, E., T. Lamy, D. Mouillot, and J.-D. Durand. 2026. *Molecular Ecology Resources* 26: e70069. <https://doi.org/10.1111/1755-0998.70069>

Takahashi, M., T. G. Frøslev, J. Paupério, et al. 2025. “A Metadata Checklist and Data Formatting Guidelines to Make eDNA FAIR (Findable, Accessible, Interoperable, and Reusable).” *Environmental DNA* 7: e70100. <https://doi.org/10.1002/edn3.70100>

Untergasser, A., I. Cutcutache, T. Koressaar, et al. 2012. “Primer3—New Capabilities and Interfaces.” *Nucleic Acids Research* 40: e115. <https://doi.org/10.1093/nar/gks596>

Uthicke, S., M. Byrne, and C. Conand. 2010. “Genetic Barcoding of Commercial Bêche-de-mer Species (Echinodermata: Holothuroidea).” *Molecular Ecology Resources* 10: 634–646. <https://doi.org/10.1111/j.1755-0998.2009.02826.x>

Watts, A. W., Z. Gold, N. V. Patin, et al. 2026. “Guidance and Best Practices for Species Identification Using eDNA Metabarcoding – When Do You Call a Cod a Cod?” *Metabarcoding and Metagenomics* 10: e174450. <https://doi.org/10.3897/mbmg.10.174450>

Wen, J., C. Hu, L. Zhang, and S. Fan. 2011. “Genetic Identification of Global Commercial Sea Cucumber Species on the Basis of Mitochondrial DNA Sequences.” *Food Control* 22: 72–77. <https://doi.org/10.1016/j.foodcont.2010.06.010>

Xing, R. R., R. R. Hu, N. Wang, J. K. Zhang, Y. Q. Ge, and Y. Chen. 2021. “Authentication of Sea Cucumber Products Using NGS-Based DNA Mini-Barcoding.” *Food Control* 129: 108199. <https://doi.org/10.1016/j.foodcont.2021.108199>

Yang, Q., Q. Lin, J. Wu, et al. 2019. “The Complete Mitochondrial Genome Sequence of *Stichopus variegatus* (Echinodermata: Holothuroidea) and Phylogenetic Studies of Echinodermata.” *Mitochondrial DNA Part B* 4: 3244–3245. <https://doi.org/10.1080/23802359.2019.1669502>

---

## Project resources

[Full results](Data_S1/results/comparison_202612/) · [Overlap and sensitivity](Data_S1/results/revision/) · [Shared species pairs](Data_S1/results/revision/shared_pairs.csv) · [Reference matrices](Data_S1/figures/reference_matrices/)

[A3 maps](publications/submission/MiCucumber_positions_A3.pdf) · [Heatmaps by order](publications/submission/figures/Fig3_by_order.pdf) · [Supporting Information in Word](publications/submission/Supplementary.docx)

Run `python3 scripts/check_review.py` and `python3 scripts/check_december.py` from the repository root. See [Data S1](Data_S1/README.md) for reproducibility instructions and [publications](publications/) for document sources and the archived preprint.

[File index](PROJECT_FILES.md) · [Citation for v1.8](CITATION.cff) · [Copyright](COPYRIGHT.md)
