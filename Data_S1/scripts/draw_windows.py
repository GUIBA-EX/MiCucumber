"""Render Fig. S2 from the frozen 12S alignment using the Fig. 1 layout."""
from pathlib import Path
import csv,shutil
from collections import defaultdict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
from PIL import Image

arial=Path('/System/Library/Fonts/Supplemental/Arial.ttf')
if arial.exists(): font_manager.fontManager.addfont(str(arial))
plt.rcParams.update({'font.family':('Arial' if arial.exists() else 'DejaVu Sans'),'font.size':8.4,'axes.titlesize':9.5,
                     'axes.labelsize':8.4,'xtick.labelsize':8,'ytick.labelsize':8,
                     'legend.fontsize':8,'pdf.fonttype':42,'ps.fonttype':42,'hatch.linewidth':0.65})
from matplotlib.colors import ListedColormap
from matplotlib.patches import Rectangle, Patch

import sys
DATAPATH=Path(__file__).resolve().parents[1]/'markers'
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path('window_figures')
out.mkdir(exist_ok=True,parents=True)
def read(fn):
    with fn.open(newline='') as stream:
        return list(csv.DictReader(stream))
taxon_rows={r['accession']:r for r in read(DATAPATH/'12S/plot_labels.csv')}
def draw(gene,name,n,start,end,first,last):
    panel=read(DATAPATH/gene/'target_panel.csv')
    alignment={}
    for entry in (DATAPATH/gene/'aligned.fasta').read_text().split('>')[1:]:
        header,*lines=entry.splitlines()
        key=header.split()[0].removeprefix('_R_')
        assert key not in alignment
        alignment[key]=''.join(lines).upper()
    reference=alignment.pop('AB525437.1')
    assert len(panel)==len(alignment)==n and set(alignment)=={r['accession'] for r in panel}
    assert all(len(s)==len(reference) for s in alignment.values())
    coords=[i for i,c in enumerate(reference) if c!='-']
    left,right=coords[first-1],coords[last-1]+1
    for record in panel:
        accession=record['accession']
        assert taxon_rows[accession]['species']==record['species']
        record.update(taxon_rows[accession],organism=record['species'])
    order_names=['Apodida','Dendrochirotida','Elasipodida','Holothuriida','Molpadida','Persiculida','Synallactida']
    chosen=[]
    for order in order_names:
        groups=defaultdict(list)
        for record in panel:
            if record['order']!=order:continue
            family=record['family']
            genus=record['genus']
            seq=[alignment[record['accession']][k] for k in coords[start-1:end]]
            record={**record,'family':family,'genus':genus,
                    'unambiguous_bases':sum(c in 'ACGT' for c in seq)}
            groups[family].append(record)
        selected=[]
        for family in sorted(groups):
            candidates=sorted(groups[family],key=lambda r:(-r['unambiguous_bases'],r['organism'],r['accession']))
            selected.append(candidates.pop(0))
            groups[family]=candidates
        target=max(4,len(groups))
        while len(selected)<target:
            changed=False
            for family in sorted(groups):
                used={r['genus'] for r in selected}
                candidates=sorted(groups[family],key=lambda r:(r['genus'] in used,-r['unambiguous_bases'],r['organism'],r['accession']))
                if not candidates:continue
                pick=candidates[0]
                selected.append(pick)
                groups[family].remove(pick)
                changed=True
                if len(selected)>=target:break
            if not changed:break
        chosen.extend(sorted(selected,key=lambda r:(r['family'],r['genus'],r['organism'],r['accession'])))
    assert {r['family'] for r in chosen}=={r['family'] for r in panel}
    assert {r['order'] for r in panel}==set(order_names)
    fields=['order','family','genus','organism','accession','unambiguous_bases']
    with (out/(name+'_representatives.csv')).open('w',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=fields,extrasaction='ignore')
        writer.writeheader();writer.writerows(chosen)
    print(name, 'representatives',len(chosen),dict((o,sum(r['order']==o for r in chosen)) for o in order_names))
    allarr=np.array([list(alignment[r['accession']][left:right]) for r in panel])
    freq={base:(allarr==base).mean(axis=0) for base in 'ACGT'}
    shown=np.array([list(alignment[r['accession']][left:right]) for r in chosen])
    # Use one column per reference position so all coordinate ticks are equidistant.
    keep=np.array([c!='-' for c in reference[left:right]])
    shown=shown[:,keep]
    freq={b:v[keep] for b,v in freq.items()}
    offset=keep.cumsum()-1
    coords=[left+int(offset[v-left]) if left<=v<right else v for v in coords]
    print(gene, 'columns', len(keep), sum(keep), 'families', len({r['family'] for r in chosen}))
    values=np.full(shown.shape,4)
    for i,row in enumerate(shown):
        for j,base in enumerate(row):
            if base in freq:
                f=freq[base][j]
                values[i,j]=0 if f==1 else 1 if f>=.8 else 2 if f>=.6 else 3
    # Group headers create breathing room without changing the alignment columns.
    display_rows=[]
    labels=[]
    row_records=[]
    header_rows=[]
    source_index=0
    for order in order_names:
        header_rows.append(len(display_rows))
        display_rows.append(np.full(values.shape[1],4))
        labels.append(order)
        row_records.append(None)
        for record in [r for r in chosen if r['order']==order]:
            display_rows.append(values[source_index])
            labels.append(record['organism'])
            row_records.append(record)
            source_index+=1
    fig=plt.figure(figsize=(210/25.4,297/25.4))
    grid=fig.add_gridspec(2,1,height_ratios=[2.8,14],hspace=.06)
    top=fig.add_subplot(grid[0])
    ax=fig.add_subplot(grid[1])
    fig.subplots_adjust(left=.265,right=.985,top=.97,bottom=.10)
    colors=['#151515','#783789','#ed5260','#faf5a0','#ffffff']
    ax.imshow(display_rows,cmap=ListedColormap(colors),vmin=0,vmax=4,aspect='auto',interpolation='nearest')
    ax.set_yticks([])
    label_x=(.018-.265)/(.985-.265)
    for index,label in enumerate(labels):
        if index in header_rows:
            ax.axhspan(index-.5,index+.5,xmin=label_x,xmax=1,color='#f2f4f5',lw=0,clip_on=False)
            ax.text(label_x,index,label,transform=ax.get_yaxis_transform(),ha='left',va='center',
                    fontsize=10,fontweight='bold',color='#20262b',clip_on=False)
        else:
            record=row_records[index]
            ax.text(label_x,index-.18,label,transform=ax.get_yaxis_transform(),ha='left',va='center',
                    fontsize=8.3,fontstyle='italic',color='#20262b',clip_on=False)
            ax.text(label_x,index+.23,record['accession'],transform=ax.get_yaxis_transform(),ha='left',va='center',
                    fontsize=6.8,color='#69747b',clip_on=False)
    ticks=list(range(350,801,50))
    ax.set_xticks([coords[x-1]-left for x in ticks],ticks,fontsize=9)
    ax.tick_params(axis='x',length=3,color='#a8afb5')
    ax.set_xlabel(f'{gene} position on AB525437.1 (1-based)',fontsize=10,labelpad=9)
    ax.spines[['top','right','left']].set_visible(False)
    ax.spines['bottom'].set_color('#a8afb5')
    ax.spines['bottom'].set_linewidth(.6)
    top.set_xlim(ax.get_xlim())
    top.set_ylim(-.55,3.7)
    coordinate_rows=[r for r in read(DATAPATH/gene/'positions.csv') if r['gene']==gene]
    assert [r["window"] for r in coordinate_rows]==["XS","S","M","L"]
    for y,record in zip(range(3,-1,-1),coordinate_rows):
        label=record['window']
        a,b,c,d=[int(record[k]) for k in ('F_start','F_end','R_start','R_end')]
        top.plot([coords[a-1]-left,coords[d-1]-left],[y,y],color='#c9d9b8',lw=1.4,zorder=1)
        for u,v,col,direction in [(a,b,'#165b3a','F'),(d,c,'#81b54c','R')]:
            x0,x1=coords[u-1]-left,coords[v-1]-left
            top.arrow(x0,y,x1-x0,0,width=.078,head_width=.226,
                      head_length=min(abs(x1-x0)*.58,4.5*int(keep.sum())/429),
                      length_includes_head=True,color=col,lw=0,zorder=2)
            top.text((coords[u-1]+coords[v-1])/2-left,y+.20,direction,
                     ha='center',fontsize=9,fontweight='bold',color=col)
        top.text((coords[b-1]+coords[c-1])/2-left,y+.15,f'{d-a+1} bp',
                 ha='center',fontsize=9,color='#56616a')
    top.set_yticks(range(3,-1,-1),[r['window'] for r in coordinate_rows],fontsize=11,fontweight='bold')
    top.set_xticks([])
    top.spines[:].set_visible(False)
    top.tick_params(length=0,pad=7)
    fig.legend(handles=[Patch(facecolor=c,edgecolor='#aab0b4' if i==4 else 'none',
                             linewidth=.5,label=l)
                        for i,(c,l) in enumerate(zip(colors,['100%','80–<100%','60–<80%','<60%','Gap / ambiguous']))],
               loc='lower center',bbox_to_anchor=(.5,.015),ncol=5,frameon=False,
               fontsize=8.5,title='Nucleotide frequency across the reference panel',
               title_fontsize=10,handlelength=1.4,columnspacing=1.3)

    fig.canvas.draw()
    assert all(t.get_window_extent().x1 < ax.bbox.x0-2 for t in ax.texts)
    fig.savefig(out/(name+'.pdf'),format='pdf',dpi=600,metadata={'Title':gene+' primer positions and nucleotide frequencies'})
    fig.savefig(out/(name+'.png'),dpi=400)
    plt.close(fig)
draw('12S','FigS2',90,200,756,340,815)
