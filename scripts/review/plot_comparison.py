"""Plot the two 16S screens with separate axes and explicit denominators."""
from pathlib import Path
import csv, math
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[2]
out=ROOT/'publications/submission/figures'
base=ROOT/'results/comparison_202612'
def read(file):
    with (base/file).open() as f:return list(csv.DictReader(f))
assays=['16S SD5','16S SD','16S LD','hol.11','Holo3']
common=[r for r in read('by_order.csv') if r['panel']=='common' and r['order']=='ALL' and r['assay'] in assays]
assert {int(r['n']) for r in common}=={166} and len(common)==len(assays)
cov={r['assay']:[int(r[f'e{i}']) for i in range(3)] for r in common}
bg={(r['assay'],int(r['mismatches'])):int(r['nontarget']) for r in read('midori_summary.csv')}
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':8.5,'pdf.fonttype':42,'ps.fonttype':42})
grey='#536276'; ink='#142a40'
cols=['#5c2799','#1a7780','#bf590b']
fig,ax=plt.subplots(1,2,figsize=(8.5,5.52),gridspec_kw={'wspace':.19})
fig.subplots_adjust(left=.145,right=.956,bottom=.142,top=.805)
fig.text(.037,.938,'16S target and non-target matches',fontsize=14,color=ink,weight='bold')
for i,t in enumerate(['Exact','≤1 mismatch','≤2 mismatches']):
    xx=.04+i*.185
    fig.text(xx,.875,'●',color=cols[i],fontsize=10)
    fig.text(xx+.021,.877,t,color=ink,fontsize=8.5)
fig.text(.611,.877,'Thresholds apply to each primer',color=grey,fontsize=8.4)
for idx,a in enumerate(ax):
    a.set_yticks([])
    a.set_ylim(-.60,len(assays)-.39)
    a.spines[:].set_visible(False)
    a.set_axisbelow(True)
    a.grid(axis='x',color='#dfe6ed',linewidth=.55)
    a.tick_params(axis='x',length=0,pad=4,labelsize=8,colors=grey)
    a.set_title(['A   Sea cucumber species','B   Other MIDORI2 labels'][idx],loc='left',fontsize=10,color=ink,weight='bold',pad=7)
    if idx==0:
        a.set_xticks([0,40,80,120,166]);a.set_xlim(-5,190)
    else:
        ticks=[0,10,100,1000,10000,100000]
        a.set_xticks([math.log10(n+1) for n in ticks],['0','10','100','1k','10k','100k'])
        a.set_xlim(-.16,5.6)
    for j,n in enumerate(assays):
        y=len(assays)-1-j
        if idx==0:a.text(-10,y,n,ha='right',va='center',fontsize=9.4,weight='bold',color=ink)
        if j<len(assays)-1:a.axhline(y-.5,linewidth=.6,color='#e4e9ec')
        for e in range(3):
            v=cov[n][e] if idx==0 else bg[n,e]
            x=v if idx==0 else math.log10(1+v)
            h=y+.27*(1-e)
            a.hlines(h,0,x,color=cols[e],lw=1.55)
            a.scatter([x],[h],s=21,color=cols[e],zorder=5,edgecolor='white',lw=.45)
            a.annotate(f'{v:,}',(x,h),xytext=(5,0),textcoords='offset points',va='center',fontsize=8,color=ink)
    a.set_xlabel(['Common panel (166 species)','118,998 non-target labels, log₁₀(count + 1)'][idx],labelpad=7,fontsize=8.2,color=grey)
fig.savefig(out/'Fig2.pdf',metadata={'CreationDate':None})
fig.savefig(out/'Fig2.png',dpi=260)

fig.savefig(out/'Fig2.eps',format='eps')
(out/'figure2_coverage.png').write_bytes((out/'Fig2.png').read_bytes())
plt.close(fig)
