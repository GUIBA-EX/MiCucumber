"""Offline consistency checks for the working manuscript, tables and inserts."""
import csv,re,zipfile,shutil,subprocess
from collections import Counter,defaultdict
from xml.etree import ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]
p=root/'publications/submission'
r=root/'results/comparison_202612'

def rows(filename):
    with (r/filename).open(newline='') as fp:return list(csv.DictReader(fp))

def vals(row):return [int(row[f'e{i}']) for i in range(3)]
def joined(row):return '/'.join(map(str,vals(row)))
def compact(s):return re.sub(r'\s+','',s).replace('−','-')
def spreadsheet(n):
    with zipfile.ZipFile(p/f'ESM_{n}.xlsx') as z:
        strings=[''.join(t.itertext()) for t in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
        sheet=ET.fromstring(z.read('xl/worksheets/sheet1.xml')).find('{*}sheetData')
        data=[]
        for line in sheet:
            if int(line.get("r"))<8:continue
            values={}
            for c in line.findall('{*}c'):
                val=c.findtext('{*}v','')
                if c.get('t')=='s':val=strings[int(val)]
                if c.get('t')=='inlineStr':val=''.join(c.itertext())
                values[c.get('r')[0]]=val
            data.append([values.get(chr(65+j),'') for j in range(10-n)])
        return data
for i,file in [(1,p/'supplementary_primers.csv'),(2,root/'sequences/all_testing_primers.csv')]:
    with file.open(newline='') as fp:expected=list(csv.reader(fp))[1:]
    assert spreadsheet(i)==expected,(file,'workbook mismatch')
print('PASS: 29 baseline pairs and 66 oligonucleotide records in the two workbooks')
tables={}
for file,figs in [('MiCucumber_revision',3),('Supplementary',6)]:
    text=(p/(file+'.md')).read_text()
    markdown=[[[v.strip() for v in line.strip('|').split('|')] for line in group.splitlines() if not line.startswith('|---')] for group in text.split('\n\n') if group.startswith('|')]
    with zipfile.ZipFile(p/(file+'.docx')) as z:
        x=ET.fromstring(z.read('word/document.xml'))
        table=[[[ ''.join(t.text or '' for t in cell.findall('.//{*}t')) for cell in tr.findall('{*}tc')] for tr in tb.findall('{*}tr')] for tb in x.findall('.//{*}tbl')]
        assert sum(1 for _ in x.findall('.//{*}drawing'))==figs
    assert len(table)==len(markdown)==3
    for i,(a,b) in enumerate(zip(table,markdown)):
        assert a==b,(file,i,'DOCX versus Markdown',[(l,m) for l,m in zip(a,b) if l!=m][:1])
    tables[file]=table
    if shutil.which('pdftotext'):
        pdf=compact(subprocess.check_output(['pdftotext','-layout',str(p/(file+'.pdf')),'-'],text=True))
        for group in table:
            for row in group[1:]:assert compact(''.join(row)) in pdf,(file,row)
        for i in range(1,figs+1):
            assert 'Fig.'+('S' if figs==6 else '')+str(i) in pdf,(file,i)
print('PASS: 6 tables in editable sources and DOCX, 9 figures; PDF rows checked when Poppler is available')
a,b,c=tables['MiCucumber_revision']
d,e,f=tables['Supplementary']
for cells,t in zip(a[1:],rows('../complementarity/oligo_tm.csv'),strict=True):
    assert cells[0]==t['assay'] and cells[2:4]==[t['sequence'],t['variants']]
    assert list(map(float,cells[4].split('–')))==sorted(set(float(t[k]) for k in ('tm_min','tm_max')))
calls=rows('membership.csv')
lookup={}
for row in rows('by_order.csv'):
    assay,order,panel=row['assay'],row['order'],row['panel']
    rs=[x for x in calls if assay==x['assay'] and (order=='ALL' or x['order']==order) and (panel=='full' or x['shared16']=='1')]
    assert len(rs)==len({x['accession'] for x in rs})==int(row['n'])
    assert vals(row)==list(map(sum,zip(*(vals(x) for x in rs))))
    lookup[assay,order,panel]=row
for assay, role, seq, variants, temp, span in a[1:]:
    if assay=='16S SD5':
        assert span=={'F0':'225–229','F29':'225–229','R0':'226','R14':'225','R83':'229'}[role]
assert len(a)==17 and len(b)==9 and len(c)==7
assert len(d)==7 and len(e)==6 and len(f)==13
for line in b[1:]:
    o='ALL' if line[0]=='Total' else line[0]
    assert line[1]==lookup['Holo3',o,'full']['n'] and line[-2]==lookup['COI LD',o,'full']['n']
    for k,i in [('16S SD',2),('16S SD5',3),('16S LD',4),('hol.11',5),('Holo3',6),('COI LD',8)]:
        assert line[i]==joined(lookup[k,o,'full'])
ext=rows('external_membership.csv')
for line in d[1:]:
    assert [joined(lookup[line[0],'ALL',panel]) for panel in ('full','common')]==line[3:5]
    rs=[x for x in ext if x['assay']==line[0]]
    assert len(rs)==31 and '/'.join(str(sum(col)) for col in zip(*(vals(x) for x in rs)))==line[5]
for t,file in [(c,'midori_summary.csv'),(e,'midori_1200.csv')]:
    for line in t[1:]:
        matches=sorted([x for x in rows(file) if x['assay']==line[0]],key=lambda x:int(x['mismatches']))
        assert line[1:]==[f"{int(x['target']):,} / {int(x['nontarget']):,}" for x in matches]
archived=[x for x in rows('../specificity/midori_hits.csv') if x['assay']!='16S SD']
hits=rows('holo3_midori_hits.csv')+rows('sd_midori_hits.csv')+archived
stats=Counter((x['assay'],x['mismatches'],x['target']) for x in hits)
for x in rows('midori_summary.csv'):
    assert all(stats[x['assay'],x['mismatches'],flag]==int(x[key]) for key,flag in [('target','True'),('nontarget','False')])
for line in f[1:]:
    scope={'All':'all','Shared':'same_accessions','One ID':'one_valid_id'}[line[0]]
    matches=[x for x in rows('resolution.csv') if x['scope']==scope and x['assay']==line[1]]
    assert line[2]==f"{int(matches[0]['matched_records']):,}" and line[3:6]==[x['unique']+'/'+x['evaluable'] for x in matches]
    y=next(x for x in rows('species_sharing.csv') if x['scope']==scope and x['assay']==line[1])
    assert line[6]==y['at_least_one_shared_insert']+'/'+y['species']
assert len([x for x in calls if x['assay']=='hol.11' and x['spans_sites']=='0'])==8
assert len({x['accession'] for x in rows('coi_name_conflicts.csv')})==3
assert all(x['genus']==x['species'].split()[0] for x in rows('../complementarity/coi_worms_panel.csv'))
print('PASS: target and external retrieval, MIDORI2 counts, nominal COI classification and insert resolution')
for prefix,n,distinct in [('sd',1255,427),('sd5',1351,490)]:
    sd=defaultdict(set)
    ho=defaultdict(set)
    shared=rows(prefix+'_holo3_shared.csv')
    assert len({x['accession'] for x in shared})==len(shared)==n
    for x in shared:
        assert x['sd_insert'][6:-5]==x['holo3_insert']
        sd[x['sd_insert']].add(x['accession'])
        ho[x['holo3_insert']].add(x['accession'])
    assert len(sd)==len(ho)==distinct and set(map(frozenset,sd.values()))==set(map(frozenset,ho.values()))
    print(f'PASS: {prefix.upper()} and Holo3 group {n} accessions identically into {distinct} groups')
for j in range(3):
    def ids(name):
        return {x['accession'] for x in calls if x['assay']==name and vals(x)[j]}
    assert ids('16S SD')<=ids('16S SD5')
    for x in rows('overlap.csv'):
        if x['mismatches']!=str(j):continue
        A,B=ids(x['first']),ids(x['second'])
        assert [len(A&B),len(A-B),len(B-A),174-len(A|B)]==[int(x[k]) for k in ('both','first_only','second_only','neither')]
    for name in ('SD','SD5'):
        for panel in ('panel','design'):
            test=next(x for x in rows('sd_sensitivity.csv') if x['panel']==panel and x['assay']==name and x['mode']=='full' and x['mismatches']==str(j))
            subset=[x for x in calls if x['assay']=='16S '+name and (panel=='panel' or x['order']!='Apodida')]
            assert int(test['n'])==len(subset) and int(test['hits'])==sum(vals(x)[j] for x in subset)
assert len({x['accession'] for x in rows('shared_inserts_panel.csv')})==455
sens=rows('sd_sensitivity.csv')
assert len(sens)==84
for mode,panel,threshold,expected in [
    ('full','design',1,{'SD5 minus R83':83,'SD5 minus F29':51,'SD5 minus R14':57}),
    ('full','non_target',2,{'SD':2, 'SD5':3, 'SD5 with unextended R83':8}),
    ('omit_5prime_base','non_target',2,{'SD':237,'SD5':261})]:
    selected={x['assay']:int(x['hits']) for x in sens if x['mode']==mode and x['panel']==panel and int(x['mismatches'])==threshold}
    assert all(selected[k]==v for k,v in expected.items())
for filename in ['README.md','README.zh-CN.md']:
    text=(root/filename).read_text()
    for assay in ('16S SD','16S SD5','16S LD','Holo3','hol.11'):
        slots=[joined(lookup[assay,'ALL',panel]).replace('/', ' / ') for panel in ('common','full')]
        slots.append(' / '.join(f"{int(x['nontarget']):,}" for x in rows('midori_summary.csv') if x['assay']==assay))
        assert assay+' | '+' | '.join(slots)+' |' in text,(filename,assay)
print('PASS: SD, SD5, cross-assay overlaps and the 169-species design subset')
