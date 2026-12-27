![MiCucumber](figures/MiCucumber_overview_current.png)

# MiCucumber: in silico design and evaluation of mitochondrial primers for sea cucumber eDNA metabarcoding

**Fei Xia** · The University of Tokyo · xf@g.ecc.u-tokyo.ac.jp · [English](README.md) · [简体中文](README.zh-CN.md)

[Working manuscript PDF](publications/submission/MiCucumber_revision.pdf) · [Manuscript source](publications/submission/MiCucumber_revision.md) · [All primers (FASTA)](sequences/all_testing_primers.fasta) · [All oligonucleotides (CSV)](sequences/all_testing_primers.csv) · [Supplementary table](publications/submission/supplementary_primers.csv)

[Editable manuscript](publications/submission/MiCucumber_revision.docx) · [Supplementary PDF](publications/submission/Supplementary.pdf) · [Primer pairs](publications/submission/ESM_1.xlsx) · [All oligonucleotides](publications/submission/ESM_2.xlsx) · [Fig. 1 A4](publications/submission/figures/Fig1_A4.pdf)

## Short 16S assays

[SD5 (2F + 3R)](sequences/SD5.fasta) is the five-oligonucleotide pool. [SD (1F + 1R)](sequences/SD.fasta) is the original degenerate pair. SD5 retains both SD primers and adds F29, R14 and R83. All six combinations target the same primer-free interval. The former Dendrochirotida supplement is retained separately as a historical control.

The [four detailed assays](sequences/detailed_assays.fasta) include 16S LD with the Elasipodida supplement and the COI LD pair. The full catalogue has 29 baseline pairs across 16S, 12S and COI, three lineage supplements and five SD5 assignments. Its 66 entries represent 61 distinct sequence strings. XS through XL denote length classes and D indicates degeneracy. [16S pairs](sequences/primer_pairs.csv) · [12S and COI pairs](markers/12S_COI/candidates.csv)

## Working preprint, 27 December 2026

The project was presented as [poster P-45 in 2024](https://nissili.co.jp/cms/wp-content/uploads/2024/11/JCRS_NL103.pdf#page=8). This revision compares MiCucumber with [hol.11](https://doi.org/10.56899/151.03.14) and [Holo3](https://doi.org/10.3897/arphapreprints.e227713) under a common computational protocol. The [archived v1.8 preprint](publications/MiCucumber_preprint.pdf) uses earlier panels and matching rules.

![Fig. 2. Common 16S panel and MIDORI2 non-target matches](publications/submission/figures/figure2_coverage.png)

### Matched 16S references

Each cell gives counts for exact matches, ≤1 mismatch and ≤2 mismatches per primer, in that order. Eight of the 174 representatives lack the complete hol.11 reverse site. All assays are evaluable for the remaining 166. Non-target counts use the longest sequence per species label in the separate MIDORI2 GB273 lrRNA database.

| Assay | Common panel (166) | Full panel (174) | Non-target labels (118,998) |
|---|---:|---:|---:|
| MiCucumber 16S SD | 0 / 24 / 127 | 0 / 24 / 130 | 0 / 0 / 2 |
| MiCucumber 16S SD5 | 5 / 84 / 155 | 5 / 84 / 158 | 0 / 0 / 3 |
| MiCucumber 16S LD | 29 / 64 / 92 | 29 / 66 / 99 | 0 / 0 / 45 |
| hol.11 | 122 / 161 / 163 | 122 / 161 / 163 | 1 / 1,267 / 49,352 |
| Holo3 | 144 / 164 / 166 | 150 / 172 / 174 | 423 / 6,370 / 34,148 |

At ≤1 mismatch per primer, SD5 retained all 24 SD matches and added 60. At ≤2, the SD5 and LD searches together matched 166 of 174 species. Neither matched the five Apodida. SD5 selection used 169 non-Apodida representatives, additional records and the MIDORI2 screen. Omitting the first 5′ base of every primer increased the number of non-target labels at ≤2 mismatches from 2 to 237 for SD and from 3 to 261 for SD5. These predictions depend on the matching rules and reuse screening data. [Component and 5′ sensitivity checks](results/comparison_202612/sd_sensitivity.csv)

The ordinary S pair matched 5, 26 and 110 of 174. COI LD matched 10, 58 and 118 of 274 on a separate panel and none of the 242,622 non-target COI labels.

**Shared barcodes.** SD5 and Holo3 yielded unambiguous inserts on 1,351 shared accessions from 158 species. Both grouped the records into the same 490 sets. The extra 11 bases of the SD5 insert did not split any group. SD and Holo3 also gave identical groups on their own intersection of 1,255 records (427 groups).

[Analysis and reproduction](results/comparison_202612/README.md) · [Per-accession calls](results/comparison_202612/membership.csv) · [Shared records](results/comparison_202612/sd5_holo3_shared.csv) · [Order-level results](publications/submission/figures/FigS6.png) · [Insert identity](publications/submission/figures/figure3_identity.png) · [Primer positions](publications/submission/figures/figure1_positions.png)

## Sequences of the four detailed assays

Sequences are written 5′→3′. Each row is an assignment within one assay.

| Assay | Oligonucleotide | Sequence |
|---|---|---|
| 16S SD | F | `TAAGAAAGACGARAAGACCCTRTC` |
| 16S SD | R | `GAGAAGATGACGCTGTTATCCCTR` |
| 16S SD5 | F0 | `TAAGAAAGACGARAAGACCCTRTC` |
| 16S SD5 | F29 | `TCAGAAAGACGAGAAGACCCTGTC` |
| 16S SD5 | R0 | `GAGAAGATGACGCTGTTATCCCTR` |
| 16S SD5 | R14 | `AGGAGATGACGCTGTTATCCCTG` |
| 16S SD5 | R83 | `TTAAAGGAGATTACGCTGTTATCCCTG` |
| 16S LD | F | `AGACTTGTATGAAYGGCRAAACMT` |
| 16S LD | F-Elasipodida | `AAACTAGTATGAATGGCTTTTCAT` |
| 16S LD | R | `CGCTGTTATCCCTGCRGT` |
| COI LD | F | `AAAATGCGAACYCCAGGARTWAC` |
| COI LD | R | `GGTTCTTGCTTWCCTCTRTARTG` |

## Reference-insert resolution

At the species level, 417/427 distinct 16S SD inserts, 480/490 SD5 inserts, 338/346 16S LD inserts and 666/683 COI LD inserts carried one species label in the evaluated reference records. Holo3 yielded 507/518 on its complete set. See [rank-specific results](results/comparison_202612/resolution.csv) and [shared sequences](results/comparison_202612/collisions.csv).

<details>
<summary>Baseline 16S pairs without lineage supplements</summary>

| 16S | F (5′–3′) | R (5′–3′) |
|---|---|---|
| XS | `AACTTTGGTTGGGGYAAC` | `TTTCCCCAATCCAACATCGA` |
| S | `CCAGAAAGACGAGAAGACCCTGTC` | `GAGGAGATAACGCTGTTATCCCTG` |
| SD | `TAAGAAAGACGARAAGACCCTRTC` | `GAGAAGATGACGCTGTTATCCCTR` |
| M | `AAACTTCTATTAACGTGAAGAA` | `GTTATCCCTGCGGTAACT` |
| MD | `AAACTTCTATTHAYGTGAAGAA` | `GTTATCCCTGCGGTAACT` |
| L | `AGACTCGTATGAACGGCAAAACCT` | `CGCTGTTATCCCTGCGGT` |
| LD | `AGACTTGTATGAAYGGCRAAACMT` | `CGCTGTTATCCCTGCRGT` |
| XL | `GGTCACGCCTGCCCAGTGGA` | `AAGATAACGCTGTTATCCCTGCGGTAACTT` |
| XLD | `GGTAACGCCTGCCCARTGGA` | `GAGATTACGCTGTTATCCCTGCGGTAACTD` |

</details>

<details>
<summary>Earlier comparisons and supplementary materials</summary>

[All baseline primer sequences and earlier mismatch gradients](publications/submission/supplementary_primers.csv) · [Supplementary information](publications/submission/Supplementary.pdf)

</details>

[Earlier methods (v1.8)](docs/METHODS.md) · [Copyright](COPYRIGHT.md) · [Citation for v1.8](CITATION.cff) · [Project files](PROJECT_FILES.md)
