from pathlib import Path
import csv,re
root=Path(__file__).resolve().parents[1]
def read(path):
 with (root/path).open(newline='') as f:return list(csv.DictReader(f))
def find(rows,**kwargs):return next(r for r in rows if all(r[k]==str(v) for k,v in kwargs.items()))
main=(root/'publications/submission/MiCucumber_revision.md').read_text()
directory='results/comparison_202612/'
counts=[x for x in read(directory+'by_order.csv') if x['panel']=='full']
coi=[x for x in counts if x['assay']=='COI LD']
bg=read(directory+'midori_summary.csv')
resolution=[x for x in read(directory+'resolution.csv') if x['scope']=='all']
for assay,n,exact,one,two in [('16S SD',174,0,24,130),('16S SD5',174,5,84,158),('Holo3',174,150,172,174),('16S LD',174,29,66,99),('hol.11',174,122,161,163)]:
 r=find(counts,assay=assay,order='ALL');assert [int(r[k]) for k in ('n','e0','e1','e2')]==[n,exact,one,two]
r=find(coi,order='ALL');assert [int(r[k]) for k in ('n','e0','e1','e2')]==[274,10,58,118]
for assay,target,other in [('16S SD',153,2),('16S SD5',179,3),('Holo3',202,34148),('16S LD',115,45),('COI LD',121,0),('hol.11',193,49352)]:
 r=find(bg,assay=assay,mismatches=2);assert (int(r['target']),int(r['nontarget']))==(target,other)
for assay,n,d in [('16S SD',417,427),('16S SD5',480,490),('Holo3',507,518),('16S LD',338,346),('COI LD',666,683),('hol.11',516,525)]:
 r=find(resolution,assay=assay,rank='species');assert (int(r['unique']),int(r['evaluable']))==(n,d)
seq={};name=None
for line in (root/'sequences/detailed_assays.fasta').read_text().splitlines():
 if line.startswith('>'):name=line[1:];assert name not in seq;seq[name]=''
 else:seq[name]+=line.strip()
assert len(seq)==12 and all(s in main for s in seq.values())
all_rows=read('sequences/all_testing_primers.csv')
assert len(all_rows)==66 and len({r['id'] for r in all_rows})==66
all_fasta={};current=None
for line in (root/'sequences/all_testing_primers.fasta').read_text().splitlines():
 if line.startswith('>'):current=line[1:];assert current not in all_fasta;all_fasta[current]=''
 else:all_fasta[current]+=line.strip()
assert all_fasta=={r['id']:r['sequence_5to3'] for r in all_rows}
assert sum(bool(r['supplement']) for r in all_rows)==3
assert set(seq.values()) <= set(all_fasta.values())
assert seq['16S-SD_F']==all_fasta['MiCucumber-16S-SD_F']
assert seq['16S-SD_R']==all_fasta['MiCucumber-16S-SD_R']
assert len(set(all_fasta.values()))==61
for assay,forward,reverse in [('SD',1,1),('SD5',2,3)]:
 prefix='16S-'+assay+'_'
 pairs={k:v for k,v in seq.items() if k.startswith(prefix)}
 assert [sum(k.startswith(prefix+d) for k in pairs) for d in 'FR']==[forward,reverse]
 assert all(all_fasta['MiCucumber-'+k]==v for k,v in pairs.items())
 with (root/'sequences'/(assay+'.fasta')).open() as fp:
  assert fp.read()==''.join('>'+k+'\n'+v+'\n' for k,v in pairs.items())
assert seq['16S-SD_F']==seq['16S-SD5_F0']
assert seq['16S-SD_R']==seq['16S-SD5_R0']
assert 'SD_main' not in main
for filename in ("README.md", "README.zh-CN.md"):
 text=(root/filename).read_text()
 assert all(primer in text for primer in seq.values()), filename
 assert "figures/MiCucumber_overview_current.png" in text, filename
assert "funding and competing interests" not in main.lower()
assert len(read('publications/submission/supplementary_primers.csv'))==29
for f in ['README.md','README.zh-CN.md','publications/submission/MiCucumber_revision.md','publications/submission/Supplementary.md']:
 p=root/f
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if link.startswith(('https://','http://','#','mailto:')):continue
  assert (p.parent/link.split('#')[0]).exists(),(f,link)
for file in ['MiCucumber_revision.pdf','Supplementary.pdf']:
 assert (root/'publications/submission'/file).read_bytes().startswith(b'%PDF-')
assert main.count('**Table ')==3 and sum(main.count('**Fig. '+str(n)+'**') for n in (1,2,3))==3
print('PASS: matching, taxonomy panels, MIDORI2 hits, reference resolution, primer sequences and document links')

supp=(root/'publications/submission/Supplementary.md').read_text()
assert all(supp.count('**Fig. S'+str(n)+'**')==1 for n in range(1,7))
for text in (main,supp,(root/'publications/submission/Cover_letter.md').read_text()):
 assert 'xf@g.ecc.u-tokyo.ac.jp' in text and 'Fei Xia' in text
 assert not any(x in text for x in ('Xinming Liu','liuxm@gxtcmu.edu.cn','Guangxi University'))
reps=read('publications/submission/figures/Fig1_representatives.csv')
assert len(reps)==len({r['accession'] for r in reps})==31
assert len({r['order'] for r in reps})==7 and len({r['family'] for r in reps})==21
ordinary=read('results/visualization/16S_S/target_matches.csv')
assert [int(r['matched_species']) for r in ordinary]==[5,26,110]
print('PASS: authorship, figure numbering, representative accessions and ordinary S counts')
