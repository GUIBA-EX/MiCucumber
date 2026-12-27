"""Plot Figure 2. Usage: python draw_coverage.py DATA_S1_DIRECTORY OUTPUT_DIRECTORY."""
from pathlib import Path
import sys,csv,math
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib import font_manager
root,out=map(Path,sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)
src=root/'results/comparison_202612'
def read(name):
    with name.open() as f:return list(csv.DictReader(f))
for p in Path('/System/Library/Fonts/Supplemental').glob('Arial*.ttf'):font_manager.fontManager.addfont(str(p))
font='Arial' if Path('/System/Library/Fonts/Supplemental/Arial.ttf').exists() else 'DejaVu Sans'
mpl.rcParams.update({'font.family':font,'font.size':9,'axes.linewidth':.65,'pdf.fonttype':42,'ps.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,'xtick.major.size':3,'xtick.major.width':.65,'ytick.major.width':.65,'ytick.major.size':3,'xtick.labelsize':8.3,'ytick.labelsize':8.3,'legend.fontsize':8.7,'axes.labelpad':6})
targets={(r['assay'],k):int(r[f'e{k}']) for r in read(src/'by_order.csv') if r['panel']=='common' and r['order']=='ALL' for k in range(3)}
bg={(r['assay'],int(r['mismatches'])):int(r['nontarget']) for r in read(src/'midori_summary.csv')}
form=['16S SD','16S SD5','16S LD','hol.11','Holo3']
fig,axes=plt.subplots(1,2,figsize=(7.09,3.2))
fig.subplots_adjust(left=.089,right=.981,top=.813,bottom=.153,wspace=.395)
colors=['#24658C','#D58626','#914779']
for col,(a,values) in enumerate(zip(axes,[targets,bg])):
    a.text(-.205 if not col else -.275,1.111,'AB'[col],weight='bold',fontsize=12,transform=a.transAxes)
    a.set_xticks(range(5),[q.split()[-1] for q in form])
    a.set_xlim(-.53,4.53)
    a.set_axisbelow(True)
    a.grid(axis='y',lw=.4,color='#dadada')
    if col==0:
        a.set_ylabel('Target representatives matched (%)')
        a.set_yticks([0,20,40,60,80,100])
        a.set_ylim(-4.5,104.5)
    else:
        a.set_ylabel('Non-target labels')
        ticks=[0,1,10,100,1000,10000,100000]
        a.set_yticks([math.log10(x+1) for x in ticks],[f'{x:,}' for x in ticks])
        a.set_ylim(-.235,5.13)
    for j,name in enumerate(form):
        vals=[values[name,k] for k in range(3)]
        vals=[100*v/166 if not col else math.log10(1+v) for v in vals]
        a.plot([j-.217,j,j+.217],vals,color='#737373',lw=.74,zorder=1)
        for k,y in enumerate(vals):
            a.plot(j+.217*(k-1),y,ls='',marker=['o','^','s'][k],mec='#151515',mew=.43,mfc=colors[k],ms=[5.5,5.9,5.1][k],zorder=2)
fig.legend(handles=[Line2D([],[],color=c,marker=m,ms=5.45,ls='',mec='black',mew=.45,label=l) for c,m,l in zip(colors,'o^s',['Exact','≤1 mismatch','≤2 mismatches'])],loc='upper center',ncol=3,columnspacing=2,frameon=False,handletextpad=.37,bbox_to_anchor=(.51,.998))
for ext in ('pdf','png','tif'):
    kw={'pdf':{'metadata':{'CreationDate':None}},'png':{},'tif':{'pil_kwargs':{'compression':'tiff_lzw'}}}[ext]
    fig.savefig(out/('Fig2.'+ext),dpi=600 if ext=='tif' else 380,**kw)
