"""Render the GitHub landing page from the current manuscript. Run after editing the paper."""
from pathlib import Path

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
    article = "\n\n".join(
        block for block in article.split("\n\n")
        if not (block.startswith("**Previous presentation.**") and "P-45" in block)
    )
    return "**English** · [简体中文](README.zh-CN.md)\n\n" + header + """[PDF](publications/submission/MiCucumber_revision.pdf) · [Word](publications/submission/MiCucumber_revision.docx) · [Source](publications/submission/MiCucumber_revision.md) · [Supporting Information](publications/submission/Supplementary.pdf) · [Data S1](Data_S1/) · [Cite this revision](publications/submission/MiCucumber.bib)

**Primers** · [Pairs and lengths](Data_S1/sequences/MiCucumber_pairs_with_spans.csv) · [FASTA](Data_S1/sequences/all_testing_primers.fasta) · [CSV](Data_S1/sequences/all_testing_primers.csv) · [SD](Data_S1/sequences/SD.fasta) · [SD5](Data_S1/sequences/SD5.fasta)

**Contents** · [Abstract](#abstract) · [Introduction](#1-introduction) · [Methods](#2-materials-and-methods) · [Results](#3-results) · [Discussion](#4-discussion) · [Conclusions](#5-conclusions) · [References](#references) · [Project resources](#project-resources)

## Abstract
""" + article.rstrip() + """

---

## Project resources

[Full results](Data_S1/results/comparison_202612/) · [Overlap and sensitivity](Data_S1/results/revision/) · [Shared species pairs](Data_S1/results/revision/shared_pairs.csv) · [Reference matrices](Data_S1/figures/reference_matrices/)

[A3 maps](publications/submission/MiCucumber_positions_A3.pdf) · [Heatmaps by order](publications/submission/figures/Fig3_by_order.pdf) · [Supporting Information in Word](publications/submission/Supplementary.docx)

Run `python3 scripts/check_review.py` and `python3 scripts/check_december.py` from the repository root. See [Data S1](Data_S1/README.md) for reproducibility instructions and [publications](publications/) for document sources and the archived preprint.

[File index](PROJECT_FILES.md) · [Citation for v1.8](CITATION.cff) · [Copyright](COPYRIGHT.md)
"""


if __name__ == "__main__":
    page = ROOT / "README.md"
    page.write_text(render())
