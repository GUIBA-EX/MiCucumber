"""Compare SD and SD5 membership after removing individual mixture components.

Run after compare.py all. Counts for the 5' sensitivity analysis compare each
assay to SD with the same first-base omission, not to the unmodified SD pair.
"""
from functools import cache
from itertools import product
import subprocess
from tempfile import TemporaryDirectory
from pathlib import Path

import compare as c


def oligos_and_assays():
    sequences = {name.split('_', 1)[1]: seq for name, seq in c.oligos.items()
                 if name.startswith('16S-SD5_')}
    assert set(sequences) == {'F0', 'F29', 'R0', 'R14', 'R83'}
    assert c.assays['16S SD'][1:] == ([sequences['F0']], [sequences['R0']])
    full = tuple(sequences)
    assert sequences['R83'].startswith('TTA')
    sequences['RD'] = sequences['R83'][3:]
    assert sequences['RD'] == 'AAGGAGATTACGCTGTTATCCCTG'
    tests = {
        'SD': ('F0', 'R0'),
        'SD5': full,
        'Legacy trio': ('F0', 'R0', 'RD'),
    }
    for omit in full:
        tests[f'SD5 minus {omit}'] = tuple(v for v in full if v != omit)
    tests['SD5 with unextended R83'] = tuple('RD' if v == 'R83' else v for v in full)
    return sequences, tests


def sensitivity():
    seq, tests = oligos_and_assays()
    fasta, meta = c.midori('16S')  # verifies the archive checksum before extraction
    background = {k for k, v in meta.items() if not v['target']}
    rep = c.RES / 'species_qc/representatives.fasta'
    taxonomy = {r['accession']: r['order'] for r in c.read(c.RES / 'species_qc/panel_S.csv')}
    panel = set(taxonomy)
    design = {k for k in panel if taxonomy[k] != 'Apodida'}
    assert (len(panel), len(design), len(background)) == (174, 169, 118998)
    datasets = [('panel', rep, panel, (0, 1, 2)), ('design', rep, design, (0, 1, 2)),
                ('non_target', fasta, background, (2,))]

    @cache
    def hit_ids(f, r, path, e):
        # The pipeline searches individual F/R combinations and takes their union.
        # Reuse identical component calls across mixtures and target subsets.
        c.assays['_component'] = ('16S', [f], [r])
        return set(c.search('_component', path, e))

    rows = []
    for mode, drop in [('full', 0), ('omit_5prime_base', 1)]:
        for group, source, ids, tolerances in datasets:
            for e in tolerances:
                for name, codes in tests.items():
                    if drop and name not in {'SD', 'SD5', 'Legacy trio'}:
                        continue
                    fwd = [seq[i][drop:] for i in codes if i.startswith('F')]
                    rev = [seq[i][drop:] for i in codes if i.startswith('R')]
                    hits = set.union(*(hit_ids(f, r, source, e) for f, r in product(fwd, rev))) & ids
                    if name == 'SD':
                        baseline = hits
                    rows.append(dict(mode=mode, panel=group, n=len(ids), assay=name, mismatches=e,
                                     hits=len(hits), added_vs_SD=len(hits - baseline),
                                     lost_vs_SD=len(baseline - hits)))
    return rows


def check(rows):
    calls = c.read(c.OUT / 'membership.csv')
    midori = c.read(c.OUT / 'sd_midori_hits.csv')
    assert len(rows) == len({(r['mode'], r['panel'], r['assay'], r['mismatches']) for r in rows}) == 84
    for r in rows:
        if r['mode'] != 'full' or r['assay'] not in {'SD', 'SD5'}:
            continue
        a = '16S ' + r['assay']
        e = r['mismatches']
        if r['panel'] == 'non_target':
            expected = sum(m['assay'] == a and m['mismatches'] == str(e) and m['target'] == 'False'
                           for m in midori)
        else:
            expected = sum(int(m[f'e{e}']) for m in calls if m['assay'] == a
                           and (r['panel'] == 'panel' or m['order'] != 'Apodida'))
        assert r['hits'] == expected, (r, expected)


if __name__ == '__main__':
    assert subprocess.check_output([c.CUT, '--version'], text=True).strip() == '5.0'
    with TemporaryDirectory(prefix='sd-sensitivity-', dir=c.TMP.parent) as work:
        c.TMP = Path(work)
        rows = sensitivity()
    check(rows)
    c.write('sd_sensitivity.csv', rows)
    print('Verified SD and SD5 totals and wrote', len(rows), 'sensitivity rows.')
