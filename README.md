**English** · [简体中文](README.zh-CN.md)

# MiCucumber, a set of mitochondrial PCR primers for metabarcoding environmental DNA from sea cucumbers: in silico coverage of 166 species across six orders

**Fei Xia**

Department of Integrated Bioscience, Graduate School of Frontier Sciences, The University of Tokyo, Kashiwa 277-8561, Chiba, Japan

*Correspondence* [xf@g.ecc.u-tokyo.ac.jp](mailto:xf@g.ecc.u-tokyo.ac.jp)

[PDF](publications/submission/MiCucumber_revision.pdf) · [Word](publications/submission/MiCucumber_revision.docx) · [Source](publications/submission/MiCucumber_revision.md) · [Supporting Information](publications/submission/Supplementary.pdf) · [Data S1](Data_S1/) · [Cite this revision](publications/submission/MiCucumber.bib)

**Primers** · [Pairs and lengths](Data_S1/sequences/MiCucumber_pairs_with_spans.csv) · [FASTA](Data_S1/sequences/all_testing_primers.fasta) · [CSV](Data_S1/sequences/all_testing_primers.csv) · [SD](Data_S1/sequences/SD.fasta) · [SD5](Data_S1/sequences/SD5.fasta)

**Contents** · [Abstract](#abstract) · [Introduction](#1-introduction) · [Methods](#2-materials-and-methods) · [Results](#3-results) · [Discussion](#4-discussion) · [Conclusions](#5-conclusions) · [References](#references) · [Project resources](#project-resources)

## Abstract

Sea cucumbers that burrow in sediment can escape visual surveys, and closely related species are often difficult to distinguish. We developed MiCucumber, a set of 17 mitochondrial 16S and 12S primer pairs for environmental DNA (eDNA) metabarcoding of sea cucumbers (Holothuroidea). Our in silico comparison of three primer sets flanking the same short 16S barcode included 174 species. With up to one mismatch per primer, the non-degenerate pair S and the degenerate pair SD matched 26 and 24 species, respectively, with only four in common. Adding three primers to SD increased coverage to 84 species, mainly in Holothuriida and Dendrochirotida. The resulting five-primer pool (SD5) matched none of the 118,998 non-target species labels in MIDORI2 at this threshold. With up to two mismatches per primer, SD5 matched 158 sea cucumber species and three non-target labels. A separate search with the longer 16S primer set LD added eight species, seven of them in Elasipodida. Together, SD5 and LD matched 166 of 174 species (95.4%) across six orders and 48 non-target labels. Among 455 accessions compared directly, LD distinguished more sequence variants than SD5, but the same seven species pairs shared barcodes with both sets. We recommend field comparisons of S, SD and SD5 in collaboration with taxonomists who can verify species identifications and expand regional reference libraries.

**Keywords** Holothuroidea · environmental DNA · metabarcoding · mitochondrial DNA · primer specificity · DNA barcoding

## 1 Introduction

The sandfish *Holothuria scabra* burrows into sediment, where divers can easily overlook it. Around Weizhou Island, China, E et al. (2023) used environmental DNA (eDNA) to map its distribution and assess the effects of releasing juveniles. Extending such surveys to a whole assemblage requires a way to recognise several species in a single sample. With eDNA metabarcoding, the DNA that sea cucumbers shed into seawater could reveal which species occur together at a site.

Primer choice influences which species an eDNA survey recovers (Chen et al. 2025). Taxon-specific primers have enabled surveys of fishes, corals and cetaceans in seawater containing DNA from many other organisms (Miya et al. 2015, McCartin et al. 2024, Ushio et al. 2025). Primers for sea cucumbers must accommodate sequence variation across the seven orders of Holothuroidea (Miller et al. 2017) while limiting amplification of DNA from other animals.

Assigning a sequence to a species also requires a reference library. In the Venice Lagoon, Martino et al. (2025) detected eight of the 15 echinoderm species known from the area. Among the species they missed were three sea cucumbers for which GenBank then lacked 16S sequences. Even with specimens available for comparison, closely related sea cucumbers can be difficult to distinguish (Uthicke et al. 2010, Lizano et al. 2024).

Several mitochondrial regions have been proposed as barcodes for sea cucumbers (Licuanan and Matias 2022). Moving a primer to a more conserved site can change both the species it matches and the variable sites included in the barcode (Ficetola et al. 2010). We therefore asked how far we could extend species coverage while keeping the barcode itself unchanged.

Here we describe MiCucumber, a set of mitochondrial 16S and 12S primers (Tables 1 and 2). We compared three sets flanking the same short 16S barcode in 174 sea cucumber species. We then asked whether a longer, overlapping region covered additional species or distinguished species that shared the short barcode. We invite researchers worldwide to test MiCucumber against local species inventories and help refine the primers as regional results become available.

**Table 1.** MiCucumber primer pairs for mitochondrial 16S and 12S. Product lengths include both primers and refer to the mitochondrial genome of *Apostichopus japonicus* (AB525437.1).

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

XS, S, M, L and XL indicate relative product lengths within each gene. D identifies the degenerate alternative to a primer pair. The 16S XS pair also contains an ambiguity code. Table 3 summarises 16S coverage. Figure S2 shows the 12S primer sites.

**Table 2.** The five primers in the 16S SD5 pool (rows 1–5) and three primers for individual sea cucumber lineages (rows 6–8). F and R indicate forward and reverse primers.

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

F0 and R0 are the forward and reverse primers of SD (Table 1). The 42 entries in Tables 1 and 2 represent 39 distinct sequences (Data S1). Tables 3 and S3 give the coverage of SD5 and its subsets.

## 2 Materials and methods

### 2.1 Primer sets and reference sequences

MiCucumber includes nine primer pairs for the mitochondrial 16S rRNA gene and eight for 12S (Table 1). In *Apostichopus japonicus* (AB525437.1), predicted products span 191–396 bp for 16S and 176–346 bp for 12S (Figs. 1 and S2). We assessed coverage and barcode sharing for 16S.

Of 1,848 public 16S records, 253 lacked a species identification, 83 lacked a region suitable for comparison and six had unresolved names (Section S1). We ranked the 1,506 eligible records within species by the number of complete regions, sequence ambiguity and alignment coverage. This gave one representative per species (174 in total), selected independently of primer mismatches.

We aligned sequences with MAFFT (Katoh and Standley 2013) and mapped primer sites to AB525437.1 (Fig. 1). A complete site spanned both boundaries, covered at least 90% of the reference site and contained no ambiguous bases. For pools, we used the outermost boundaries of the component sites.

### 2.2 Short and long 16S regions

The non-degenerate pair S and the degenerate pair SD flank the same 178 bp barcode in AB525437.1 (positions 978–1155). SD5 combines SD with one additional forward and two additional reverse primers (Table 2). All six combinations retain the same barcode boundaries. LD includes an additional forward primer for Elasipodida and flanks a longer, partly overlapping barcode (positions 892–1151).

We selected SD5 using 169 species in six orders and added five Apodida for the final evaluation. We considered matches at the three terminal 3′ bases, coverage at zero or one mismatch per primer, and matches to 31 additional accessions and non-target sequences in MIDORI2 (Section S2). We estimated melting temperatures with Primer3 (Untergasser et al. 2012) and assessed each SD5 primer’s contribution by omitting it in turn (Tables S1 and S3).

We compared SD, SD5 and LD with hol.11 (Licuanan and Matias 2022) and Holo3 ([Manuputty et al. 2026, preprint](https://doi.org/10.3897/arphapreprints.e227713)). Eight representatives lacked a complete hol.11 reverse primer site, leaving a common panel of 166 species for the five sets (Table S2). S provided a baseline for comparisons within Holothuroidea.

### 2.3 Target and non-target matches

We searched both strands for paired, full-length matches with Cutadapt 5.0 (Martin 2011). We set the mismatch limit per primer to 0, 1 or 2. All positions carried equal weight, and compatible degenerate bases counted as matches. We excluded alignments with indels and required products of 150–500 bp with at least 50 bp between primers. Each accession counted once per set at each threshold. We repeated the SD and SD5 searches without scoring each primer’s first 5′ base.

We screened SD, SD5, LD and the two reference pairs against mitochondrial 16S sequences in MIDORI2 GB273 (Leray et al. 2022). We retained the longest record per species label, taking the first in a tie. We counted matches outside Holothuroidea, tallied other echinoderms separately and repeated the screen for records ≥1,200 bp (Tables S4 and S5). Combined counts include each species or label once across the separate SD5 and LD searches.

![MiCucumber 16S windows](publications/submission/figures/Fig1.png)

**Fig. 1.** Positions of the five MiCucumber 16S regions in *Apostichopus japonicus* (AB525437.1). Arrows indicate forward (F) and reverse (R) primer sites. The 31 sequences shown represent 21 families across seven orders. Colours indicate the frequency of each nucleotide at that position among all 174 representatives. The denominator includes gaps, so frequencies can decline towards the ends of partial sequences. White denotes gaps or ambiguous bases.

### 2.4 Barcode sharing and sequence identity

For the barcode analysis, we searched all 1,848 records with up to two mismatches per primer. We retained unambiguous sequences between the primers from records identified to species. We counted barcodes unique to one name and species sharing at least one barcode, then repeated the counts without one accession reported under two names (Section S4). We compared regions using accessions matched by all five sets in Fig. 2. Pairwise identity calculations used one aligned barcode per matched representative and excluded positions with gaps in either sequence.

## 3 Results

### 3.1 Species coverage of the 16S primer sets

S and SD5 each matched five species exactly, with no overlap. SD had no exact matches (Table 3). With up to one mismatch per primer, S matched 26 species and SD matched 24, with four in common. SD5 matched 84 species, including all those matched by SD and all but two matched by S. Of these 84 species, 40 matched neither S nor SD (Data S1). Relative to SD, SD5 added 35 Holothuriida, 23 Dendrochirotida and two Synallactida. Of the 31 additional accessions, S matched one, SD four and SD5 nine (Table S2).

At the same threshold, LD added 21 Holothuriida and six Elasipodida to the species matched by SD5. With up to two mismatches per primer, SD5 matched 158 species and LD matched 99. The two sets shared 91 species. The eight species unique to LD comprised seven Elasipodida and one Holothuriida, bringing combined coverage to 166 of 174 species (95.4%) across six orders. Neither set matched any of the five Apodida (Fig. S1).

On the common panel of 166 species, SD, SD5 and LD matched 127, 155 and 92 species, respectively, at the two-mismatch limit. Together, SD5 and LD matched 158 of these species (95.2%). The two reference pairs, hol.11 and Holo3, matched 163 and 166 species, respectively (Fig. 2A).

![Target coverage and non-target matches](publications/submission/figures/Fig2.png)

**Fig. 2.** Matches to sea cucumbers and other animals for five 16S primer sets. (A) Coverage of the 166 species with complete binding sites for all five sets. (B) Matches among 118,998 non-target species labels in MIDORI2 GB273. The vertical axis in B shows log₁₀(count + 1), with tick labels in the original units. Lines connect the three mismatch limits for each set.

### 3.2 Non-target matches and sensitivity to scoring

**Table 3.** Coverage of 174 sea cucumber species and matches among 118,998 non-target labels. Percentages refer to the 174 species. With up to one mismatch per primer, SD, SD5 and LD matched no non-target labels. The last row counts each species or label once across the two searches. All counts use full-length primer matches.

| 16S formulation | Exact | ≤1 mismatch | ≤2 mismatches | Non-targets (≤2) |
| --- | ---: | ---: | ---: | ---: |
| S | 5 (2.9%) | 26 (14.9%) | 110 (63.2%) | Not screened |
| SD | 0 (0.0%) | 24 (13.8%) | 130 (74.7%) | 2 |
| SD5 | 5 (2.9%) | 84 (48.3%) | 158 (90.8%) | 3 |
| LD | 29 (16.7%) | 66 (37.9%) | 99 (56.9%) | 45 |
| SD5 or LD | 31 (17.8%) | 111 (63.8%) | 166 (95.4%) | 48 |

With up to two mismatches per primer, SD matched the barnacle *Capitulum mitella* and the bivalve *Chionopsis intapurpurea*. SD5 also matched a second bivalve, *Tapes platyptycha*. LD matched 39 arthropod and six chordate labels, bringing the total for SD5 and LD to 48. None of the three sets matched any of the 1,079 echinoderm labels outside Holothuroidea (Tables S4 and S5).

At this threshold, hol.11 matched 49,352 non-target labels and Holo3 matched 34,148 (Fig. 2B). Restricting the comparison to the 33,551 non-target records at least 1,200 bp long gave 20,808 matches for hol.11, 16,045 for Holo3 and one for SD5 (Table S4).

At the one-mismatch limit, omitting F29, R14 or R83 from SD5 reduced coverage from 84 of the 174 species to 51, 57 or 83, respectively (Table S3). At the two-mismatch limit, excluding each primer’s first 5′ base from scoring increased the number of sea cucumber matches from 158 to 160. Non-target matches rose from three to 261.

### 3.3 Barcode sharing among species

S, SD and SD5 yielded 379, 427 and 490 distinct barcodes, respectively (Table S6). The 1,351 SD5 records represented 158 species, including 65 with a single record. Of the 490 barcodes, 480 (98.0%) occurred under a single species name. The ten shared barcodes occurred in 87 records and involved 19 of the 158 species (12.0%). Figure 3 shows pairwise sequence identity within each order.

A total of 455 accessions from 75 species matched all five sets in Fig. 2. For these accessions, LD yielded 270 distinct barcodes, compared with 230 each for SD and SD5. The same seven pairs of species shared barcodes with SD, SD5 and LD, involving 13 species in all (Table 4).

**Table 4.** Barcode sharing among 75 species represented by the 455 accessions matched by all five sets in Fig. 2. Each distinct sequence between the primers counts once. The last column gives the proportion of species sharing at least one barcode with another species.

| Formulation | Distinct inserts | One species name | Multiple names | Species sharing an insert |
| --- | --- | --- | --- | --- |
| 16S SD | 230 | 223 | 7 | 13/75 |
| 16S SD5 | 230 | 223 | 7 | 13/75 |
| 16S LD | 270 | 263 | 7 | 13/75 |
| hol.11 | 244 | 238 | 6 | 12/75 |
| Holo3 | 230 | 223 | 7 | 13/75 |

![Within-order SD5 sequence identities](publications/submission/figures/Fig3.png)

**Fig. 3.** Pairwise identity of SD5 barcodes within six sea cucumber orders. Each panel includes one sequence per species matched with up to two mismatches per primer (158 species in total). Both axes follow the same taxonomic order. Solid and dashed boxes delimit families and genera, respectively (McCartin et al. 2024). Labels identify the most widely represented families. All panels use the same scale (50–100%).

## 4 Discussion

### 4.1 Species coverage and specificity

S and SD matched almost equal numbers of species at the one-mismatch limit, yet only four species matched both pairs. Because the barcode boundaries were identical, this difference arose at the primer binding sites. SD5 extended coverage well beyond either pair, particularly in Holothuriida and Dendrochirotida. Retaining the same barcode means that a sequence recovered with any of the three sets can be compared directly with the others.

For surveys of deep-sea assemblages, the contribution of LD may be greater than the overall gain in coverage suggests. At the two-mismatch limit, seven of the eight species added by LD belonged to Elasipodida. The combined searches covered 21 of 22 species in this order, compared with 14 for SD5 alone. Elasipodida was one of the two most diverse orders collected on the Emperor Seamount Chain (Kremenetskaia et al. 2026).

The two reference pairs matched more sea cucumbers than SD5 on the common panel at the two-mismatch limit. Each also matched hundreds of other echinoderms, whereas SD5 matched none. The number of non-target matches for SD5 was particularly sensitive to how we scored the 5′ end. Omitting the first base of each primer added 258 non-target labels and just two sea cucumber species. In surveys of aquatic invertebrates, the fraction of reads assigned to the target group can be lower than database comparisons suggest (Chen et al. 2025).

### 4.2 Species identification from short barcodes

Longer mitochondrial barcodes can distinguish some closely related fishes that share a short barcode (Doorenspleet et al. 2025). In our comparison of 455 sea cucumber accessions, LD distinguished 40 more sequence variants than SD5. The two regions differ in position as well as length, yet the same seven species pairs shared barcodes in both.

How often barcode sharing affects identification depends on which species occur in a sample. In developing μCeta, Ushio et al. (2025) amplified cetacean DNA from tissue with all four candidate primer sets. In aquarium water, three sets gave incorrect identifications for at least one species because the barcode varied too little among species. For SD5, just 2% of the distinct barcodes occurred under multiple names, but those barcodes involved nearly one in eight of the 158 species.

A single reference record can change how we interpret a shared barcode. One sequence occurred in 55 records of *Isostichopus badionotus* and in one record labelled *Stichopus horrens* (MN128376.1). Yang et al. (2019) reported this accession as *Stichopus variegatus*, whereas Drake et al. (2021) listed it as *S. horrens*. Re-examining the voucher would help establish whether these two genera share a barcode (Section S4).

We know little about geographic variation in the SD5 barcode for the 65 species represented by a single record. Museum collections can help fill these gaps, as they did for marine gastropods in the Gastro16 study (Torres et al. 2026). Sea cucumber taxonomists can document variation across localities by linking reference sequences to specimens, photographs and ossicle preparations. These records also allow taxonomists to revisit identifications as species boundaries change (Watts et al. 2026).

### 4.3 Regional evaluation of MiCucumber

We recommend testing S, SD and SD5 in parallel on the same samples to see whether the differences in species coverage persist in local assemblages. We suggest KOD One PCR Master Mix (TOYOBO) for this comparison, following its use with MiFish (Kogayu et al. 2023). Mock communities of known composition would show which species each set misses. Seawater samples would also reveal the proportion of reads from other animals.

The evaluation of the aquatic insect primers fwhF2/EPTDr2n across 92 Swiss rivers illustrates the value of comparing sites with different faunas (Leese et al. 2021, Brantschen et al. 2022). We invite colleagues across ocean basins to share species lists for each primer set, including known members of the local fauna that went undetected. Repeated omissions of the same lineages would help guide revisions of MiCucumber. Testing successive versions on new samples would show whether improvements in one region extend to others.

## 5 Conclusions

MiCucumber SD5 broadened coverage across sea cucumber lineages while retaining the short 16S barcode. The longer LD region added mainly Elasipodida and left the same seven species pairs unresolved. Local inventories and voucher collections will be essential for determining which sea cucumbers can be identified from seawater.

## Data availability

Data S1 contains the primer catalogue, results for individual accessions and analysis scripts. Each record links a versioned accession to the species name and the decision to retain or exclude it (Takahashi et al. 2025). Source data are available from the [MiCucumber repository](https://github.com/GUIBA-EX/MiCucumber/tree/d9f920800dfaacf6c5a5b88dc1e1f5f4bcdffc52) and [MIDORI2 GB273](https://doi.org/10.5281/zenodo.22685701).

## Declarations

**Ethics.** We analysed publicly available sequences. The study involved no new animal sampling or sequencing.

**Use of artificial intelligence.** OpenAI Codex assisted with literature searches, scripting, analysis, figure preparation and manuscript drafting.

## References

Brantschen, J., L. Pellissier, J.-C. Walser, and F. Altermatt. 2022. “Evaluation of Primer Pairs for eDNA-Based Assessment of Ephemeroptera, Plecoptera, and Trichoptera Across a Biogeographically Diverse Region.” *Environmental DNA* 4: 1356–1368. <https://doi.org/10.1002/edn3.342>

Chen, X., Z. Yan, S. Li, and M. Yao. 2025. “Advancing Aquatic Biodiversity Assessments of Invertebrates Using eDNA Metabarcoding: A Systematic Evaluation of Primers for Marine and Freshwater Communities.” *Methods in Ecology and Evolution* 16: 2408–2430. <https://doi.org/10.1111/2041-210X.70152>

Doorenspleet, K., L. Jansen, S. Oosterbroek, et al. 2025. “The Long and the Short of It: Nanopore-Based eDNA Metabarcoding of Marine Vertebrates Works; Sensitivity and Species-Level Assignment Depend on Amplicon Lengths.” *Molecular Ecology Resources* 25: e14079. <https://doi.org/10.1111/1755-0998.14079>

Drake, V. I., E. Kim, H. G. Nigro, V. E. Bogantes, and A. M. Janosik. 2021. “The Complete Mitochondrial Genome of the Chocolate Chip Sea Cucumber *Isostichopus badionotus* (Echinodermata: Holothuroidea).” *Mitochondrial DNA Part B* 6: 1947–1948. <https://doi.org/10.1080/23802359.2021.1937365>

E, Z., P. Luo, C. Ren, et al. 2023. “Applications of Environmental DNA (eDNA) in Monitoring the Endangered Status and Evaluating the Stock Enhancement Effect of Tropical Sea Cucumber *Holothuria scabra*.” *Marine Biotechnology* 25: 778–789. <https://doi.org/10.1007/s10126-023-10239-y>

Ficetola, G. F., E. Coissac, S. Zundel, et al. 2010. “An In Silico Approach for the Evaluation of DNA Barcodes.” *BMC Genomics* 11: 434. <https://doi.org/10.1186/1471-2164-11-434>

Katoh, K., and D. M. Standley. 2013. “MAFFT Multiple Sequence Alignment Software Version 7: Improvements in Performance and Usability.” *Molecular Biology and Evolution* 30: 772–780. <https://doi.org/10.1093/molbev/mst010>

Kogayu, A., T. Yatsuyanagi, T. Kanbe, S. Inoue, and H. Araki. 2023. “Ecological Effects of Invasive Fishes in Northern Japanese Holding Ponds Based on eDNA Metabarcoding.” *Japanese Journal of Conservation Ecology* 28: 333–345. <https://doi.org/10.18960/2216>

Kremenetskaia, A., Z. I. Dudnik, and A. V. Gebruk. 2026. “Holothuroidea of the Emperor Seamount Chain: Taxonomy, Morphology and Molecular Data.” *Zoological Studies* 65: 15. <https://doi.org/10.6620/ZS.2026.65-15>

Leese, F., M. Sander, D. Buchner, V. Elbrecht, P. Haase, and V. M. A. Zizka. 2021. “Improved Freshwater Macroinvertebrate Detection from Environmental DNA Through Minimized Nontarget Amplification.” *Environmental DNA* 3: 261–276. <https://doi.org/10.1002/edn3.177>

Leray, M., N. Knowlton, and R. J. Machida. 2022. “MIDORI2: A Collection of Quality Controlled, Preformatted, and Regularly Updated Reference Databases for Taxonomic Assignment of Eukaryotic Mitochondrial Sequences.” *Environmental DNA* 4: 894–907. <https://doi.org/10.1002/edn3.303>

Licuanan, A. M., and A. M. A. Matias. 2022. *Philippine Journal of Science* 151: 955–968. <https://doi.org/10.56899/151.03.14>

Lizano, A. M. D., K. M. Kim, M. A. Juinio-Meñez, and R. Ravago-Gotanco. 2024. “Pseudocryptic Diversity and Species Boundaries in the Sea Cucumber *Stichopus* cf. *horrens* (Echinodermata: Stichopodidae) Revealed by Mitochondrial and Microsatellite Markers.” *Scientific Reports* 14: 4886. <https://doi.org/10.1038/s41598-024-54987-w>

Martin, M. 2011. “Cutadapt Removes Adapter Sequences from High-Throughput Sequencing Reads.” *EMBnet.journal* 17: 10–12. <https://doi.org/10.14806/ej.17.1.200>

Martino, F., G. Cananzi, I. Gregori, et al. 2025. “Linking Water to the Bottom: eDNA Study of Benthic Invertebrates and Invasive Species in the Venice Lagoon.” *Environmental DNA* 7: e70093. <https://doi.org/10.1002/edn3.70093>

McCartin, L., E. Saso, S. A. Vohsen, et al. 2024. “Nuclear eDNA Metabarcoding Primers for Anthozoan Coral Biodiversity Assessment.” *PeerJ* 12: e18607. <https://doi.org/10.7717/peerj.18607>

Miller, A. K., A. M. Kerr, G. Paulay, et al. 2017. “Molecular Phylogeny of Extant Holothuroidea (Echinodermata).” *Molecular Phylogenetics and Evolution* 111: 110–131. <https://doi.org/10.1016/j.ympev.2017.02.014>

Miya, M., Y. Sato, T. Fukunaga, et al. 2015. “MiFish, a Set of Universal PCR Primers for Metabarcoding Environmental DNA From Fishes: Detection of More Than 230 Subtropical Marine Species.” *Royal Society Open Science* 2: 150088. <https://doi.org/10.1098/rsos.150088>

Takahashi, M., T. G. Frøslev, J. Paupério, et al. 2025. “A Metadata Checklist and Data Formatting Guidelines to Make eDNA FAIR (Findable, Accessible, Interoperable, and Reusable).” *Environmental DNA* 7: e70100. <https://doi.org/10.1002/edn3.70100>

Torres, A. F., J. Moles, N. Puillandre, et al. 2026. “Gastro16: A Novel eDNA Metabarcoding Marker for Detecting Gastropod Diversity in Marine Environments.” *Molecular Ecology Resources* 26: e70233. <https://doi.org/10.1111/1755-0998.70233>

Untergasser, A., I. Cutcutache, T. Koressaar, et al. 2012. “Primer3—New Capabilities and Interfaces.” *Nucleic Acids Research* 40: e115. <https://doi.org/10.1093/nar/gks596>

Ushio, M., S. Ozawa, S.-I. Oka, et al. 2025. “μCeta: A Set of Cetacean-Specific Primers for Environmental DNA Metabarcoding With Minimal Amplification of Non-Target Vertebrates.” *Environmental DNA* 7: e70193. <https://doi.org/10.1002/edn3.70193>

Uthicke, S., M. Byrne, and C. Conand. 2010. “Genetic Barcoding of Commercial Bêche-de-mer Species (Echinodermata: Holothuroidea).” *Molecular Ecology Resources* 10: 634–646. <https://doi.org/10.1111/j.1755-0998.2009.02826.x>

Watts, A. W., Z. Gold, N. V. Patin, et al. 2026. “Guidance and Best Practices for Species Identification Using eDNA Metabarcoding – When Do You Call a Cod a Cod?” *Metabarcoding and Metagenomics* 10: e174450. <https://doi.org/10.3897/mbmg.10.174450>

Yang, Q., Q. Lin, J. Wu, et al. 2019. “The Complete Mitochondrial Genome Sequence of *Stichopus variegatus* (Echinodermata: Holothuroidea) and Phylogenetic Studies of Echinodermata.” *Mitochondrial DNA Part B* 4: 3244–3245. <https://doi.org/10.1080/23802359.2019.1669502>

---

## Project resources

[Full results](Data_S1/results/comparison_202612/) · [Overlap and sensitivity](Data_S1/results/revision/) · [Shared species pairs](Data_S1/results/revision/shared_pairs.csv) · [Reference matrices](Data_S1/figures/reference_matrices/)

[A3 maps](publications/submission/MiCucumber_positions_A3.pdf) · [Heatmaps by order](publications/submission/figures/Fig3_by_order.pdf) · [Supporting Information in Word](publications/submission/Supplementary.docx)

Run `python3 scripts/check_review.py` and `python3 scripts/check_december.py` from the repository root. See [Data S1](Data_S1/README.md) for reproducibility instructions and [publications](publications/) for document sources and the archived preprint.

[File index](PROJECT_FILES.md) · [Citation for v1.8](CITATION.cff) · [Copyright](COPYRIGHT.md)
