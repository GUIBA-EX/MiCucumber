# MiCucumber project files

- `README.md` and `README.zh-CN.md` introduce the current working revision.
- `sequences/all_testing_primers.fasta` and `sequences/all_testing_primers.csv` contain the complete set of 29 baseline pairs, three lineage supplements and five SD5 assignments. `sequences/detailed_assays.fasta` contains 12 entries for four formulations. Download [SD](sequences/SD.fasta) or [SD5](sequences/SD5.fasta) separately. `sequences/all_markers.fasta` and the marker tables retain the earlier released catalogue.
- `figures/MiCucumber_overview_current.png` is the current README banner.
- `publications/submission/` holds the revised manuscript, supplementary material, figures and editable-document build script. The files directly under `publications/` are the published v1.8 preprint and its build metadata.
- `results/complementarity/`, `results/specificity/` and `results/resolution/` contain earlier results and inputs. In those legacy matching tables, 16S SD includes the former Dendrochirotida supplement. Use [the December comparison](results/comparison_202612/README.md) for current SD and SD5 results.
- `scripts/review/` contains the analysis scripts and execution instructions. `scripts/check_review.py` checks the current working revision.
- `report.html`, `results/`, `markers/`, `reproducibility/`, `archive/` and `docs/` also contain the earlier report, frozen v1.8 source data and earlier analyses. `SHA256SUMS.json` is the v1.8 manifest; use `publications/submission/SHA256SUMS_revision.txt` for the current working revision.
- `work/review/` contains local downloaded databases, generated alignments and intermediate files. It is excluded from Git. MIDORI2 release details and checksums are recorded in `results/specificity/manifest.json`.
- `CITATION.cff`, `CITATION.bib` and the published-release link identify v1.8. The current manuscript is a working revision.

The December comparison in [results/comparison_202612](results/comparison_202612/README.md) adds Holo3, comparable-site and shared-accession analyses, name sensitivity and the long-reference check. The older by_order.csv retains the 283-record COI screen. Use the December table for the 274-record comparison. Fig. 2 reports target and non-target matches. Supplementary Fig. S6 contains the order panels.

The December directory includes updated alignments for SD, SD5, hol.11 and Holo3. The results/visualization directory provides the remaining alignments and the ordinary 16S S comparison.
