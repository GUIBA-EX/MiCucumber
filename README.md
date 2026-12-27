# MiCucumber, a set of mitochondrial PCR primers for metabarcoding environmental DNA from sea cucumbers: in silico coverage of 166 species across six orders

**Fei Xia** · The University of Tokyo · xf@g.ecc.u-tokyo.ac.jp · [English](README.md) · [简体中文](README.zh-CN.md)

**Working preprint · 27 December 2026** · [PDF](publications/submission/MiCucumber_revision.pdf) · [Word](publications/submission/MiCucumber_revision.docx) · [Source](publications/submission/MiCucumber_revision.md) · [Supporting Information](publications/submission/Supplementary.pdf) · [Data S1](Data_S1/) · [Cite this revision](publications/submission/MiCucumber.bib)

MiCucumber comprises 17 primer pairs for sea cucumber environmental DNA. The nine 16S pairs span five size classes (XS–XL) and the eight candidate 12S pairs span four (XS–L). Tables 1 and 2 list 42 named entries representing 39 distinct sequences.

[Primer pairs and product lengths](sequences/MiCucumber_pairs_with_spans.csv) · [FASTA](sequences/all_testing_primers.fasta) · [CSV](sequences/all_testing_primers.csv) · [A3 maps](publications/submission/MiCucumber_positions_A3.pdf) · [Heatmaps by order](publications/submission/figures/Fig3_by_order.pdf)

## International testing

We invite researchers worldwide to compare S, [SD](sequences/SD.fasta) and [SD5](sequences/SD5.fasta) on the same samples. S is a non-degenerate pair and SD is a degenerate pair. SD5 combines SD with three additional primers. All three sets flank the same short 16S barcode. Section 4.1 describes the proposed comparisons. Collaborations with taxonomists and museums can help link local species records to voucher specimens.

## Reference matches

Counts are cumulative at zero, one and two mismatches per primer. The full panel includes seven orders. The common panel excludes eight records with incomplete binding sites for a comparator. S was assessed for target matches only. Results are computational predictions.

| 16S set | Full panel (174) | Common panel (166) | Non-target labels (118,998) |
|---|---:|---:|---:|
| S | 5 / 26 / 110 | 5 / 26 / 109 | Not screened |
| SD | 0 / 24 / 130 | 0 / 24 / 127 | 0 / 0 / 2 |
| SD5 | 5 / 84 / 158 | 5 / 84 / 155 | 0 / 0 / 3 |
| LD | 29 / 66 / 99 | 29 / 64 / 92 | 0 / 0 / 45 |
| SD5 or LD | 31 / 111 / 166 | 31 / 109 / 158 | 0 / 0 / 48 |

At the one-mismatch limit, S and SD shared four species. SD5 covered all 24 SD matches and 24 of the 26 S matches. With two mismatches allowed, the separate SD5 and LD searches together covered 166 of 174 species across six orders. Seven of the eight species added by LD belonged to Elasipodida. Neither search matched the five Apodida. Excluding the first 5′ base from SD5 scoring raised non-target matches from three to 261.

Of 490 distinct SD5 inserts, 480 occurred under one name. Nineteen of 158 species shared an insert. The [paired comparison](results/revision/shared_pairs.csv) on 455 accessions identified the same seven pairs of species with shared inserts for SD, SD5 and LD.

[Full results](results/comparison_202612/) · [Overlap and sensitivity](results/revision/) · [Reference matrices](Data_S1/figures/reference_matrices/)

![Figure 2. Reference matches for five 16S primer sets](publications/submission/figures/Fig2.png)

## Reproducibility

Run `python3 scripts/check_review.py` and `python3 scripts/check_december.py` from the repository root. See [Data S1](Data_S1/README.md) for inputs, code and reproduction instructions. The [publication directory](publications/) includes layout sources and the earlier v1.8 preprint. The project was presented at the [2024 Japanese Coral Reef Society meeting](https://nissili.co.jp/cms/wp-content/uploads/2024/11/JCRS_NL103.pdf#page=8) as poster P-45.

[File index](PROJECT_FILES.md) · [Citation for v1.8](CITATION.cff) · [Copyright](COPYRIGHT.md)
