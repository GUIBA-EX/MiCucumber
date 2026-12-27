"""Tabulate archived calls. No sequence searches, taxonomic edits or downloads."""
from pathlib import Path
from collections import Counter,defaultdict
import csv
r=Path(__file__).resolve().parents[1]/'results'
study=r/'comparison_202612'
out=r/'revision'
out.mkdir(exist_ok=True)
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as fr:
        return list(csv.DictReader(fr))
def save(filename,header,rows):
    with (out/filename).open('w',newline='') as fw:
        w=csv.writer(fw,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
m=read(study/'membership.csv')
names={a['species'] for a in m}
assert len(names)==174
other=defaultdict(set)
for source in (study/'sd_midori_hits.csv',r/'specificity'/'midori_hits.csv'):
    for a in read(source):
        if a['target']=='False':
            other[a['assay'],int(a['mismatches'])].add(a['species'])
assays=['16S S','16S SD','16S SD5','16S LD']
summaries=[]
for common in (False,True):
    panel=[a for a in m if not common or a['shared16']=='1']
    orders={a['species']:a['order'] for a in panel}
    n=len(orders)
    assert n==(166 if common else 174)
    for i in range(3):
        hits=[{a['species'] for a in panel if a['assay']==k and a['e'+str(i)]=='1'} for k in assays]
        s,d,p,l=hits
        o=[other[k,i] for k in assays[1:]]
        union=o[1]|o[2]
        added=Counter(orders[x] for x in l-p)
        summaries.append([n,i,*map(len,hits),len(p&l),len(l-p),len(l|p),added['Holothuriida'],added['Elasipodida'],'NA',*map(len,o),len(union)])
        assert len(l|p)==([31,109,158] if common else [31,111,166])[i]
        assert len(union)==[0,0,48][i]
save('counts.csv','panel_n limit S SD SD5 LD overlap_SD5_LD LD_only union_SD5_LD added_Holothuriida added_Elasipodida background_S background_SD background_SD5 background_LD background_union_SD5_LD',summaries)
lookup={a['accession']:a['species'] for a in read(r/'external_panel/panel.csv')}
ext=read(study/'external_membership.csv')
rows=[]
for k in assays:
    for same in (True,False):
        g=[a for a in ext if a['assay']==k and (lookup[a['accession']] in names)==same]
        assert len(g)==(16 if same else 15)
        rows.append([k,same,len(g),*[sum(int(a[e]) for a in g) for e in ('e0','e1','e2')]])
save('additional.csv','assay name_on_full_panel total exact le1 le2',rows)
b=read(study/'sd5_holo3_shared.csv')
assert len(b)==len({a['accession'] for a in b})==1351
sens=[]
for omit in ('none','MN128376.1'):
    g=[a for a in b if a['accession']!=omit]
    counts=Counter(a['species'] for a in g)
    groups=defaultdict(set)
    for a in g: groups[a['sd_insert']].add(a['species'])
    shared={k:v for k,v in groups.items() if len(v)>1}
    sens.append([omit,len(g),len(counts),sum(x==1 for x in counts.values()),len(groups),len(groups)-len(shared),len(set.union(*shared.values())),sum(a['sd_insert'] in shared for a in g)])
key=next(a['sd_insert'] for a in b if a['accession']=='MN128376.1')
assert Counter(a['species'] for a in b if a['sd_insert']==key)=={'Isostichopus badionotus':55,'Stichopus horrens':1}
save('name_sensitivity.csv','omitted records names singleton_names distinct_inserts single_name_inserts names_sharing records_sharing',sens)
pairs=defaultdict(set)
for a in read(study/'collisions.csv'):
    if a['scope']=='same_accessions' and a['assay'] in assays[1:]:
        pairs[a['assay']].add(tuple(sorted(a['species'].split(' | '))))
assert len(pairs)==3 and len(set.intersection(*pairs.values()))==len(set.union(*pairs.values()))==7
save('shared_pairs.csv','assay name_A name_B',[[k,*pair] for k in assays[1:] for pair in sorted(pairs[k])])
# Long format for checking the actual membership behind similar marginal counts.
short=defaultdict(dict)
for a in m:
    if a['assay'] in assays[:3]:
        for i in range(3):
            short[(i,a['species'],a['accession'])][a['assay']]=int(a['e'+str(i)])
assert len(short)==3*174
save('short_comparison.csv','limit species accession S SD SD5',[[*key,*[calls[k] for k in assays[:3]]] for key,calls in sorted(short.items())])
for i in range(3):
    row=[v for k,v in short.items() if k[0]==i]
    for k,l,expected in [(0,1,[0,4,92]),(0,2,[0,24,110]),(1,2,[0,24,130])]:
        assert sum(v[assays[k]]*v[assays[l]] for v in row)==expected[i]
