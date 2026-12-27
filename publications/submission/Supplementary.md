# Supporting Information S1

**MiCucumber, a set of mitochondrial PCR primers for metabarcoding environmental DNA from sea cucumbers: in silico coverage of 166 species across six orders**

Fei Xia, The University of Tokyo, Japan. [xf@g.ecc.u-tokyo.ac.jp](mailto:xf@g.ecc.u-tokyo.ac.jp)

## S1 Reference selection and primer definitions

We checked the names associated with 1,848 mitochondrial 16S records against the Global Biodiversity Information Facility and consulted NCBI Taxonomy for unresolved names. We excluded records with fewer than 100 unambiguous bases, more than 5% ambiguous bases or no region suitable for comparison. From the 1,506 eligible records we selected one representative for each of 174 species in seven orders. The other 1,332 records remained available for the barcode analysis, for which we searched the full collection (Section 2.4).

Data S1 lists the input sequences, accession versions and reasons for retaining or excluding each record. The original collection includes search dates and queries for a subset of records.

Tables 1 and 2 list the 17 primer pairs, the five components of SD5 and three lineage-specific primers. LD includes the forward primer for Elasipodida. The forward primer for Synallactida is an alternative.

**Table S1.** Primer sequences and product lengths for the five 16S sets in Fig. 2. The non-degenerate pair S appears in Table 1.

| Assay | Primer | Sequence (5′–3′) | Variants | Tm (°C) | Span (bp) |
|---|---|---|---:|---:|---:|
| 16S SD | F | TAAGAAAGACGARAAGACCCTRTC | 4 | 56.23–59.78 | 226 |
| 16S SD | R | GAGAAGATGACGCTGTTATCCCTR | 2 | 59.72–61.03 | 226 |
| 16S SD5 | F0 | TAAGAAAGACGARAAGACCCTRTC | 4 | 56.23–59.78 | 225–229 |
| 16S SD5 | F29 | TCAGAAAGACGAGAAGACCCTGTC | 1 | 61.82 | 225–229 |
| 16S SD5 | R0 | GAGAAGATGACGCTGTTATCCCTR | 2 | 59.72–61.03 | 226 |
| 16S SD5 | R14 | AGGAGATGACGCTGTTATCCCTG | 1 | 61.81 | 225 |
| 16S SD5 | R83 | TTAAAGGAGATTACGCTGTTATCCCTG | 1 | 60.90 | 229 |
| 16S LD | F | AGACTTGTATGAAYGGCRAAACMT | 8 | 57.41–62.60 | 302 |
| 16S LD | F (Elas.) | AAACTAGTATGAATGGCTTTTCAT | 1 | 54.82 | 302 |
| 16S LD | R | CGCTGTTATCCCTGCRGT | 2 | 57.06–59.81 | 302 |
| hol.11 | F | AGACGAGAAGACCCTGTC | 1 | 55.21 | 267 |
| hol.11 | R | CAATCCAACATCGAGGTC | 1 | 52.80 | 267 |
| Holo3 | F | GAGAAGACCCTGTCGAGCTT | 1 | 59.11 | 205 |
| Holo3 | R | GCTGTTATCCCTGCGGTA | 1 | 56.41 | 205 |

F and R denote forward and reverse primers. F (Elas.) is the additional forward primer for Elasipodida. The variant count gives the number of sequences represented by each primer. We estimated melting temperatures (Tm) with Primer3 at 50 nM oligonucleotide, 50 mM monovalent ions, 1.5 mM divalent ions and 0.6 mM dNTPs. Product lengths include both primers on AB525437.1. Reference primer sequences follow [Manuputty et al. (2026, preprint, Table 3)](https://doi.org/10.3897/arphapreprints.e227713) and Licuanan and Matias (2022, Table 1).

## S2 Species coverage and primer selection

**Table S2.** Primer sites and matches in the full and common species panels and among 31 additional accessions.

| Assay | Forward site | Reverse site | Full (174) | Common (166) | Extra (31) |
|---| ---: | ---: | ---: | ---: | ---: |
| 16S S | 954–977 | 1156–1179 | 5/26/110 | 5/26/109 | 0/1/8 |
| 16S SD | 954–977 | 1156–1179 | 0/24/130 | 0/24/127 | 0/4/21 |
| 16S SD5 | 954–977 | 1156–1182 | 5/84/158 | 5/84/155 | 0/9/23 |
| 16S LD | 868–891 | 1152–1169 | 29/66/99 | 29/64/92 | 2/5/16 |
| hol.11 | 960–977 | 1209–1226 | 122/161/163 | 122/161/163 | 20/27/28 |
| Holo3 | 964–983 | 1151–1168 | 150/172/174 | 144/164/166 | 24/30/31 |

Positions refer to the ungapped 16S sequence of AB525437.1, starting at 1. Counts in each cell give matches with zero, up to one and up to two mismatches per primer, in that order. The three SD5 reverse sites end at positions 1178 (R14), 1179 (R0) and 1182 (R83).

Seven Elasipodida and one Synallactida lacked a complete binding site for the hol.11 reverse primer. We excluded these eight accessions from the common panel (KM048323.1, MZ563445.1, MZ563446.1, MZ563447.1, MZ563448.1, MZ563451.1, MZ563452.1 and MZ563456.1).

For the additional panel, we excluded previously used accessions irrespective of version, duplicates on either strand and exact contained fragments spanning ≥85% of the longer sequence. We retained one record per species and counted missing sites as non-matches. Of the 31 species names, 16 also occurred in the full panel and 15 were new. At the one-mismatch limit, SD and SD5 matched 2/16 and 6/16 records in the first group and 2/15 and 3/15 in the second. At the two-mismatch limit, they matched 9/16 and 11/16 in the first group and 12/15 each in the second.

We kept the 3′ boundaries of SD fixed and considered up to three primers and six variants in each direction. We favoured sets that covered more species at zero or one mismatch, retained matches of the legacy trio and required fewer variant combinations. We also considered matches to the 31 additional records and to non-target sequences. Several candidates gave similar counts. Data S1 records the selected sets and component comparisons (Table S3). The complete candidate list and search history are unavailable.

**Table S3.** Changes in coverage and non-target matches with primer composition and scoring of the first 5′ base.

| Formulation | Primer rule | Exact | ≤1 | ≤2 | Other ≤2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| SD | Full | 0 | 24 | 130 | 2 |
| SD5 | Full | 5 | 84 | 158 | 3 |
| Legacy trio | Full | 1 | 46 | 155 | 7 |
| SD5 without F0 | Full | 3 | 50 | 127 | 2 |
| SD5 without F29 | Full | 2 | 51 | 157 | 3 |
| SD5 without R0 | Full | 5 | 69 | 139 | 1 |
| SD5 without R14 | Full | 1 | 57 | 155 | 2 |
| SD5 without R83 | Full | 4 | 83 | 158 | 3 |
| SD5 with shorter R83 | Full | 5 | 84 | 158 | 8 |
| SD | Omit first base | 2 | 81 | 152 | 237 |
| SD5 | Omit first base | 35 | 126 | 160 | 261 |
| Legacy trio | Omit first base | 8 | 121 | 159 | 250 |

The first three counts refer to 174 sea cucumber species. The last column gives matches among 118,998 non-target labels with up to two mismatches per primer. “Omit first base” excludes the first 5′ nucleotide of each primer from scoring. The legacy trio combines SD with the Dendrochirotida reverse primer in Table 2. R83 extends that primer by three bases at the 5′ end. “Shorter R83” denotes the original primer. Omitting a primer removes all its variants.

## S3 Non-target matches and reference length

**Table S4.** Matches to echinoderms outside Holothuroidea and to MIDORI2 records at least 1,200 bp long.

| Assay | Other echinoderms | Long subset | Long targets | Long non-targets |
| --- | ---: | ---: | ---: | ---: |
| 16S SD | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 7 / 37 | 0 / 0 / 1 |
| 16S SD5 | 0 / 0 / 0 | 0 / 0 / 0 | 1 / 19 / 44 | 0 / 0 / 1 |
| 16S LD | 0 / 0 / 0 | 0 / 0 / 0 | 6 / 15 / 19 | 0 / 0 / 3 |
| hol.11 | 0 / 271 / 587 | 0 / 72 / 135 | 33 / 46 / 48 | 0 / 240 / 20,808 |
| Holo3 | 292 / 583 / 876 | 71 / 131 / 200 | 39 / 48 / 50 | 95 / 2,088 / 16,045 |

Each cell gives counts at zero, up to one and up to two mismatches per primer. The 1,079 non-target echinoderm labels comprise 441 Asteroidea, 290 Ophiuroidea, 177 Crinoidea and 171 Echinoidea. We included all records ≥1,200 bp in the long subset, irrespective of binding-site completeness. This subset comprises 50 sea cucumber and 33,551 non-target labels. The “Long subset” column reports matches to the 210 non-target echinoderms in this subset.

We used the MIDORI2 GB273 SINTAX files of unique mitochondrial 16S sequences, which exclude bacterial ribosomal RNA. We removed numerical taxon suffixes and excluded labels containing “ sp.” and empty, unknown or unclassified names. Of the 216 records assigned to Holothuroidea, 169 shared accession numbers with the original collection and another 18 with the additional panel when we disregarded version numbers.

**Table S5.** Matches in the MIDORI2 mitochondrial 16S (lrRNA) library. Each cell gives target / non-target counts for 216 sea cucumber and 118,998 other species labels. Mismatch limits apply to each primer.

| Assay | Exact | ≤1 mismatch | ≤2 mismatches |
|---| ---: | ---: | ---: |
| 16S SD | 0 / 0 | 26 / 0 | 153 / 2 |
| 16S SD5 | 6 / 0 | 87 / 0 | 179 / 3 |
| 16S LD | 30 / 0 | 70 / 0 | 115 / 45 |
| hol.11 | 140 / 1 | 190 / 1,267 | 193 / 49,352 |
| Holo3 | 166 / 423 | 199 / 6,370 | 202 / 34,148 |

### Distribution of mismatches in the SD pair

We searched the homologous region and 15 bases on either side for the best ungapped match. Numbering positions from the 5′ end, we found mismatches in the SD forward primer at position 1 in 138 of 174 representatives and at position 2 in 100. The reverse primer mismatched 126 representatives at position 9. A record could have mismatches at several positions.

## S4 Barcode sharing in the 16S reference panel

**Table S6.** Distinct 16S barcodes and their taxonomic assignments at the species, genus and family levels.

| Assay | Records | Species | Genus | Family | Sharing |
|---| ---: | ---: | ---: | ---: | ---: |
| 16S S | 1,176 | 371/379 | 377/379 | 379/379 | 15/111 |
| 16S SD | 1,255 | 417/427 | 424/427 | 427/427 | 19/134 |
| 16S SD5 | 1,351 | 480/490 | 487/490 | 490/490 | 19/158 |
| 16S LD | 564 | 338/346 | 345/346 | 346/346 | 15/99 |
| hol.11 | 1,351 | 516/525 | 522/525 | 525/525 | 18/164 |
| Holo3 | 1,398 | 507/518 | 515/518 | 518/518 | 21/174 |

At each rank, the numerator counts distinct barcodes associated with a single name. The denominator counts all distinct barcodes with an assignment at that rank. “Sharing” gives the fraction of species sharing a barcode with at least one other species. Each row includes all eligible matches with up to two mismatches per primer. Table 4 restricts the comparison to 455 accessions matched by all five sets in Fig. 2.

### Barcode comparisons on common accessions

Among the 455 accessions, the same seven species pairs shared barcodes with SD, SD5 and LD (Table 4 and Data S1, shared_pairs.csv). In a separate comparison of SD5 and Holo3, both sets grouped their 1,351 common accessions into the same 490 groups of identical barcodes. The SD5 barcode extended six bases beyond the Holo3 barcode at one end and five at the other.

### A barcode shared between genera

One SD5 barcode occurred in 55 records of *Isostichopus badionotus* and in a single record of *Stichopus horrens* (MN128376.1) in the archived data. Yang et al. (2019) identified the corresponding specimen (voucher 2019011412) as *Stichopus variegatus*. Drake et al. (2021) listed the same accession as *S. horrens*.

We used the archived names in the main analysis. Excluding MN128376.1 left 1,350 records representing 158 species names. The fraction of barcodes associated with one name rose from 480/490 (98.0%) to 481/490 (98.2%). The fraction of species sharing a barcode fell from 19/158 (12.0%) to 17/158 (10.8%).

### Sequence identity matrices and representative sequences

Data S1 contains sequence identity matrices for the 16S and 12S regions and for barcodes matched by six 16S primer sets. For whole regions we counted single gaps as differences and omitted double gaps. For barcodes we omitted positions with a gap in either sequence.

The 31 sequences shown in Fig. 1 represent all 21 families in the 174-species panel. Figure 3 shows one unambiguous SD5 barcode per matched representative. We labelled families with at least two species and at least 8% of the matches in an order. For orders with four or fewer matches, we labelled every family.

For Fig. S2, we selected sequences within families according to the number of unambiguous bases at 12S positions 200–756, favouring more complete records. Where possible, we added species from other genera until each order had at least four representatives. We calculated nucleotide frequencies across all 90 records and used AB525437.1 to define the coordinates.

## S5 Order-level coverage

![Order-level comparison](figures/FigS1.png)

**Fig. S1.** Coverage of sea cucumber orders by six 16S primer sets. Panels A, B and C show exact matches, up to one mismatch and up to two mismatches per primer, respectively. S is the non-degenerate short pair. The full panel includes eight representatives with incomplete hol.11 binding sites. Data S1 lists counts by order and mismatch limit.

## S6 12S primer positions and nucleotide frequencies

![12S primer positions and nucleotide frequencies](figures/FigS2.png)

**Fig. S2.** Positions of the four MiCucumber 12S regions in *Apostichopus japonicus* (AB525437.1). Arrows indicate forward (F) and reverse (R) primer sites. The 30 sequences shown represent 21 families across seven orders. Colours indicate the frequency of each nucleotide at that position among all 90 records. The denominator includes gaps, so frequencies can decline towards the ends of partial sequences. White denotes gaps or ambiguous bases.
