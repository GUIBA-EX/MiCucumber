# Data S1 | MiCucumber mitochondrial primer catalogue and reference comparisons

This directory contains inputs, accession-level results and analysis code. Archived tables can be checked offline. The original MIDORI2 source files are needed only for fresh background searches. Use a writable copy for reruns because several commands replace tables.

## Offline check

Open a terminal in the directory containing this README. The verification script uses the Python standard library.

```sh
python3 scripts/check_data.py
```

Run this on the unmodified distribution. It verifies SHA-256 digests for every distributed file except the manifest itself, compares paired and individual sequences, reconstructs counts from the saved calls, and checks shared groups and other echinoderm totals. Repeating analyses can change file checksums even when the counts agree.

## Primer sequences in Tables 1 and 2

The files `sequences/MiCucumber_XS-XL.fasta` and `sequences/MiCucumber_XS-XL.csv` list the 42 retained identifiers and the original 5′–3′ sequences. The catalogue includes 17 baseline pairs, five entries for the SD5 formulation and three lineage supplements. Some sequences have more than one role. The length classes run from XS to XL for 16S and from XS to L for 12S. The catalogue therefore has 39 distinct sequence strings. Table 1 spans on AB525437.1 are included in `sequences/MiCucumber_pairs_with_spans.csv`. The small files used by the analysis scripts omit the shared MiCucumber prefix. These files describe the same primer sequences.

## Contents and definitions

- `sequences/baseline_pairs.csv` lists 17 baseline pairs. `sequences/all_testing_primers.csv` and its FASTA counterpart contain 42 identifiers for 39 distinct IUPAC strings. SD is one degenerate pair. SD5 includes both SD primers and three additional oligonucleotides. The three focal 16S formulations are in `sequences/detailed_assays.fasta`. The 16S LD formulation includes the Elasipodida supplement. The legacy trio is a sensitivity control. This package evaluates the selected sequences and excludes the exploratory candidate search.
- `reproducibility/frozen/target.fasta` contains the 1,848 mitochondrial 16S records and retains GenBank accession versions. The 16S selection audit and alignment are in `results/species_qc/`. The 31 additional 16S records in `results/external_panel/` and the background screen informed selection. The starting insert tables are in `results/resolution/`.
- `results/comparison_202612/` contains the current results. In `membership.csv`, a value of 1 in e0, e1 or e2 means a linked full-length match allowing up to zero, one or two mismatches per primer respectively. The 174-record 16S set includes eight records missing the complete hol.11 footprint. The 166-record set requires all binding regions. See `by_order.csv`, `external_membership.csv`, `overlap.csv` and `sd_sensitivity.csv` for summaries and contrasts.
- MIDORI2 hits for SD, SD5 and Holo3 are in the comparison directory. Those for 16S LD and hol.11 are in `results/specificity/midori_hits.csv`. Combined summaries are in `midori_summary.csv` and `midori_1200.csv` in the comparison directory. Counts refer to species labels. Reference records can be incomplete. Hits do not measure environmental read fractions.
- `results/additional/` provides the counts for the other echinoderm classes and checks accession overlap between MIDORI2 and the 16S panels. The comparison in Table 4 uses 455 accessions held in common across five 16S formulations. The separate pairwise comparison in Supporting Information S1 uses 1,351 accessions.

## Evidence for Tables 3 and 4 and the supplementary analyses

Run `python3 scripts/review_summary.py` to rebuild the five tables in `results/revision/` from the archived calls. This script uses only the standard library. It performs no new searches.

- `counts.csv` gives target counts by panel, the intersection and union of separate SD5 and LD searches, and additional species by order. Background counts refer to the same 118,998 MIDORI2 non-target labels in both panels. NA means no equivalent screen for S. Limits apply to each primer.
- `short_comparison.csv` gives paired 0/1 calls for S, SD and SD5 on each of the 174 representatives. Sum the product of any two columns within a limit to obtain their overlap.
- `additional.csv` groups the 31 additional records by exact archived species-name overlap. These records contributed to selection.
- `name_sensitivity.csv` compares the complete SD5 data with a single omission for Section S4. Original and accepted names are in `results/species_qc/sequence_audit.csv`. Published names and voucher information are in Section S4. None of the records was relabelled.
- `shared_pairs.csv` lists the species pairs sharing an insert on the fixed set of 455 accessions. Counts for all available records by assay appear in `results/comparison_202612/resolution.csv` and `species_sharing.csv`.

### Selection history

The retained components are in `sequences/SD5.fasta`. Section S2 describes the selection criteria. The full exploratory candidate list and search log were not archived. The post-selection comparisons in `results/comparison_202612/sd_sensitivity.csv` cover component omissions, the earlier three-primer combination and alternative scoring of the terminal base. The number of hits in the full target panel differs from the count of target labels in MIDORI2. Table 3 uses the full panel for targets and MIDORI2 for non-targets only.

## Software for full reruns

Use Python 3.12 with Biopython 1.87, Cutadapt 5.0 and primer3-py 2.4.0. Install MAFFT 7.526 separately for the representative alignments. The commands below assume a POSIX shell, an isolated Python environment and the root directory of Data S1. Keep Python assertions enabled. By default the scripts find cutadapt and mafft on PATH. The CUTADAPT and MAFFT environment variables can specify other executable locations.

```sh
python3 -m pip install -r requirements.txt
cutadapt --version
mafft --version
mkdir -p downloads
```

## Representative panels and inserts

These commands use the included sequences and frozen taxonomy tables. They need no external reference downloads.

```sh
python3 scripts/review/compare.py panels
python3 scripts/review/insert_audit.py
python3 scripts/review/thermo.py
python3 scripts/review/mismatch_positions.py
```

The first two commands regenerate panel calls, SD and SD5 inserts, Holo3 inserts, shared groups, resolution summaries and representative alignments in `results/comparison_202612/`. The fixed insert tables for remaining comparators are used for reconciliation. Intermediate files go to `work/review/december/`. The two optional checks write `work/review/oligo_tm.csv` and `work/review/sd_position_mismatch.csv`. Compare them with the files of the same names in `results/complementarity/`.

## MIDORI2 background and accession overlap

Download `MIDORI2_GB273_SINTAX.zip` from [MIDORI2 GB273](https://doi.org/10.5281/zenodo.22685701) to `downloads/`. The following commands extract the compressed lrRNA member specified in `results/specificity/manifest.json`, verify its SHA-256 digest and save it to `work/review/midori/`.

```sh
python3 - <<'PY'
import hashlib, json, zipfile
from pathlib import Path
out = Path("work/review/midori")
out.mkdir(exist_ok=True, parents=True)
with zipfile.ZipFile("downloads/MIDORI2_GB273_SINTAX.zip") as archive:
    for row in json.loads(Path("results/specificity/manifest.json").read_text()):
        payload = archive.read(row["member"])
        assert hashlib.sha256(payload).hexdigest() == row["sha256"]
        (out / Path(row["member"]).name).write_bytes(payload)
PY
python3 scripts/review/compare.py background
python3 scripts/review/length_check.py
python3 scripts/review/sd_sensitivity.py
python3 scripts/review/echinoderm_audit.py . results/additional
```

The first three review scripts write updated summaries and component comparisons to `results/comparison_202612/`. The audit uses the standard library and can also run separately on the saved hits once the original lrRNA member is available. It counts the four other echinoderm classes, pools them, and quantifies source overlap by accession stem and accession.version. The all-length set includes partial sequences. A length of at least 1,200 bp does not ensure that both sites are covered.

## Figures and archived matrices

The [versioned MiCucumber project](https://github.com/GUIBA-EX/MiCucumber/tree/d9f920800dfaacf6c5a5b88dc1e1f5f4bcdffc52) supplies the primer catalogue, initial reference calls and baseline figures.

- Figure 1 preserves the original 16S alignment overview. See `figures/Fig1_representatives.csv` for its 31 rows.
- Figure 2 uses the common panel of 166 in `results/comparison_202612/by_order.csv` and non-target counts in `midori_summary.csv`.
- Figure 3 uses the 158 SD5 matches on the full 174-species panel. Its inputs are `SD5_matrix_aligned.fasta` and `sd5_matrix_index.csv`. The six-page detail file uses identical matrices and the same 50–100% scale. The graphical conventions for family and genus boxes follow [McCartin et al. (2024), Figure 3](https://doi.org/10.7717/peerj.18607/fig-3).
- Figure S1 shows percentage matches by order for six formulations in the full 174-species 16S panel.
- Figure S2 shows the four 12S windows and the nucleotide frequencies calculated across the 90 original records in `markers/12S/`. The alignment includes AB525437.1 for coordinates only. Accession labels, taxonomic assignments and representative rows are preserved. Plot labels are in `markers/12S/plot_labels.csv`. The column range on the reference is 340–815. The original ranking interval of 200–756 is retained. Gaps and ambiguous calls contribute to the denominator and appear in white.
- Three additional plots in `figures/reference_matrices/` show the five 16S size classes, four 12S size classes and six 16S formulations. Window matrices count single gaps as differences and skip double gaps. Matched-insert matrices exclude gaps pairwise. The 12S plots use the original scores and labels archived in `results/visualization/windows/`. The 16S insert plots use the saved alignments and the original family and genus ordering.

To draw Figures 2, 3, S1 and S2, the single-order panels and the supplementary 12S and 16S matrix plots, run the following in this directory. The original rendering used Matplotlib 3.11.0 and Arial on macOS. The 16S window plot is provided in its original form.

```sh
python3 -m pip install matplotlib==3.11.0
python3 scripts/draw_coverage.py . ../regenerated
python3 scripts/draw_heatmaps.py . ../regenerated
python3 scripts/draw_windows.py ../regenerated
python3 scripts/draw_window_identities.py ../regenerated
python3 scripts/draw_insert_matrices.py ../regenerated
```
