# Reproducing the working preprint

Start with [the December comparison](../../results/comparison_202612/README.md). It uses the frozen repository inputs and the two MIDORI2 members specified below. Run the panel and archive checks before regenerating the documents. The current COI assignments include [accepted-name corrections](../../results/comparison_202612/taxonomy_changes.csv).

The current input for SD (one pair) and SD5 (five oligonucleotides) is [detailed_assays.fasta](../../sequences/detailed_assays.fasta). The [component sensitivity analysis](sd_sensitivity.py) checks the historical three-oligonucleotide formulation under its own label.

## Earlier review scripts

The following commands reproduce intermediate tables for the earlier working manuscript. The December comparison adds the common-panel comparison and Holo3 to these results. Read the retained WoRMS snapshot before any name query. The database is versioned and current taxonomy may have changed.

The scripts use the repository root and write intermediate files under `work/review/`. On Yasuda2, cutadapt 5.0 is available in `/home/yasuda2/miniforge3/envs/ipyrad/bin/` and MAFFT 7.525 and primer3-py are available in `/home/yasuda2/miniforge3/envs/geneminer2/`. Set `CUTADAPT` or `MAFFT` to executable paths if these differ. Biopython, matplotlib, NumPy and Primer3 are required for the respective scripts.

Copy the scripts to the working directory before running, as the analysis scripts share `work/review/scan.py`:

```sh
mkdir -p work/review
cp scripts/review/*.py work/review/
cp results/resolution/worms_results.json work/review/
python3 work/review/fetch_midori.py
python3 work/review/scan.py
python3 work/review/taxonomy.py
python3 work/review/panels.py
python3 work/review/reconcile.py
python3 work/review/resolution.py
python3 work/review/midori_scan.py
/home/yasuda2/miniforge3/envs/geneminer2/bin/python work/review/thermo.py
/home/yasuda2/miniforge3/envs/geneminer2/bin/python work/review/figures.py
python3 work/review/mismatch_positions.py
```

For an offline replay, copy `results/resolution/worms_results.json` to `work/review/worms_results.json`. The MIDORI2 SINTAX unique-sequence files and their published SHA-256 hashes are in `results/specificity/manifest.json`. The screening selects the longest available sequence per species label in each marker. The archived COI workflow used the first exact species match. The December sensitivity analysis excludes names with multiple valid identifiers. The original scan.py labels the former three-oligonucleotide formulation as 16S SD. In the current comparison that formulation is labelled Legacy trio. Results depend on the frozen data and the stated product-length filters.
