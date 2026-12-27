"""Render the archived four-window identity plots from the original pairwise scores."""
from pathlib import Path
import gzip,csv,sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from matplotlib import font_manager
f=Path('/System/Library/Fonts/Supplemental/Arial.ttf')
if f.exists():font_manager.fontManager.addfont(str(f))
plt.rcParams.update({'font.family':('Arial' if f.exists() else 'DejaVu Sans'),'font.size':9,'pdf.fonttype':42})
root=Path(__file__).resolve().parents[1]
data=root/'results/visualization/windows'
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path('identity_figures')
out.mkdir(exist_ok=True,parents=True)
def read(n):
    with gzip.open(data/(n+'.gz'),'rt') as h:return list(csv.DictReader(h))
barcodes=list(csv.DictReader((data/'rows.csv').open()))
for gene in ['12S']:
    fig,axes=plt.subplots(2,2,figsize=(10.5,7.5))
    fig.subplots_adjust(left=.108,right=.745,bottom=.063,top=.90,wspace=.48,hspace=.26)
    images=[]
    for ax,window in zip(axes.flat,('XS','S','M','L')):
        rr=[r for r in barcodes if r['gene']==gene and r['window']==window];n=len(rr);matrix=np.eye(n)*100
        for r in read(f'{gene}_{window}_identity.csv'):
            i,j=int(r['i']),int(r['j']);matrix[i,j]=matrix[j,i]=float(r['identity_pct'])
        im=ax.imshow(matrix,vmin=0,vmax=100,cmap='plasma',interpolation='nearest',rasterized=True);images.append(im)
        ticks=[];labels=[]
        start=0
        for i in range(1,n+1):
            if i==n or rr[i]['order']!=rr[start]['order']:
                ticks.append((start+i-1)/2);labels.append(rr[start]['order'] if i-start>=8 else '');start=i
                previous=0 if len(ticks)==1 else next(j for j in range(i) if rr[j]['order']==rr[i-1]['order'])
                ax.add_patch(Rectangle((previous-.5,previous-.5),i-previous,i-previous,fill=False,edgecolor='#202e35',lw=.9))
        start=0
        for i in range(1,n+1):
            if i==n or rr[i]['genus']!=rr[start]['genus'] or rr[i]['order']!=rr[start]['order']:
                if i-start>1:ax.add_patch(Rectangle((start-.5,start-.5),i-start,i-start,fill=False,edgecolor='white',lw=.45,linestyle='--'))
                start=i
        ax.set_xticks([]);ax.set_yticks(ticks,labels,fontsize=9);ax.set_title(f'{window} | n = {n}',loc='left',fontweight='bold')
    bar=fig.add_axes([.79,.26,.018,.48])
    fig.colorbar(images[0],cax=bar,label='Aligned nucleotide identity (%)')
    fig.text(.866,.73,'Primer-free inserts\n\nSorted by source order,\ngenus and species\n\nBlack boxes mark orders.\nWhite dashed boxes\nmark genera.\n\nOrders with at least\neight records are labelled.\n\nSingle gaps count as\ndifferences. Double gaps\nand ambiguous inserts\nare excluded.',va='top',fontsize=8.5,linespacing=1.35)
    fig.suptitle(f'{gene} | Barcode sequence identity by taxonomic group',fontweight='bold',fontsize=13,y=.97)
    fig.savefig(out/f'supp_identity_{gene}.png',dpi=400)
    fig.savefig(out/f'supp_identity_{gene}.pdf',dpi=500)
    plt.close(fig)
