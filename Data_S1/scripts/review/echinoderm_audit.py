"""Audit non-target echinoderm counts and overlap of 16S reference collections.

Usage: python3 echinoderm_audit.py REPOSITORY OUTPUT [--midori PATH_TO_LRRNA_GZ]
Python 3.9+ standard library, offline. REPOSITORY supplies the results/ directory.
By default the GB273 SINTAX unique lrRNA file is read from work/review/midori/.
Use --midori if the original gzip member is stored elsewhere. The compressed
file must match the SHA-256 in results/specificity/manifest.json.

This analysis uses published hit lists. It neither realigns sequences nor
changes primers or matching rules. The all_lengths set includes partial records.
The ge_1200_bp set is restricted to sequences of at least 1,200 bases after
representative selection. Neither filter guarantees binding-site availability.
A species label contributes once per assay and threshold. Values count database
matches and cannot estimate the proportion of reads from environmental samples.

The overlap table counts MIDORI2 target records that share an accession stem
(excluding version) or a full accession.version with each reference collection.
The 174 representatives are a subset of the 1,848 original records.
"""
import argparse
import csv
import gzip
import hashlib
import json
import re
from pathlib import Path

CLASSES = ("Asteroidea", "Crinoidea", "Echinoidea", "Ophiuroidea")
ASSAYS = ("16S SD", "16S SD5", "16S LD", "hol.11", "Holo3")
KEYS = {(assay, m) for assay in ASSAYS for m in range(3)}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def rows(path):
    with path.open(newline="", encoding="utf-8-sig") as source:
        yield from csv.DictReader(source)


def save(path, records):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def fasta_lengths(path):
    with gzip.open(path, "rt", encoding="utf-8") as source:
        title = ""
        length = 0
        for line in source:
            if line.startswith(">"):
                if title:
                    yield title, length
                title = line[1:].strip()
                length = 0
            else:
                length += len("".join(line.split()))
        if title:
            yield title, length


def representatives(path, expected_hash):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            digest.update(block)
    check(digest.hexdigest() == expected_hash, "Unexpected GB273 archive checksum")
    best = {}
    for title, length in fasta_lengths(path):
        ranks = dict(re.findall(r"(?:tax=|,)([kpcofgs]):([^,;]+)", title))
        label = re.sub(r"_\d+$", "", ranks.get("s", "")).strip()
        if not label or label.lower() in ("unclassified", "unknown") or " sp." in label:
            continue
        # Keep the first record when two sequences have the same length.
        if label not in best or length > best[label][0]:
            best[label] = (length, ranks.get("p", ""), ranks.get("c", ""), title.split(";")[0])
    return best


def read_hits(results, best):
    # An assay with no exact matches has no rows for that threshold.
    hits = {key: set() for key in KEYS}
    # The historical "16S SD" rows in specificity/ used a different formulation.
    for path, include in [
        ("comparison_202612/sd_midori_hits.csv", {"16S SD", "16S SD5"}),
        ("comparison_202612/holo3_midori_hits.csv", {"Holo3"}),
        ("specificity/midori_hits.csv", {"16S LD", "hol.11"}),
    ]:
        for row in rows(results / path):
            assay = row["assay"]
            if assay not in include:
                continue
            label = row["species"]
            _, phylum, cl, accession = best[label]
            check((phylum, cl, accession) == (row["phylum"], row["class_"], row["accession"]),
                  f"Metadata mismatch for {label}")
            check(row["target"] == str("Holothuroidea" in cl), f"Target mismatch for {label}")
            key = assay, int(row["mismatches"])
            check(label not in hits[key], f"Duplicate hit for {label} at {key}")
            hits[key].add(label)
    for assay in ASSAYS:
        check(hits[assay, 0] <= hits[assay, 1] <= hits[assay, 2], f"Unnested hits for {assay}")
    return hits


def counts(results, best, hits):
    output = []
    for subset, minimum, totals, reference in [
        ("all_lengths", 0, (216, 118998, 1079), "midori_summary.csv"),
        ("ge_1200_bp", 1200, (50, 33551, 210), "midori_1200.csv"),
    ]:
        labels = {k for k, v in best.items() if v[0] >= minimum}
        target = {k for k in labels if "Holothuroidea" in best[k][2]}
        other = labels - target
        echino = {k for k in other if re.sub(r"_\d+$", "", best[k][1]) == "Echinodermata"}
        check((len(target), len(other), len(echino)) == totals, f"Denominator mismatch in {subset}")
        groups = {cl: {k for k in echino if re.sub(r"_\d+$", "", best[k][2]) == cl} for cl in CLASSES}
        check(set.union(*groups.values()) == echino, "Unexpected echinoderm class")
        groups["All_non_target_Echinodermata"] = echino
        baseline = {(r["assay"], int(r["mismatches"])): r
                    for r in rows(results / "comparison_202612" / reference) if r["assay"] in ASSAYS}
        check(set(baseline) == KEYS, f"Missing rows in {reference}")
        for assay in ASSAYS:
            for mismatch in range(3):
                found = hits[assay, mismatch]
                row = baseline[assay, mismatch]
                actual = len(target), len(other), len(found & target), len(found & other)
                expected = (int(row.get("available_target_labels", row.get("target_denominator"))),
                            int(row.get("available_other_labels", row.get("other_denominator"))),
                            int(row["target"]), int(row["nontarget"]))
                check(actual == expected, f"Global totals disagree for {assay}, {mismatch}, {subset}")
                for cl, members in groups.items():
                    n = len(found & members)
                    output.append(dict(reference_subset=subset, assay=assay,
                                       max_mismatches_per_primer=mismatch, taxon=cl,
                                       matched_labels=n, available_labels=len(members),
                                       percent=f"{100 * n / len(members):.2f}"))
    return output


def overlap(results, best):
    original = {r["accession"] for r in rows(results / "species_qc/sequence_audit.csv")}
    panel = {r["accession"] for r in rows(results / "species_qc/panel_S.csv")}
    extra = {r["accession"] for r in rows(results / "external_panel/panel.csv")
             if r["gene"] == "16S" and r["role"] == "target"}
    target = {".".join(v[3].split(".")[:2]) for v in best.values() if "Holothuroidea" in v[2]}
    check(len(target) == 216 and panel <= original, "Unexpected target identifiers")

    def stems(records):
        return {acc.split(".")[0] for acc in records}

    check(len(stems(target)) == len(target) and not stems(original) & stems(extra),
          "Repeated MIDORI2 target stem or overlap between source panels")
    output = []
    for group, records, expected in [
        ("original_16S", original, (1848, 169, 168)),
        ("representatives_in_original", panel, (174, 137, 137)),
        ("additional_16S", extra, (31, 18, 18)),
        ("original_plus_additional", original | extra, (1879, 187, 186)),
    ]:
        stem_count = len(stems(target) & stems(records))
        version_count = len(target & records)
        check((len(records), stem_count, version_count) == expected, f"Overlap differs for {group}")
        output.append(dict(collection=group, collection_accessions=len(records),
                           midori_target_labels=len(target), shared_accession_stems=stem_count,
                           shared_accession_versions=version_count))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("repository", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--midori", type=Path, help="Original MIDORI2 GB273 unique SINTAX lrRNA .gz member")
    args = parser.parse_args()
    results = args.repository / "results"
    manifest = json.loads((results / "specificity/manifest.json").read_text(encoding="utf-8"))
    info, = [x for x in manifest if "_lrRNA_" in x["member"]]
    archive = args.midori or args.repository / "work/review/midori" / Path(info["member"]).name
    best = representatives(archive, info["sha256"])
    table = counts(results, best, read_hits(results, best))
    repeated = overlap(results, best)
    args.output.mkdir(exist_ok=True, parents=True)
    save(args.output / "echinoderm_matches.csv", table)
    save(args.output / "target_accession_overlap.csv", repeated)
    print("Verified both reference subsets, all 15 assay/threshold combinations and accession overlap.")


if __name__ == "__main__":
    main()
