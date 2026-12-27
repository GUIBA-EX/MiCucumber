# MiCucumber manuscript

Fei Xia, The University of Tokyo, xf@g.ecc.u-tokyo.ac.jp

## Working revision, 27 December 2026

[Manuscript PDF](submission/MiCucumber_revision.pdf) · [Editable Word](submission/MiCucumber_revision.docx) · [Markdown](submission/MiCucumber_revision.md) · [Supplementary PDF](submission/Supplementary.pdf)

See the [matched-panel comparison](../results/comparison_202612/README.md), [Fig. 2](submission/figures/Fig2.pdf) and [order panels](submission/figures/FigS6.png). The working manuscript and its accompanying files are in [submission/](submission/). Use the methods and denominators in that manuscript when interpreting its results.

- [Online Resource 1](submission/ESM_1.xlsx) contains 29 baseline primer pairs and original panel summaries.
- [Online Resource 2](submission/ESM_2.xlsx) contains 66 named records for 61 distinct sequences. [SD](../sequences/SD.fasta) contains one forward and one reverse primer. [SD5](../sequences/SD5.fasta) contains two forward and three reverse primers.
- [Online Resource 3](submission/Supplementary.pdf) provides supplementary analyses and figures.
- [Fig. 1 A4](submission/figures/Fig1_A4.pdf) displays five 16S windows and [31 representatives](submission/figures/Fig1_representatives.csv).
- [Cover letter](submission/Cover_letter.docx) is an editable draft.

From the repository root, run `python3 scripts/check_review.py` and `python3 scripts/check_december.py` to check the working revision and `shasum -a 256 -c publications/submission/SHA256SUMS_revision.txt` to verify the delivered files. See [project files](../PROJECT_FILES.md), [review methods](../scripts/review/README.md) and [figure inputs](../results/visualization/).

Run `python3 scripts/render_submission_figures.py` with NumPy, Matplotlib and Pillow to regenerate the main figures and Figs. S5–S6. The renderer uses Arial when available. Run `python3 publications/submission/build_docx.py` with Pandoc and python-docx to rebuild the editable documents. Set REVIEW_LINES=1 for manuscript line numbers. Export the Word files to PDF and inspect pagination before replacing the checked PDFs.

## Archived preprint

**Preprint v1.8 · 11 November 2026**

Xia, F. (2026). *MiCucumber: in silico design and evaluation of mitochondrial primers for sea cucumber (Holothuroidea) eDNA metabarcoding*. Computational preprint v1.8. [Tagged PDF](https://github.com/GUIBA-EX/MiCucumber/blob/preprint-v1.8/publications/MiCucumber_preprint.pdf).

[Local PDF](MiCucumber_preprint.pdf) · [Markdown](MiCucumber_preprint.md) · [Baseline FASTA](../sequences/all_markers.fasta) · [SD figure](../figures/base_matching_SD-Dendrochirotida.svg) · [LD figure](../figures/base_matching_LD-Elasipodida.svg) · [CFF](../CITATION.cff) · [BibTeX](../CITATION.bib)

The preprint reports earlier comparisons. Its common 16S panel contains 151 species. The working revision uses a different panel and scoring procedure. The citation files refer to the archived preprint only.

For read-only checks, run `python3 publications/check_preprint.py` and `python3 scripts/check_publication.py` from the repository root. Both require Poppler's `pdftotext`. The second also requires [pypdf](requirements-preprint.txt). The scripts compare the files against the saved provenance and validation reports without rewriting them.
