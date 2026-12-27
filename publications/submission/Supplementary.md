# Supporting Information S1

**MiCucumber, a set of mitochondrial PCR primers for metabarcoding environmental DNA from sea cucumbers: in silico coverage of 166 species across six orders**

Fei Xia, The University of Tokyo, Japan. [xf@g.ecc.u-tokyo.ac.jp](mailto:xf@g.ecc.u-tokyo.ac.jp)

## S1 Reference selection and primer definitions

We checked 1,848 mitochondrial 16S records against the Global Biodiversity Information Facility and consulted NCBI Taxonomy for unresolved names. We excluded sequences with fewer than 100 unambiguous bases, more than 5% ambiguous bases or no evaluable window. From 1,506 eligible records, we selected one representative for each of 174 species across seven orders. We retained the other 1,332 for barcode comparisons.

Data S1 lists input sequences, accession versions and selection decisions. Search dates and queries are available for only part of the original collection.

Tables 1 and 2 list 17 pairs, three lineage-specific primers and five SD5 components. The LD set includes the Elasipodida forward primer. The Synallactida forward primer is an alternative (Table 2).

**Table S1.** Primer sequences and product lengths for the five sets compared in Fig. 2. Table 1 lists the non-degenerate pair S.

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

F and R denote forward and reverse primers, and F (Elas.) the Elasipodida supplement. The variant count indicates how many sequences each primer encodes. We estimated melting temperatures (Tm) with Primer3 at 50 nM oligonucleotide, 50 mM monovalent ions, 1.5 mM divalent ions and 0.6 mM dNTPs. Spans include both primers on the reference sequence AB525437.1. The comparator sequences follow [Manuputty et al. (2026, preprint, Table 3)](https://doi.org/10.3897/arphapreprints.e227713) and Licuanan and Matias (2022, Table 1).

## S2 Reference coverage and primer selection

**Table S2.** Binding sites and numbers of matches in the full, common and additional 16S panels.

| Assay | Forward site | Reverse site | Full (174) | Common (166) | Extra (31) |
|---| ---: | ---: | ---: | ---: | ---: |
| 16S S | 954–977 | 1156–1179 | 5/26/110 | 5/26/109 | 0/1/8 |
| 16S SD | 954–977 | 1156–1179 | 0/24/130 | 0/24/127 | 0/4/21 |
| 16S SD5 | 954–977 | 1156–1182 | 5/84/158 | 5/84/155 | 0/9/23 |
| 16S LD | 868–891 | 1152–1169 | 29/66/99 | 29/64/92 | 2/5/16 |
| hol.11 | 960–977 | 1209–1226 | 122/161/163 | 122/161/163 | 20/27/28 |
| Holo3 | 964–983 | 1151–1168 | 150/172/174 | 144/164/166 | 24/30/31 |

Positions start at 1 in the ungapped 16S sequence of AB525437.1. Triplets give counts for exact matches, ≤1 mismatch and ≤2 mismatches per primer. The SD5 reverse sites end at positions 1178 (R14), 1179 (R0) and 1182 (R83).

The common panel excludes seven Elasipodida and one Synallactida with incomplete hol.11 reverse sites (KM048323.1, MZ563445.1, MZ563446.1, MZ563447.1, MZ563448.1, MZ563451.1, MZ563452.1 and MZ563456.1).

For the additional panel, we excluded previously used accessions regardless of version, duplicates on either strand and exact contained fragments spanning ≥85% of the longer sequence. We kept one record per species and counted missing sites as non-matches. Sixteen names recurred from the full panel and 15 were new. At ≤1 mismatch, SD and SD5 matched 2/16 and 6/16 in the first group and 2/15 and 3/15 in the second. At ≤2, they matched 9/16 and 11/16 in the first group and 12/15 each in the second.

We fixed the SD 3′ boundaries and considered up to three primers and six variants per direction. We favoured coverage at zero or one mismatch, retention of legacy trio matches and fewer variant combinations. We also considered the 31 additional records and non-target matches. Several candidates gave similar counts. Data S1 documents the selected sets and component tests (Table S3). The full candidate list and search history are unavailable.

**Table S3.** Effects of primer composition and 5′ base scoring on reference matches.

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

The first three counts refer to the 174 target species. The last gives matches among 118,998 non-target labels at ≤2 mismatches per primer. “Omit first base” excludes the 5′ nucleotide of each primer from scoring. The legacy trio combines SD with the Dendrochirotida reverse primer in Table 2. R83 extends that primer by three bases at the 5′ end. “Shorter R83” uses the original primer. Removing a primer excludes all its variants.

## S3 Non-target matches and reference length

**Table S4.** Matches to other echinoderms and to MIDORI2 records at least 1,200 bp long.

| Assay | Other echinoderms | Long subset | Long targets | Long non-targets |
| --- | ---: | ---: | ---: | ---: |
| 16S SD | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 7 / 37 | 0 / 0 / 1 |
| 16S SD5 | 0 / 0 / 0 | 0 / 0 / 0 | 1 / 19 / 44 | 0 / 0 / 1 |
| 16S LD | 0 / 0 / 0 | 0 / 0 / 0 | 6 / 15 / 19 | 0 / 0 / 3 |
| hol.11 | 0 / 271 / 587 | 0 / 72 / 135 | 33 / 46 / 48 | 0 / 240 / 20,808 |
| Holo3 | 292 / 583 / 876 | 71 / 131 / 200 | 39 / 48 / 50 | 95 / 2,088 / 16,045 |

Triplets give counts at 0, ≤1 and ≤2 mismatches per primer. The 1,079 other echinoderm labels comprise 441 Asteroidea, 290 Ophiuroidea, 177 Crinoidea and 171 Echinoidea. The long subset includes all records ≥1,200 bp regardless of binding-site completeness. It contains 50 holothuroid and 33,551 non-target labels, including 210 other echinoderms. “Long subset” gives matches to these 210 labels.

We used the MIDORI2 GB273 SINTAX files of unique mitochondrial 16S sequences, which exclude bacterial ribosomal RNA. We removed numerical taxon suffixes and excluded labels containing “ sp.” along with empty, unknown or unclassified names. Of 216 records assigned to Holothuroidea, 169 shared unversioned accession numbers with the original collection and another 18 with the additional panel.

**Table S5.** Target and non-target matches in the MIDORI2 mitochondrial 16S (lrRNA) library. Each cell gives target / non-target counts among 216 holothuroid and 118,998 other species labels. Mismatch limits apply to each primer.

| Assay | Exact | ≤1 mismatch | ≤2 mismatches |
|---| ---: | ---: | ---: |
| 16S SD | 0 / 0 | 26 / 0 | 153 / 2 |
| 16S SD5 | 6 / 0 | 87 / 0 | 179 / 3 |
| 16S LD | 30 / 0 | 70 / 0 | 115 / 45 |
| hol.11 | 140 / 1 | 190 / 1,267 | 193 / 49,352 |
| Holo3 | 166 / 423 | 199 / 6,370 | 202 / 34,148 |

### Distribution of mismatches in the SD pair

We searched the homologous window and 15 flanking bases on either side for the best ungapped match. Counting from the 5′ end, the SD forward primer mismatched 138 of 174 representatives at position 1 and 100 at position 2. The reverse primer mismatched 126 representatives at position 9. Each record could contribute mismatches at several positions.

## S4 Barcode sharing in the 16S reference panel

**Table S6.** Associations between distinct 16S inserts and taxonomic names at three ranks.

| Assay | Records | Species | Genus | Family | Sharing |
|---| ---: | ---: | ---: | ---: | ---: |
| 16S S | 1,176 | 371/379 | 377/379 | 379/379 | 15/111 |
| 16S SD | 1,255 | 417/427 | 424/427 | 427/427 | 19/134 |
| 16S SD5 | 1,351 | 480/490 | 487/490 | 490/490 | 19/158 |
| 16S LD | 564 | 338/346 | 345/346 | 346/346 | 15/99 |
| hol.11 | 1,351 | 516/525 | 522/525 | 525/525 | 18/164 |
| Holo3 | 1,398 | 507/518 | 515/518 | 518/518 | 21/174 |

For each rank, the numerator counts distinct inserts with one name and the denominator counts all distinct inserts evaluable at that rank. Sharing gives the proportion of species sharing an insert with another species. Each row includes all eligible matches at ≤2 mismatches per primer. Table 4 compares the same 455 accessions across the five sets in Fig. 2.

### Comparisons on the same accessions

On the 455 common accessions, SD, SD5 and LD yielded the same seven pairs of species sharing a barcode (Table 4 and Data S1, shared_pairs.csv). SD5 and Holo3 grouped their 1,351 common accessions into the same 490 sets of identical inserts. SD5 extended six bases beyond Holo3 at one end and five at the other.

### Barcode sharing across two genera

One SD5 barcode occurred in 55 records of *Isostichopus badionotus* and in MN128376.1, listed as *Stichopus horrens* in the archived data. Yang et al. (2019) reported MN128376 as *Stichopus variegatus* and identified the voucher as 2019011412. Drake et al. (2021) listed the same accession as *S. horrens*.

We retained all records under their archived names in the main analysis. Omitting MN128376.1 left 1,350 records covering 158 species names. The proportion of barcodes associated with one name rose from 480/490 (98.0%) to 481/490 (98.2%). The proportion of species sharing a barcode fell from 19/158 (12.0%) to 17/158 (10.8%).

### Sequence identity matrices and representative sequences

Data S1 includes identity matrices for the 16S and 12S windows and the inserts matched by six 16S primer sets. Window comparisons count single gaps as differences and omit double gaps. Insert comparisons omit sites with a gap in either sequence.

The 31 examples in Fig. 1 represent all 21 families in the 174-species panel. Figure 3 includes one unambiguous SD5 insert for each matched representative. We labelled families that comprised at least two species and accounted for at least 8% of the matches within an order. In orders with four or fewer matches, we labelled every family.

For Fig. S2, we favoured sequences from each family with the most unambiguous bases at 12S positions 200–756. Where possible, we added species from other genera until each order had at least four representatives. We calculated base frequencies across all 90 records and used AB525437.1 solely to define coordinates.

## S5 Order-level coverage

![Order-level comparison](figures/FigS1.png)

**Fig. S1.** Species coverage by order for six 16S primer sets. Panels A, B and C show exact matches, ≤1 mismatch and ≤2 mismatches per primer, respectively. S denotes the non-degenerate short pair. The full panel includes eight representatives with incomplete hol.11 binding sites. Data S1 gives the counts by order and mismatch limit.

## S6 12S primer positions and nucleotide frequencies

![12S primer positions and nucleotide frequencies](figures/FigS2.png)

**Fig. S2.** Four 12S windows in *Apostichopus japonicus* (AB525437.1). Arrows mark forward (F) and reverse (R) primer sites. The 30 examples span 21 families and seven orders. Colours show the frequency of each displayed base among all 90 records at each position of the ungapped reference. Gaps count towards the denominator, so partial sequences can lower frequencies near the ends of the alignment. White indicates gaps or ambiguous bases.
