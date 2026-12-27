"""Render the GitHub landing page from the current manuscript. Run after editing the paper."""
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "publications/submission"


def render():
    source = (SUB / "MiCucumber_revision.md").read_text()
    header, article = source.split("## Abstract\n", 1)
    header = "\n\n".join(
        block for block in header.split("\n\n")
        if not block.strip("* ").casefold().startswith("working preprint,")
    )
    article = article.replace("](figures/", "](publications/submission/figures/")
    return header + """[简体中文项目简介](README.zh-CN.md) · [PDF](publications/submission/MiCucumber_revision.pdf) · [Word](publications/submission/MiCucumber_revision.docx) · [Source](publications/submission/MiCucumber_revision.md) · [Supporting Information](publications/submission/Supplementary.pdf) · [Data S1](Data_S1/) · [Cite this revision](publications/submission/MiCucumber.bib)

**Primers** · [Pairs and lengths](sequences/MiCucumber_pairs_with_spans.csv) · [FASTA](sequences/all_testing_primers.fasta) · [CSV](sequences/all_testing_primers.csv) · [SD](sequences/SD.fasta) · [SD5](sequences/SD5.fasta)

**Contents** · [Abstract](#abstract) · [Introduction](#1-introduction) · [Methods](#2-materials-and-methods) · [Results](#3-results) · [Discussion](#4-discussion) · [Conclusions](#5-conclusions) · [References](#references) · [Project resources](#project-resources)

## Abstract
""" + article.rstrip() + """

---

## Project resources

[Full results](results/comparison_202612/) · [Overlap and sensitivity](results/revision/) · [Shared species pairs](results/revision/shared_pairs.csv) · [Reference matrices](Data_S1/figures/reference_matrices/)

[A3 maps](publications/submission/MiCucumber_positions_A3.pdf) · [Heatmaps by order](publications/submission/figures/Fig3_by_order.pdf) · [Supporting Information in Word](publications/submission/Supplementary.docx)

Run `python3 scripts/check_review.py` and `python3 scripts/check_december.py` from the repository root. See [Data S1](Data_S1/README.md) for reproducibility instructions and [publications](publications/) for document sources and the archived preprint.

[File index](PROJECT_FILES.md) · [Citation for v1.8](CITATION.cff) · [Copyright](COPYRIGHT.md)
"""


if __name__ == "__main__":
    page = ROOT / "README.md"
    page.write_text(render())
    manifest = SUB / "SHA256SUMS_revision.txt"
    entries = manifest.read_text().splitlines()
    index = next(i for i, line in enumerate(entries) if line.endswith("  README.md"))
    entries[index] = hashlib.sha256(page.read_bytes()).hexdigest() + "  README.md"
    manifest.write_text("\n".join(entries) + "\n")
