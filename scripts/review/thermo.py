"""Calculate the Table 1 Tm range of each oligo over all IUPAC expansions."""
import csv
from itertools import product
from pathlib import Path

import primer3
from Bio.Data.IUPACData import ambiguous_dna_values
from Bio.SeqIO.FastaIO import SimpleFastaParser


root = Path(__file__).resolve().parents[2]
work = root / 'work/review'
work.mkdir(parents=True, exist_ok=True)
items = []
with (root / 'sequences/detailed_assays.fasta').open() as stream:
    for title, sequence in SimpleFastaParser(stream):
        name, role = title.split('_', 1)
        if role == 'F_Elasipodida':
            role = 'F-supp'
        items.append((name.replace('-', ' '), role, sequence))

# Licuanan & Matias (2022), Table 1. Manuputty et al. (2026), Table 3.
items.extend([
    ('hol.11', 'F', 'AGACGAGAAGACCCTGTC'),
    ('hol.11', 'R', 'CAATCCAACATCGAGGTC'),
    ('Holo3', 'F', 'GAGAAGACCCTGTCGAGCTT'),
    ('Holo3', 'R', 'GCTGTTATCCCTGCGGTA'),
])
rows = []
for name, role, sequence in items:
    expansions = product(*(ambiguous_dna_values[b] for b in sequence))
    temps = [
        primer3.calc_tm(''.join(x), mv_conc=50, dv_conc=1.5,
                        dntp_conc=0.6, dna_conc=50)
        for x in expansions
    ]
    rows.append(dict(assay=name, oligo=role, sequence=sequence, variants=len(temps),
                     tm_min=round(min(temps), 2), tm_max=round(max(temps), 2)))

with (work / 'oligo_tm.csv').open('w', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
print(f"Wrote {len(rows)} records to {work / 'oligo_tm.csv'}")
