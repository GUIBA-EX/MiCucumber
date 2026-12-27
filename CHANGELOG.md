# MiCucumber changelog

## Repository layout

The active preprint, figures and supporting information live in `publications/`. Data S1 is the single source for sequence downloads, analysis inputs and results. [Previous layout and retired files](https://github.com/GUIBA-EX/MiCucumber/tree/02e3190f7fe85433d445d22d1d20807a41b6d479).

## Working revision · 27 December 2026

- Integrate the 16S and 12S preprint, editable supporting information, full-size maps and identity matrices. Preserve the archived v1.8 publication.
- Align the 17 baseline pairs, 42 identifiers and 39 unique sequences with Tables 1 and 2. Retire the superseded working tables and letter from the preprint directory.
- Add Data S1, panel-specific summaries, barcode sharing checks and a reproducible document build.
- Invite international comparisons of S, SD and SD5 with taxonomists and collections.

[Previous working revision](https://github.com/GUIBA-EX/MiCucumber/tree/d9f920800dfaacf6c5a5b88dc1e1f5f4bcdffc52)

## Preprint v1.8

- Compare 12S and COI on shared five-window and short-window species panels alongside the available panels.
- Add 16S species, genus and family resolution, exact positions of newly tolerated mismatches, and class-specific 12S and COI background counts.
- Reorganize the manuscript around candidate choice and synchronize the English and Chinese README, analysis tables and citations.

## Preprint v1.6

- Add the SD-Dendrochirotida and LD-Elasipodida supplemental pools with separate FASTA downloads.
- Record coverage, background screening, thermodynamic results and accession-level verification.
- Streamline both README editions and package the supplementary FASTAs in GitHub releases.

## Preprint v1.5 · 9 November 2026

- Add 0/1/2-mismatch diagnostics with and without terminal-three compatibility for all 29 released pairs.
- Add 15 primer-free identity matrices, taxonomic similarity distributions and paired-product length distributions.
- Validate 87 released scores, 1,578 independently matched threshold flags and 465 sampled pairwise identities.
- Integrate the diagnostic analyses into the formal manuscript/PDF, bilingual README and source-generated Tables 8–9; retain all primer sequences.
- Remove the Computational assistance section.

## Preprint v1.4 · 9 November 2026

- Integrate six verified studies on sea-cucumber barcoding, molecular taxonomy, product identification and low-degeneracy COI primer design.
- Expand manuscript context and discussion and synchronize the bilingual README reference lists.


## Preprint v1.3 · 9 November 2026

- Synchronize the manuscript and PDF with the adopted 145 bp COI XS/XSD assays.
- Generate and validate Tables 1–7 directly from the released CSV files.
- Synchronize marker-position figures, provenance, citation metadata and release checksums.
- Align the 12S coverage priority with XLD and clarify background-record units, concentration scenarios and coordinate conventions.


Adopt order-balanced taxon detection including Apodida as the primary coverage metric. Select SD-T10, MD-T4, LD-T7 and XLD-T8 as current SD, MD, LD and XLD; retain XS. Update bilingual documentation, canonical sequences, raw evidence and base matching. Frozen baseline evidence remains available. All four selected pairs retain the ordinary/A/B endpoints.

# XS integration · 2026-10-25

Add MiCucumber-XS, its frozen references, independent scan, base matching and five-region overview. Synchronize bilingual README, current sequences, metrics and reference coordinates. XS background trade-offs remain explicit.

# 2026-10-25

Retain SD, MD and LD enhancements under fixed shared coordinates; keep XLD and all ordinary variants unchanged. Simplify bilingual documentation around one D portfolio per length.

# Shared coordinates for all variants

- Jointly select identical F/R intervals for ordinary, A, B and D in S/M/L/XL.
- Recompute full-sequence metrics and plots; preserve S-original.
- Update common spans to 226/245/302/396 bp and report coverage trade-offs.

# Terminal-constrained comparison

- Allow 3′-terminal IUPAC degeneracy, testing every actual variant.
- Apply the MiUrchin terminal and two-concentration thermodynamic rules.
- Independently verify 11,200 target states and 32 background accession sets.
- Publish all current sequences, actual-coordinate and base-matching diagrams, bilingual documentation and reproduction sources.
- Explicitly retain losses in degenerate exact matching, low XL coverage and relaxed-model background risks.

# 更新记录 / Changelog

## 2026-10-24

- 按相同结构整合中英文README，统一结果表、图示说明与文档导航；补齐中文版命名及文件索引，修正参考数据来源入口。
- Consolidated both READMEs with parallel result tables, figure descriptions and navigation; added Chinese naming and file-index pages and corrected reference-data links.

- 顶部插画使用SD/S/SA/SB、MD/M/MA/MB、LD/L/LA/LB、XLD/XL/XLA/XLB。
- 当前简并方案每个区域仅保留单对；普通方案保留单对及A/B组合。
- 同步修正双语README、方法、复现说明、文件索引和结果报告。
- 匹配数据、序列及数值保持不变。

Updated the illustrated header and all current documentation to use the same primer names. Each region retains one degenerate pair and single or A/B nondegenerate options. Sequence and matching results are unchanged.
