"""Reconcile existing inserts, compare identically sampled records and audit label conflicts."""
from compare import RES, OUT, TMP, SD_ASSAYS, read, write, families_16s, current_midori_hits
from collections import defaultdict, Counter
import json,os,re,subprocess

def clean(name):
    return re.sub(r'\s*\([^)]*\)','',name or '').strip()

def load(path):
    return json.loads((RES/path).read_text())

families=families_16s()
valid={r['AphiaID']:r for r in load('comparison_202612/worms_accepted.json')}
choices={n:[x for x in rs if x.get('rank')=='Species' and x.get('class')=='Holothuroidea'
            and clean(x.get('scientificname')).casefold()==clean(n).casefold()]
         for n,rs in load('resolution/worms_results.json').items()}
ambiguous={n for n,rs in choices.items() if len({x['valid_AphiaID'] for x in rs})>1}
names={r['accession']:r['species'] for r in read('markers/12S_COI/COI/target_panel.csv')}
members=read(OUT/'membership.csv')
coi=[r for r in members if r['assay']=='COI LD']
ambigrows=[]
for r in coi:
    original=names[r['accession']]
    if original not in ambiguous:continue
    for x in choices[original]:
        ambigrows.append(dict(accession=r['accession'],original=original,source_name=x['scientificname'],
                             authority=x['authority'],valid_name=x['valid_name'],valid_id=x['valid_AphiaID']))
write('coi_name_conflicts.csv',ambigrows)
robust=[r for r in coi if names[r['accession']] not in ambiguous]
write('coi_sensitivity.csv',[dict(panel=k,n=len(rs),**{f'e{i}':sum(int(r[f'e{i}']) for r in rs) for i in range(3)})
                             for k,rs in [('reported',coi),('one_valid_id',robust)]])
allrows=[r for r in read(RES/'resolution/target_inserts.csv') if r['assay'] not in SD_ASSAYS]
allrows += read(OUT/'sd_inserts.csv') + read(RES/'visualization/16S_S/target_inserts.csv')
allrows += [dict(r,assay='Holo3',family='') for r in read(OUT/'holo3_inserts.csv')]
groups=defaultdict(dict)
stats=defaultdict(Counter)
for r in allrows:
    a=r['assay']
    stats[a]['labelled_inputs']+=1
    if a=='COI LD':
        name=r['species']
        if not choices.get(name):
            stats[a]['no_exact_name']+=1
            continue
        m=choices[name][0]
        r['species']=clean(m.get('valid_name') or name)
        r['family']=valid.get(m['valid_AphiaID'],m).get('family') or ''
        r['conflict']=name in ambiguous
    else:r['family']=families.get(r['species'],r['family'])
    r['genus']=r['species'].split()[0]
    if set(r['insert'])-set('ACGT'):
        stats[a]['ambiguous_bases']+=1
        continue
    groups[a][r['accession']]=r
    stats[a]['included']+=1
write('insert_flow.csv',[dict(assay=a,**{k:s[k] for k in ('labelled_inputs','no_exact_name','ambiguous_bases','included')}) for a,s in sorted(stats.items())])
shared=set.intersection(*(set(rs) for a,rs in groups.items() if a not in ('COI LD','16S S')))
summary=[];shared_species=[];collisions=[]
def describe(a,selection,scope):
    group=defaultdict(list)
    for ac in sorted(selection):group[selection[ac]['insert']].append(selection[ac])
    labels={r['species'] for r in selection.values()}
    shared_labels=set()
    for seq,rs in group.items():
        species=sorted({r['species'] for r in rs})
        if len(species)>1:
            shared_labels.update(species)
            collisions.append(dict(scope=scope,assay=a,species=' | '.join(species),records=len(rs),
                                   accessions=' | '.join(r['accession'] for r in rs),insert=seq))
    for rank in ('species','genus','family'):
        sets=[{r[rank] for r in rs} for rs in group.values() if all(r[rank] for r in rs)]
        summary.append(dict(scope=scope,assay=a,rank=rank,unique=sum(len(s)==1 for s in sets),
                            evaluable=len(sets),matched_records=len(selection)))
    shared_species.append(dict(scope=scope,assay=a,species=len(labels),at_least_one_shared_insert=len(shared_labels),
                               only_exclusive_inserts=len(labels-shared_labels)))
for a,rs in sorted(groups.items()):
    describe(a,rs,'all')
    if a=='COI LD':describe(a,{k:r for k,r in rs.items() if not r['conflict']},'one_valid_id')
    elif a!='16S S':describe(a,{k:rs[k] for k in shared},'same_accessions')
write('resolution.csv',summary)
write('collisions.csv',collisions)
write('species_sharing.csv',shared_species)
write('shared_inserts_panel.csv',[dict(accession=ac,species=groups['Holo3'][ac]['species']) for ac in sorted(shared)])
old=read(RES/'resolution/resolution.csv')
for row in old:
    if row['assay'] in SD_ASSAYS:continue
    updated=next(x for x in summary if x['scope']=='all' and x['assay']==row['assay'] and x['rank']==row['rank'])
    assert all(str(updated[k])==v for k,v in row.items()),(updated,row)
# Test agreement of equivalence classes, irrespective of amplicon endpoints.
def partition(a):
    mapping=defaultdict(set)
    for ac in shared:mapping[groups[a][ac]['insert']].add(ac)
    return {frozenset(ids) for ids in mapping.values()}
parts={a:partition(a) for a in (*SD_ASSAYS,'16S LD','hol.11','Holo3')}
pairs=[]
for a,b in [(name,'Holo3') for name in (*SD_ASSAYS,'16S LD','hol.11')]:
    same=parts[a]&parts[b]
    pairs.append(dict(first=a,second=b,groups_first=len(parts[a]),groups_second=len(parts[b]),
                      identical_groups=len(same),records_in_identical_groups=sum(map(len,same))))
write('partition_overlap.csv',pairs)
# Regenerate the representative alignments and their exact input indices.
for a,stem in [('16S SD','SD'),('16S SD5','SD5'),('hol.11','hol11'),('Holo3','Holo3')]:
    rows=sorted((r for r in groups[a].values() if r['panel']=='1'),
                key=lambda r:(r['order'],r['species'],r['accession']))
    expected={m['accession'] for m in members if m['assay']==a and m['e2']=='1'}
    assert {r['accession'] for r in rows}==expected and all(r['family'] for r in rows),a
    fasta=TMP/f'{stem}.fasta'
    fasta.write_text(''.join(f">{i}\n{r['insert']}\n" for i,r in enumerate(rows)))
    with (OUT/f'{stem}_matrix_aligned.fasta').open('w') as fp:
        subprocess.run([os.environ.get('MAFFT','mafft'),'--quiet','--auto','--thread','1',str(fasta)],stdout=fp,check=True)
    write(f'{stem.lower()}_matrix_index.csv',[dict(index=i,accession=r['accession'],species=r['species'],
          genus=r['genus'],family=r['family'],order=r['order']) for i,r in enumerate(rows)])

# Pairwise comparison independent of the five-assay intersection.
for a in SD_ASSAYS:
    sd,ho=groups[a],groups['Holo3']
    prefix=a.split()[1].lower()
    joint=sorted(sd.keys() & ho.keys())
    membership=[]
    for ac in joint:
        left,right=sd[ac]['insert'],ho[ac]['insert']
        assert sd[ac]['species']==ho[ac]['species']
        offset=left.find(right)
        membership.append(dict(accession=ac,species=sd[ac]['species'],sd_insert=left,holo3_insert=right,
                               left_extra=offset,right_extra=len(left)-offset-len(right) if offset>=0 else ''))
    write(f'{prefix}_holo3_shared.csv',membership)
    fwd=defaultdict(set);back=defaultdict(set)
    for r in membership:
        fwd[r['sd_insert']].add(r['holo3_insert'])
        back[r['holo3_insert']].add(r['sd_insert'])
    write(f'{prefix}_holo3_partition.csv',[dict(records=len(joint),species=len({r['species'] for r in membership}),
        sd_groups=len(fwd),holo3_groups=len(back),sd_split=sum(len(v)>1 for v in fwd.values()),
        holo3_split=sum(len(v)>1 for v in back.values()),nested=sum(r['left_extra']>=0 for r in membership))])
