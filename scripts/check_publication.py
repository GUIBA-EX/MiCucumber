"""Check publication metadata, local links and every released oligo across formats."""
from pathlib import Path
from datetime import date
import hashlib,json,re,subprocess
from pypdf import PdfReader
root=Path(__file__).resolve().parents[1];p=root/'publications';c=json.loads((p/'release.json').read_text())
name,title,version=c['project'],c['title'],c['version'];day=date.fromisoformat(c['date']);url=f'https://github.com/GUIBA-EX/{name}/blob/preprint-v{version}/publications/{name}_preprint.pdf'
md=p/f'{name}_preprint.md';paper=md.read_text()
readme_status=f'Preprint v{version} · {day.day} {day:%B %Y}'
status=f'{readme_status} · Not peer reviewed'
assert paper.startswith('# '+title+'\n') and '\n**Fei Xia**\n' in paper and status in paper
files=[root/f for f in c['readmes']]+[md,p/'README.md']
for f in files:
 s=f.read_text()
 for link in re.findall(r'\]\(([^)]+)\)',s):
  if link.startswith(('https://','http://','#','mailto:')):continue
  relative=link.split('#')[0]
  target=f.parent/relative
  assert (target.is_dir() if relative.endswith('/') else target.is_file()),(f,link)
 versions=re.findall(r'preprint-v(1\.\d+)',s);assert all(v==version for v in versions),(f,versions)
# Version metadata belongs to the archived manuscript page. The two top-level
# READMEs index the current revision and link the complete catalogue.
archive=(p/'README.md').read_text()
assert title in archive and url in archive and f'Computational preprint v{version}.' in archive
assert f'**{readme_status}**' in archive.splitlines()
for file in c['readmes']:
 s=(root/file).read_text()
 assert '# '+name in s and '**Fei Xia**' in s, file
 for link in ('CITATION.cff','publications/submission/MiCucumber_revision.pdf','sequences/all_testing_primers.fasta'):
  assert f']({link})' in s, (file,link)
cff=(root/'CITATION.cff').read_text();bib=(root/'CITATION.bib').read_text()
assert cff.count(f'title: "{title}"')==2 and f'date-released: "{day}"' in cff
assert re.findall(r'version: "([^"]+)"',cff)==[version,version]
assert url in cff and url in bib and title in bib and f'version = {{{version}}}' in bib
pdf=p/f'{name}_preprint.pdf';reader=PdfReader(pdf)
assert reader.metadata.author=='Fei Xia' and reader.metadata.title==title
text=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True);flat=re.sub(r'\s+','',text)
assert re.sub(r'\s+','',status) in flat
seqs={};key=None
for line in (root/c['fasta']).read_text().splitlines():
 if line.startswith('>'):
  key=line[1:];assert key not in seqs;seqs[key]=''
 elif line.strip():
  assert key is not None;seqs[key]+=line.strip()
for key,seq in seqs.items():assert seq and seq in flat and seq in paper,(key,'primer missing')
catalogue={}
for line in (root/'sequences/MiCucumber_XS-XL.fasta').read_text().splitlines():
 if line.startswith('>'):
  key=line[1:];assert key not in catalogue;catalogue[key]=''
 elif line.strip():catalogue[key]+=line.strip()
# The archived FASTA and both v1.8 documents are checked in full above.
# Compare the 17 retained pairs using their versioned catalogue identifiers.
shared=set(catalogue) & set(seqs)
assert len(shared)==34
for key in shared:assert catalogue[key]==seqs[key],(key,'retained primer differs from the archive')
for i,page in enumerate(reader.pages):assert len((page.extract_text() or '').strip())>150 or len(page.images)>0,('near-empty page',i+1)
# Figure captions must be visible as text, rather than only image alt attributes.
for num in re.findall(r'\*\*Figure ([\d]+[a-z]?)\.',paper):assert f'Figure{num}.' in flat,num
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
report=json.loads((p/'publication_check.json').read_text())
for key,value in dict(project=name,version=version,date=str(day),author='Fei Xia',pages=len(reader.pages),oligos=len(seqs),status='PASS').items():
 assert report[key]==value,(key,'archived report differs')
assert report['artifacts']=={str(f.relative_to(root)):sha(f) for f in [md,pdf,root/c['fasta']]},'archived artifact digest mismatch'
print(name,version,'PASS:',len(reader.pages),'pages,',len(seqs),'oligos')
