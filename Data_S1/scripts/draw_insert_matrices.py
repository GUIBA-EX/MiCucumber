from pathlib import Path
import csv,shutil
from collections import defaultdict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
from PIL import Image

src=Path(__file__).resolve().parents[1]
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('identity_figures')
root.mkdir(exist_ok=True,parents=True)
ink='#142a40'
from matplotlib.patches import Rectangle
arial=Path('/System/Library/Fonts/Supplemental/Arial.ttf')
if arial.exists(): font_manager.fontManager.addfont(str(arial))
plt.rcParams.update({'font.family':('Arial' if arial.exists() else 'DejaVu Sans'),'font.size':8.4,'axes.titlesize':9.5,
                     'axes.labelsize':8.4,'xtick.labelsize':8,'ytick.labelsize':8,
                     'legend.fontsize':8,'pdf.fonttype':42,'ps.fonttype':42,'hatch.linewidth':0.65})
def read(name):
    with (src/'results'/name).open(newline='') as f:
        return list(csv.DictReader(f))
import json
taxonomy={}
for record in json.loads((src/'results/species_qc/gbif_matches.json').read_text()):
    match=record.get('match',{})
    if match.get('family'):
        taxonomy[record['name']]=match
        if match.get('canonicalName'):taxonomy[match['canonicalName']]=match
for record in json.loads((src/'results/species_qc/gbif_accepted.json').read_text()).values():
    if record.get('species'):taxonomy[record['species']]=record
def fasta(path):
    records={}
    for entry in path.read_text().split('>')[1:]:
        key,*lines=entry.splitlines()
        records[int(key)]= ''.join(lines).upper()
    return records
# Use the alignment index to recover each representative. In particular,
# results/resolution/target_inserts.csv predates the current SD and SD5.
comparison='comparison_202612/'
assay_files={'16S SD':'SD','16S SD5':'SD5','hol.11':'hol11','Holo3':'Holo3'}
insert_sources=read('resolution/target_inserts.csv')
s_records=read('visualization/16S_S/target_inserts.csv')
sd_records=read(comparison+'sd_inserts.csv')
holo_records=read(comparison+'holo3_inserts.csv')

def identity_data(assay):
    if assay in assay_files:
        stem=assay_files[assay]
        rows=read(comparison+stem.lower()+'_matrix_index.csv')
        rows.sort(key=lambda r:int(r['index']))
        assert [int(r['index']) for r in rows]==list(range(len(rows)))
        seqs=fasta(src/'results'/comparison/(stem+'_matrix_aligned.fasta'))
        if assay=='Holo3':
            matches={r['accession']:r['insert'] for r in holo_records if r['panel']=='1'}
        else:
            source=sd_records if assay in ('16S SD','16S SD5') else insert_sources
            matches={r['accession']:r['insert'] for r in source if r['panel']=='1' and r['assay']==assay}
        entries=[dict(r,insert=matches[r['accession']]) for r in rows]
    else:
        entries=[]
        for r in s_records if assay=='16S S' else insert_sources:
            if r['assay']!=assay or r['panel']!='1' or set(r['insert'])-set('ACGT'):
                continue
            r={**r,'family':taxonomy.get(r['species'],{}).get('family') or r['family'],'genus':r['species'].split()[0]}
            entries.append(r)
        entries.sort(key=lambda r:(r['order'],r['species'],r['accession']))
        folder='visualization/16S_S' if assay=='16S S' else 'visualization'
        seqs=fasta(src/'results'/folder/f'{assay}_matrix_aligned.fasta')
    assert len(entries)==len(seqs)==len(set(r['species'] for r in entries))
    assert all(r['family'] and r['genus']==r['species'].split()[0] for r in entries)
    assert all(seqs[i].replace('-','')==r['insert'].upper() and not set(r['insert'])-set('ACGT') for i,r in enumerate(entries))
    indices=sorted(range(len(entries)),key=lambda i:(entries[i]['order'],entries[i]['family'],entries[i]['genus'],entries[i]['species']))
    arr=np.array([list(seqs[i]) for i in indices])
    entries=[entries[i] for i in indices]
    identity=[]
    for query in arr:
        valid=(arr!='-')&(query!='-')
        denom=valid.sum(axis=1)
        assert all(denom>0)
        identity.append(((arr==query)&valid).sum(axis=1)/denom)
    print('Identity',assay,len(entries))
    return entries,np.array(identity)

fig,axes=plt.subplots(3,2,figsize=(174/25.4,196/25.4))
fig.subplots_adjust(left=.149,right=.99,top=.958,bottom=.168,hspace=.78,wspace=.615)
for ax,assay in zip(axes.flat,['16S S','16S SD','16S SD5','16S LD','hol.11','Holo3']):
    entries,rows=identity_data(assay)
    img=ax.imshow(100*rows,vmin=50,vmax=100,cmap='plasma',interpolation='nearest')
    for rank,lw,style in [('family',1,'-'),('genus',.5,'--')]:
        groups=defaultdict(list)
        for i,r in enumerate(entries):
            key=(r['order'],r['family'],r[rank])
            groups[key].append(i)
        ticks=[];labels=[]
        for key,ids in groups.items():
            if not key[-1]: continue
            start=ids[0]-.5; size=len(ids)
            ax.add_patch(Rectangle((start,start),size,size,fill=False,edgecolor='black',lw=lw,linestyle=style))
            if rank=='family' and size>=max(3,len(entries)*.05):
                ticks.append(sum(ids)/len(ids));labels.append(key[-1])
        if rank=='family':
            ax.set_yticks(ticks,labels,fontsize=7.4)
            ax.set_xticks(ticks,labels,fontsize=6.6,rotation=90)
    ax.set_title(f'{assay} (n = {len(entries)})',fontsize=9,color=ink)
cax=fig.add_axes([.28,.056,.5,.012])
fig.colorbar(img,cax=cax,orientation='horizontal',label='Pairwise identity (%)')
fig.savefig(root/'supp_other_identity.png',dpi=400)
fig.savefig(root/'supp_other_identity.pdf',dpi=500)
plt.close(fig)
