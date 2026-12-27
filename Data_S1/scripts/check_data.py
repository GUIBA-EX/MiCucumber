"""Offline verification of Data S1 with the Python standard library."""
from pathlib import Path
from collections import Counter, defaultdict
import csv
import hashlib
import sys

root = Path(__file__).resolve().parents[1]
results = root / "results"
study = results / "comparison_202612"
added = results / "additional"


def read(name):
    with name.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def fasta(name):
    entries = {}
    for part in name.read_text().split(">")[1:]:
        header, *lines = part.splitlines()
        key = header.split()[0]
        assert key not in entries, (name, key)
        entries[key] = "".join(lines)
    return entries


if not __debug__:
    sys.exit("Run without the Python -O flag so assertions are active.")
for line in (root / "SHA256SUMS.txt").read_text().splitlines():
    digest, path = line.split("  ", 1)
    assert hashlib.sha256((root / path).read_bytes()).hexdigest() == digest, path
seq = root / "sequences"
pairs = read(seq / "baseline_pairs.csv")
catalogue = read(seq / "all_testing_primers.csv")
entries = fasta(seq / "all_testing_primers.fasta")
assert len(pairs) == 17 and len(catalogue) == len(entries) == 42
assert len(set(entries.values())) == 39 and entries == {r["id"]: r["sequence_5to3"] for r in catalogue}
for row in pairs:
    for side in "FR":
        matches = [r for r in catalogue if r["gene"] == row["gene"] and r["assay"] == row["name"]
                   and r["direction"] == side and not r["supplement"]]
        assert len(matches) == 1 and matches[0]["sequence_5to3"] == row[side], row
for name, n in (("SD", 2), ("SD5", 5)):
    subset = fasta(seq / (name + ".fasta"))
    assert len(subset) == n and all(entries[k] == v for k, v in subset.items())
assert len(fasta(root / "reproducibility/frozen/target.fasta")) == 1848
assert len(fasta(root / "markers/12S/aligned.fasta")) == 91
assert len(fasta(results / "external_panel/16S_target.fasta")) == 31
print("PASS 17 baseline pairs, 42 catalogue records, 39 unique strings and three sequence inputs")

calls = read(study / "membership.csv")
for row in read(study / "by_order.csv"):
    use = [r for r in calls if row["assay"] == r["assay"]
           and (row["order"] == "ALL" or row["order"] == r["order"])
           and (row["panel"] == "full" or r["shared16"] == "1")]
    assert len({r["accession"] for r in use}) == len(use) == int(row["n"])
    assert all(sum(int(r[col]) for r in use) == int(row[col]) for col in ("e0", "e1", "e2"))
hits = Counter()
for table in (study / "sd_midori_hits.csv", study / "holo3_midori_hits.csv",
              results / "specificity/midori_hits.csv"):
    hits.update((r["assay"], r["mismatches"], r["target"]) for r in read(table))
for row in read(study / "midori_summary.csv"):
    for indicator, column in (("True","target"),("False","nontarget")):
        assert hits[row["assay"], row["mismatches"], indicator] == int(row[column]), row
print("PASS order counts and MIDORI2 label counts from saved calls")

shared = read(study / "sd5_holo3_shared.csv")
partitions = []
for key in ("sd_insert", "holo3_insert"):
    bins = defaultdict(set)
    for r in shared:
        bins[r[key]].add(r["accession"])
    partitions.append(set(map(frozenset, bins.values())))
assert len(shared) == len({r["accession"] for r in shared}) == 1351
assert all(r["sd_insert"][6:-5] == r["holo3_insert"] for r in shared)
assert partitions[0] == partitions[1] and len(partitions[0]) == 490
rows = read(added / "echinoderm_matches.csv")
assert len(rows) == 150
for i in range(0, len(rows), 5):
    for key in ("matched_labels", "available_labels"):
        assert sum(int(r[key]) for r in rows[i:i+4]) == int(rows[i+4][key])
print("PASS 490 shared sequence groups and echinoderm totals")

long_names=fasta(seq/'MiCucumber_XS-XL.fasta')
assert len(long_names)==42
assert {k.removeprefix('MiCucumber-'):v for k,v in long_names.items()}==entries
assert long_names=={r['id']:r['sequence_5to3'] for r in read(seq/'MiCucumber_XS-XL.csv')}
pairs_bp=read(seq/'MiCucumber_pairs_with_spans.csv')
assert [{k:r[k] for k in pairs[0]} for r in pairs_bp]==pairs
print('PASS current FASTA, CSV and 17 pairs with reference spans')

windows=read(root/'markers/12S/positions.csv')
assert len(windows)==4
for gene in ['12S','16S']:
    wanted={'XS','S','M','L'} | ({'XL'} if gene=='16S' else set())
    assert {r['window'] for r in pairs if r['gene']==gene}==wanted
    if gene!='16S':
        assert {r['window'] for r in windows if r['gene']==gene}==wanted
        assert all(r['assay'] not in ('XL','XLD') for r in catalogue if r['gene']==gene)
        for r in windows:
            if r['gene']==gene:
                assert {v['span_bp'] for v in pairs_bp if v['gene']==gene and v['window']==r['window']}=={r['span']}
                assert int(r['R_end'])-int(r['F_start'])+1==int(r['span'])
print('PASS window positions and size classes for both genes')
