# MiCucumber

## Current working preprint · 27 December 2026

**MiCucumber, a set of mitochondrial PCR primers for metabarcoding environmental DNA from sea cucumbers: in silico coverage of 166 species across six orders**

Fei Xia · The University of Tokyo · [Working preprint citation](submission/MiCucumber.bib)

| Document | PDF | Word | Source |
|---|---|---|---|
| Main text | [Read](submission/MiCucumber_revision.pdf) | [Edit](submission/MiCucumber_revision.docx) | [Markdown](submission/MiCucumber_revision.md) |
| Supporting Information S1 | [Read](submission/Supplementary.pdf) | [Edit](submission/Supplementary.docx) | [Markdown](submission/Supplementary.md) |

[Data S1](../Data_S1/) · [Primer pairs](submission/supplementary_primers.csv) · [All figures](submission/figures/) · [16S and 12S maps, A3](submission/MiCucumber_positions_A3.pdf) · [Order-level heatmaps](submission/figures/Fig3_by_order.pdf)

This preprint uses a journal-style layout. The article combines a full-width abstract, justified columns and full-width tables. The large maps and heatmaps retain A3 pages. The preprint has not been peer reviewed.

### Rebuilding the working documents

Run the following from `publications/submission/` with Pandoc, Python 3, python-docx, Pillow, pypdf, LibreOffice and Times New Roman installed. The build directories are ignored. Inspect pagination and the positions of the five figures before replacing a checked copy. Page breaks can vary with the installed fonts.

```sh
python3 build_docx.py
soffice -env:UserInstallation="file://$PWD/profile" --headless --convert-to 'pdf:writer_pdf_Export:{"UseLosslessCompression":{"type":"boolean","value":"true"},"ReduceImageResolution":{"type":"boolean","value":"false"}}' --outdir docs docs/*.docx
python3 build_pdf.py
```

The editable files go to `docs/`. PDFs in `vector/` use the PDF figures in place of the embedded previews. From the repository root run `python3 scripts/check_review.py` and `python3 scripts/check_december.py` to verify the working revision and `shasum -a 256 -c publications/submission/SHA256SUMS_revision.txt` to verify file digests.

## Archived preprint

**Preprint v1.8 · 11 November 2026**

Xia, F. (2026). *MiCucumber: in silico design and evaluation of mitochondrial primers for sea cucumber (Holothuroidea) eDNA metabarcoding*. Computational preprint v1.8. [Tagged PDF](https://github.com/GUIBA-EX/MiCucumber/blob/preprint-v1.8/publications/MiCucumber_preprint.pdf).

[Local PDF](MiCucumber_preprint.pdf) · [Markdown](MiCucumber_preprint.md) · [Baseline FASTA](../sequences/all_markers.fasta) · [SD figure](../figures/base_matching_SD-Dendrochirotida.svg) · [LD figure](../figures/base_matching_LD-Elasipodida.svg) · [CFF](../CITATION.cff) · [BibTeX](../CITATION.bib)

The preprint reports earlier comparisons. Its common 16S panel contains 151 species. The working revision uses a different panel and scoring procedure. The citation files refer to the archived preprint only.

For read-only checks, run `python3 publications/check_preprint.py` and `python3 scripts/check_publication.py` from the repository root. Both require Poppler's `pdftotext`. The second also requires [pypdf](requirements-preprint.txt). The scripts compare the files against the saved provenance and validation reports without rewriting them.
