"""Render the archived MiCucumber SD5 and order-level heatmaps.

Usage: python draw_heatmaps.py DATA_S1_DIRECTORY OUTPUT_DIRECTORY
No realignment or new matching is performed. The two axes of each order
matrix share the same taxon order. Families are labelled on both axes.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.cm import ScalarMappable
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Rectangle
import numpy as np

FONT_DIR = Path('/System/Library/Fonts/Supplemental')
for font_path in FONT_DIR.glob('Arial*.ttf'):
    font_manager.fontManager.addfont(str(font_path))
FONT = 'Arial' if (FONT_DIR/'Arial.ttf').exists() else 'DejaVu Sans'
mpl.rcParams.update({'font.family': FONT, 'font.size': 10,
                     'pdf.fonttype': 42, 'ps.fonttype': 42,
                     'savefig.facecolor': 'white'})
INK = '#142a40'
SECONDARY = '#536276'
ORDERS = ['Apodida', 'Dendrochirotida', 'Elasipodida', 'Holothuriida',
          'Molpadida', 'Persiculida', 'Synallactida']


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def save(fig, out, name):
    fig.savefig(out/(name+'.pdf'), dpi=600, metadata={'CreationDate': None})
    fig.savefig(out/(name+'.png'), dpi=350)
    fig.savefig(out/(name+'.tif'), dpi=600, pil_kwargs={'compression': 'tiff_lzw'})
    plt.close(fig)


def sd5_panels(src):
    """Use the original index, row ordering and pairwise gap exclusion."""
    rows = sorted(read_csv(src/'sd5_matrix_index.csv'), key=lambda r: int(r['index']))
    fasta = {}
    for block in (src/'SD5_matrix_aligned.fasta').read_text().split('>')[1:]:
        idx, *lines = block.splitlines()
        fasta[int(idx)] = ''.join(lines).upper()
    assert [int(r['index']) for r in rows] == list(range(158)) == sorted(fasta)
    assert len({r['species'] for r in rows}) == 158
    assert len({len(s) for s in fasta.values()}) == 1
    assert all(not set(s).difference('ACGT-') for s in fasta.values())
    rows.sort(key=lambda r: (r['order'], r['family'], r['genus'], r['species']))
    for order, count in zip(ORDERS[1:], [35, 14, 76, 4, 3, 26]):
        subset = [r for r in rows if r['order'] == order]
        assert len(subset) == count
        arr = np.array([list(fasta[int(r['index'])]) for r in subset])
        matrix = []
        for query in arr:
            valid = (arr != '-') & (query != '-')
            denom = valid.sum(axis=1)
            assert all(denom > 0)
            matrix.append(((arr == query) & valid).sum(axis=1) / denom)
        pct = 100 * np.array(matrix)
        assert np.array_equal(pct, pct.T) and np.all(np.diag(pct) == 100)
        yield order, subset, pct


def draw_order(fig, data, left, top, side, enlarged=False):
    """Draw a square matrix and its own scale. Dimensions are in millimetres."""
    width, height = fig.get_size_inches()*25.4
    order, subset, matrix = data
    lower_edge = 1-(top+side)/height
    ax = fig.add_axes([left/width, lower_edge, side/width, side/height])
    img = ax.imshow(matrix, vmin=50, vmax=100, cmap='plasma', interpolation='nearest')
    for rank, lw, style in [('family', 1.1, '-'), ('genus', .6, '--')]:
        groups = defaultdict(list)
        for j, r in enumerate(subset):
            groups[(r['family'], r[rank])].append(j)
        ticks, labels = [], []
        for key, indices in groups.items():
            if not key[-1]:
                continue
            start = indices[0] - .5
            ax.add_patch(Rectangle((start, start), len(indices), len(indices),
                                   fill=False, edgecolor='black', lw=lw, linestyle=style))
            if rank == 'family' and (len(indices) >= max(2, len(subset)*.08)
                                     or len(subset) <= 4):
                ticks.append(sum(indices)/len(indices))
                labels.append(key[-1])
        if rank == 'family':
            label_size = 16 if enlarged else 10.25
            if FONT != 'Arial':
                label_size *= .87
            ax.set_yticks(ticks, labels, fontsize=label_size)
            ax.set_xticks(ticks, labels, rotation=90, fontsize=label_size)
    ax.tick_params(length=5 if enlarged else 3, pad=4 if enlarged else 3)
    ax.set_title(f'{order} (n = {len(subset)})', fontsize=21 if enlarged else 14,
                 color=INK, pad=10 if enlarged else 5)
    gap, bar_width = (4.8, 5) if enlarged else (2.1, 3)
    cax = fig.add_axes([(left+side+gap)/width, lower_edge, bar_width/width, side/height])
    bar = fig.colorbar(img, cax=cax, orientation='vertical', ticks=[50, 60, 70, 80, 90, 100])
    bar.ax.yaxis.set_major_formatter('{x:.0f}%')
    bar.ax.tick_params(labelsize=15.5 if enlarged else 10.25,
                       length=5 if enlarged else 3, pad=4 if enlarged else 3)
    bar.outline.set_linewidth(.75)
    if enlarged:
        bar.set_label('Pairwise identity', fontsize=15, labelpad=5)


def identity_figure(src):
    """Full-width A3 figure with six identically scaled order panels."""
    fig = plt.figure(figsize=(269/25.4, 366/25.4))
    for panel, data in enumerate(sd5_panels(src)):
        left = [32, 166][panel % 2]
        top = [8, 131.25, 247.6][panel // 2]
        draw_order(fig, data, left, top, 85.5)
    return fig


def order_page(data):
    fig = plt.figure(figsize=(269/25.4, 256/25.4))
    draw_order(fig, data, 53, 19.5, 180, enlarged=True)
    return fig


def order_pages(src, path):
    """Provide a large, separately readable page for each of the six panels."""
    with PdfPages(path, metadata={'CreationDate': None,
                                  'Title': 'MiCucumber SD5 pairwise identity by order'}) as pages:
        for data in sd5_panels(src):
            fig = order_page(data)
            pages.savefig(fig, dpi=350)
            plt.close(fig)


def coverage_figure(src):
    counts = {(r['assay'], r['order']): r
              for r in read_csv(src/'by_order.csv') if r['panel'] == 'full'}
    assays = ['16S S', '16S SD', '16S SD5', '16S LD', 'hol.11', 'Holo3']
    for assay in assays:
        for key in ['n', 'e0', 'e1', 'e2']:
            assert sum(int(counts[assay, o][key]) for o in ORDERS) == int(counts[assay, 'ALL'][key])
        assert int(counts[assay, 'ALL']['n']) == 174

    width, height = 174, 212
    fig = plt.figure(figsize=(width/25.4, height/25.4))
    scale = LinearSegmentedColormap.from_list('match', ['#f4f7f9', '#b7e0dc', '#67b8b8',
                                                         '#247e90', '#123b61'])
    fig.text(1.5/width, 1-5.2/height, 'Species matched by order',
             va='center', weight='bold', fontsize=14, color=INK)
    legend = fig.add_axes([103/width, 1-5.15/height, 66/width, 3.55/height])
    bar = fig.colorbar(ScalarMappable(norm=Normalize(0, 100), cmap=scale),
                       cax=legend, orientation='horizontal', ticks=[0, 25, 50, 75, 100])
    bar.ax.xaxis.set_major_formatter('{x:.0f}%')
    bar.ax.tick_params(length=0, labelsize=9.5, colors=SECONDARY, pad=2)
    bar.outline.set_visible(False)
    heads = ['Order', '16S n', 'S', 'SD', 'SD5', 'LD', 'hol.11', 'Holo3']
    centres = [1.5, 38, 57, 78, 99, 120, 141, 162]
    for k, title in enumerate(['Exact matches', '≤1 mismatch per primer', '≤2 mismatches per primer']):
        ax = fig.add_axes([0, 1-(12.25+65*k+63.5)/height, 1, 63.5/height])
        ax.set(xlim=(0, width), ylim=(63.5, 0))
        ax.set_axis_off()
        ax.text(centres[0], 3.25, 'ABC'[k]+'   '+title, ha='left', va='center',
                weight='bold', color=INK, fontsize=11.5)
        for j, label in enumerate(heads):
            ax.text(centres[j], 10, label, ha='left' if j == 0 else 'center', va='center',
                    color=SECONDARY if j == 1 else INK, fontsize=10.0, weight='bold')
        for i, order in enumerate([*ORDERS, 'ALL']):
            weight = 'bold' if order == 'ALL' else 'normal'
            y = 16.7 + i*6.1 + (.8 if order == 'ALL' else 0)
            ax.text(centres[0], y, 'All orders' if order == 'ALL' else order, va='center',
                    ha='left', weight=weight, color=INK, fontsize=10.1 if FONT == 'Arial' else 9.0)
            for j, name in [(1, '16S S')]:
                ax.text(centres[j], y, counts[name, order]['n'], ha='center', va='center',
                        color=SECONDARY, weight=weight, fontsize=10.15)
            for j, name in zip([2, 3, 4, 5, 6, 7], assays):
                r = counts[name, order]
                assert r['n'] == counts['16S S', order]['n']
                value = 100*int(r[f'e{k}'])/int(r['n'])
                label = f'{value:.1f}'.removesuffix('.0')
                ax.add_patch(Rectangle((centres[j]-10.30, y-2.88), 20.6, 5.76,
                                       linewidth=0, facecolor=scale(value/100)))
                ax.text(centres[j], y, label, ha='center', va='center', weight=weight,
                        fontsize=10.5, color='white' if value >= 72 else '#0b2133')
    return fig


if __name__ == '__main__':
    root, out = map(Path, sys.argv[1:])
    out.mkdir(exist_ok=True, parents=True)
    src = root/'results/comparison_202612'
    save(identity_figure(src), out, 'Fig3')
    order_pages(src, out/'Fig3_by_order.pdf')
    save(coverage_figure(src), out, 'FigS1')
