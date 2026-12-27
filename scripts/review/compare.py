"""December working revision. Only documented mitochondrial reference records are compared.
Run with Python >=3.11, Biopython and Cutadapt 5.0. See results/comparison_202612/README.md.
"""
import csv, gzip, hashlib, json, os, re, subprocess, zipfile
from collections import Counter, defaultdict
from pathlib import Path
from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqIO.FastaIO import SimpleFastaParser

ROOT=Path(__file__).resolve().parents[2]
RES=ROOT/'results'
OUT=RES/'comparison_202612'
TMP=ROOT/'work/review/december'
DB=TMP.parent/'midori'
for directory in (OUT,TMP): directory.mkdir(parents=True,exist_ok=True)
CUT=os.environ.get('CUTADAPT','cutadapt')

def read(path):
    with (ROOT/path).open(newline='') as f:
        return list(csv.DictReader(f))

def write(name, rows, dest=OUT):
    with (dest/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def search(assay, infile, e):
    # Match the archived review settings, including full-length required ends.
    gene,ff,rr=assays[assay]
    hits={}
    for f in ff:
        for r in rr:
            rc=str(Seq(r).reverse_complement())
            adapter=f'{f};min_overlap={len(f)};required...{rc};min_overlap={len(rc)};required'
            dest=TMP/f'matches_{os.getpid()}.fasta'
            subprocess.run([CUT,'-j','4','-g',adapter,'-e',str(e),'--no-indels',
                            '--revcomp','--discard-untrimmed','-o',str(dest),str(infile)],
                           check=True,stdout=subprocess.DEVNULL)
            with dest.open() as fp:
                for title,seq in SimpleFastaParser(fp):
                    if len(seq)>=50 and (100 if gene=='COI' else 150)<=len(f)+len(seq)+len(r)<=500:
                        hits.setdefault(title.split()[0],seq.upper())
            dest.unlink()
    return hits

oligos={r.id:str(r.seq) for r in SeqIO.parse(ROOT/'sequences/detailed_assays.fasta','fasta')}
assays={}
s=next(r for r in read('sequences/primer_pairs.csv') if r['name']=='S')
assays['16S S']=('16S',[s['F']],[s['R']])
SD_ASSAYS=('16S SD','16S SD5')
for a in (*SD_ASSAYS,'16S LD','COI LD'):
    assays[a]=(a.split()[0],*[[v for k,v in oligos.items() if k.startswith(a.replace(' ','-')+'_'+d)] for d in 'FR'])
for a,dims in zip(SD_ASSAYS,[(1,1),(2,3)],strict=True):
    assert tuple(map(len,assays[a][1:]))==dims,(a,'check detailed_assays.fasta')
    assert all(set(x)<=set(y) for x,y in zip(assays['16S SD'][1:],assays[a][1:]))
# Licuanan & Matias 2022, Table 1. Manuputty et al. 2026, Table 3.
assays['hol.11']=('16S',['AGACGAGAAGACCCTGTC'],['CAATCCAACATCGAGGTC'])
assays['Holo3']=('16S',['GAGAAGACCCTGTCGAGCTT'],['GCTGTTATCCCTGCGGTA'])
names=[a for a in assays if assays[a][0]=='16S']
windows={r['locus']:tuple(int(r[k]) for k in ('F_start','F_end','R_start','R_end')) for r in read('figures/current_region_coordinates.csv')}
coords={'16S S':windows['S'],'16S SD':windows['S'],'16S SD5':(954,977,1156,1182),'16S LD':windows['L'],
        'hol.11':(960,977,1209,1226),'Holo3':(964,983,1151,1168)}

# For the mixture require the entire outermost footprint for panel eligibility.
assert max(map(len,assays['16S SD5'][1]))==24 and max(map(len,assays['16S SD5'][2]))==27

def families_16s():
    families={}
    for item in json.loads((RES/'species_qc/gbif_matches.json').read_text()):
        m=item.get('match',{})
        if m.get('family'):
            families[item['name']]=m['family']
            if m.get('canonicalName'):families[m['canonicalName']]=m['family']
    for m in json.loads((RES/'species_qc/gbif_accepted.json').read_text()).values():
        if m.get('species') and m.get('family'):families[m['species']]=m['family']
    return families

def current_midori_hits():
    # The archived SD calculation included a third oligo. Use only the
    # unchanged LD and hol.11 entries from that table in the current comparison.
    old=[r for r in read(RES/'specificity/midori_hits.csv') if r['assay'] not in SD_ASSAYS]
    return old + read(OUT/'sd_midori_hits.csv') + read(OUT/'holo3_midori_hits.csv')

def evaluability():
    aln={r.id:str(r.seq).upper() for r in SeqIO.parse(RES/'species_qc/curated_alignment.fasta','fasta')}
    anchor=aln['AB525437.1']
    cols=[i for i,b in enumerate(anchor) if b!='-']
    for a in ('hol.11','Holo3'):
        f1,f2,r1,r2=coords[a]
        ref=anchor.replace('-','')
        assert ref[f1-1:f2]==assays[a][1][0] and ref[r1-1:r2]==str(Seq(assays[a][2][0]).reverse_complement())
    def spans(seq,lo,hi):
        start,end=cols[lo-1],cols[hi-1]
        window=seq[start:end+1].replace('-','')
        return (len(seq)-len(seq.lstrip('-'))<=start and len(seq.rstrip('-'))>end
                and set(window)<=set('ACGT') and 10*len(window)>=9*(hi-lo+1))
    return {a:{ac for ac,seq in aln.items() if spans(seq,f,g) and spans(seq,r,t)}
            for a,(f,g,r,t) in coords.items()}

def midori(gene):
    info=next(i for i in json.loads((RES/'specificity/manifest.json').read_text()) if ('_lrRNA_' if gene=='16S' else '_CO1_') in i['member'])
    archive=DB/Path(info['member']).name
    with archive.open('rb') as fp:
        assert hashlib.file_digest(fp,'sha256').hexdigest()==info['sha256']
    best={}
    with gzip.open(archive,'rt') as fp:
        for title,seq in SimpleFastaParser(fp):
            fields=dict(re.findall(r'(?:tax=|,)([kpcofgs]):([^,;]+)',title))
            sp=re.sub(r'_\d+$','',fields.get('s','')).strip()
            if not sp or sp.lower() in ('unclassified','unknown') or ' sp.' in sp:continue
            if sp not in best or len(seq)>len(best[sp][0]):
                best[sp]=(seq.upper(),fields.get('p',''),fields.get('c',''),title.split(';')[0])
    fasta=TMP/f'{gene}_species.fasta'
    meta={}
    with fasta.open('w') as f:
        for i,(sp,(seq,ph,cl,acc)) in enumerate(sorted(best.items()),1):
            key=f'{gene}_{i}'
            meta[key]=dict(species=sp,phylum=ph,class_=cl,target='Holothuroidea' in cl,accession=acc)
            f.write(f'>{key}\n{seq}\n')
    return fasta,meta

def background():
    rows=[]
    expected={(r['assay'],int(r['mismatches'])):(int(r['target']),int(r['nontarget'])) for r in read(RES/'specificity/midori_summary.csv')}
    extra=[]; sd_hits=[]
    for gene in ('16S','COI'):
        fasta,meta=midori(gene)
        targets=sum(d['target'] for d in meta.values())
        assert len(meta)=={'16S':119214,'COI':242979}[gene]
        for a in [*SD_ASSAYS,'Holo3','16S LD','hol.11','COI LD']:
            if assays[a][0]!=gene:continue
            for e in range(3):
                found=search(a,fasta,e)
                n=sum(meta[k]['target'] for k in found)
                bg=len(found)-n
                if a not in SD_ASSAYS and (a,e) in expected:assert (n,bg)==expected[a,e],(a,e,n,bg)
                if a=='Holo3' or a in SD_ASSAYS:
                    records=extra if a=='Holo3' else sd_hits
                    records.extend(dict(assay=a,mismatches=e,**meta[k],insert_length=len(found[k])) for k in sorted(found))
                rows.append(dict(assay=a,mismatches=e,target=n,nontarget=bg,total=n+bg,
                                 available_target_labels=targets,available_other_labels=len(meta)-targets))
                print(a,e,n,bg,flush=True)
        del meta
    assert len(rows)==18
    write('midori_summary.csv',rows)
    write('holo3_midori_hits.csv',extra)
    write('sd_midori_hits.csv',sd_hits)

def panels():
    raw=TMP/'16S.fasta'
    with zipfile.ZipFile(ROOT/'reproducibility/frozen/xs_inputs.zip') as z:
        raw.write_bytes(z.read('target.fasta'))
    coifile=ROOT/'markers/12S_COI/COI/all_eligible.fasta'
    panel={r['accession']:r for r in read(RES/'species_qc/panel_S.csv')}
    coi={r['accession']:r for r in read(RES/'complementarity/coi_worms_panel.csv')}
    assert set(panel)=={r['accession'] for r in read(RES/'species_qc/panel_L.csv')}
    evaluable=evaluability()
    shared=set(panel).intersection(*evaluable.values())
    print('site coverage', {a:len(aids) for a,aids in evaluable.items()},'intersection',len(shared))
    cov=[]; membership=[]; ext=[]; extrows=[]
    found={}; extra=[]; sd_inserts=[]
    families=families_16s()
    audit={r['accession']:r for r in read(RES/'species_qc/sequence_audit.csv')}
    external=read(RES/'external_panel/predictions.csv')
    for a,(gene,ff,rr) in assays.items():
        source=coifile if gene=='COI' else raw
        reps=coi if gene=='COI' else panel
        h=[search(a,source,e) for e in range(3)]
        found[a]=[set(x)&set(reps) for x in h]
        assert found[a][0]<=found[a][1]<=found[a][2]
        print(a,list(map(len,found[a])),flush=True)
        if a=='Holo3':
            for ac,seq in sorted(h[2].items()):
                if ac in audit and audit[ac]['accepted_name']:
                    extra.append(dict(accession=ac,species=audit[ac]['accepted_name'],order=audit[ac]['order'],insert=seq,panel=int(ac in reps)))
        if a in SD_ASSAYS:
            for ac,seq in sorted(h[2].items()):
                if ac not in audit or not audit[ac]['accepted_name']:continue
                name=audit[ac]['accepted_name']
                sd_inserts.append(dict(assay=a,accession=ac,species=name,genus=name.split()[0],
                                       family=families.get(name,''),order=audit[ac]['order'],
                                       insert=seq,length=len(seq),panel=int(ac in reps)))
        for ac,r in sorted(reps.items()):
            membership.append(dict(assay=a,accession=ac,species=r.get('species',r.get('organism')),order=r['order'],
                                   spans_sites=int(ac in evaluable[a]) if gene=='16S' else 1,
                                   shared16=int(ac in shared) if gene=='16S' else '',
                                   **{f'e{i}':int(ac in b) for i,b in enumerate(found[a])}))
        portions={'full':set(reps)}
        if gene=='16S':portions['common']=shared
        for p,ids in portions.items():
            for o in ['ALL']+sorted({reps[ac]['order'] for ac in ids}):
                sub={ac for ac in ids if o=='ALL' or reps[ac]['order']==o}
                cov.append(dict(panel=p,assay=a,order=o,n=len(sub),**{f'e{i}':len(b&sub) for i,b in enumerate(found[a])}))
        if a in ('16S S','16S LD','COI LD'):
            old=read(RES/('visualization/16S_S/target_inserts.csv' if a=='16S S' else 'resolution/target_inserts.csv'))
            assert all(h[2].get(r['accession'])==r['insert'] for r in old if r['assay']==a)
        # A sensitivity analysis on exactly the same 31 external accessions.
        # Count retrieval, without assuming each short fragment spans each assay.
        if gene=='16S':
            outside=RES/'external_panel/16S_target.fasta'
            eligible={r['accession'] for r in external if r['role']=='target' and r['gene']=='16S'}
            assert len(eligible)==31
            scores=[set(search(a,outside,e)) for e in range(3)]
            ext.append(dict(assay=a,n=len(eligible),**{f'e{i}':len(b&eligible) for i,b in enumerate(scores)}))
            for ac in sorted(eligible):
                extrows.append(dict(assay=a,accession=ac,**{f'e{i}':int(ac in b) for i,b in enumerate(scores)}))
    assert all(x<=y for x,y in zip(found['16S SD'],found['16S SD5']))
    write('sd_inserts.csv',sd_inserts)
    write('by_order.csv',cov)
    write('membership.csv',membership)
    write('external_31.csv',ext)
    write('external_membership.csv',extrows)
    write('holo3_inserts.csv',extra)
    overlap=[]
    pairs=[SD_ASSAYS]+[(a,b) for a in SD_ASSAYS for b in ('16S LD','Holo3')]
    for a,b in pairs+[('16S LD','Holo3'),('hol.11','Holo3')]:
        for j in range(3):
            x,y=found[a][j],found[b][j]
            overlap.append(dict(first=a,second=b,mismatches=j,both=len(x&y),first_only=len(x-y),second_only=len(y-x),neither=len(panel)-len(x|y)))
    write('overlap.csv',overlap)

if __name__=='__main__':
    import argparse
    cli=argparse.ArgumentParser()
    cli.add_argument('task',choices=['panels','background','all'],default='all',nargs='?')
    task=cli.parse_args().task
    assert subprocess.check_output([CUT,'--version'],text=True).strip()=='5.0'
    if task in ('panels','all'):panels()
    if task in ('background','all'):background()
