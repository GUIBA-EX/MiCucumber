"""Check editable documents against the source tables and archived calls, offline."""
import csv
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parents[1]
pub = root / 'publications/submission'
data = root / 'Data_S1'
if not __debug__:
    sys.exit('Assertions must be enabled')

def norm(value):
    return re.sub(r'\s+', '', value).replace('−','-')

def rows(path):
    with path.open(newline='', encoding='utf-8-sig') as handle:
        return list(csv.DictReader(handle))

def check_document(stem, figures, ntables, columns):
    text = (pub / (stem+'.md')).read_text()
    tables = [[[norm(x) for x in row.strip('|').split('|')]
               for i,row in enumerate(group.splitlines()) if i != 1]
              for group in text.split('\n\n') if group.startswith('|')]
    with zipfile.ZipFile(pub / (stem+'.docx')) as file:
        x = ET.fromstring(file.read('word/document.xml'))
    ns = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    parsed = [[[norm(''.join(t.text or '' for t in cell.findall('.//{*}t')))
               for cell in row.findall('{*}tc')] for row in table.findall('{*}tr')]
               for table in x.findall('.//{*}tbl')]
    assert len(parsed) == ntables and parsed == tables, stem
    assert len(x.findall('.//{*}drawing')) == figures
    assert any(c.get(ns+'num')==str(columns) for c in x.findall('.//{*}cols'))
    body = x.find('{*}body')
    justified = [p for p in body.findall('{*}p')
                 if any(j.get(ns+'val')=='both' for j in p.findall('./{*}pPr/{*}jc'))]
    assert len(justified) >= (27 if columns==2 else 20), stem
    if shutil.which('pdftotext'):
        pdf = subprocess.check_output(['pdftotext','-layout',str(pub / (stem+'.pdf')),'-'],text=True)
        assert len([p for p in pdf.split('\f') if p.strip()]) == (10 if columns==2 else 6)
        flat = norm(pdf)
        for table in tables:
            for row in table[1:]:
                assert ''.join(row) in flat, (stem,row)
    return tables

main = check_document('MiCucumber_revision',3,4,2)
support = check_document('Supplementary',2,6,1)
pairs = rows(data / 'sequences/MiCucumber_pairs_with_spans.csv')
assert main[0][1:] == [[p[k] for k in ('gene','window','name','F','R','span_bp')] for p in pairs]
assert {r[2] for r in main[1][1:]} <= {p['sequence_5to3'] for p in rows(data / 'sequences/all_testing_primers.csv')}
summary = rows(data / 'results/revision/counts.csv')
for i,key in enumerate(('S','SD','SD5','LD','union_SD5_LD'),1):
    counts = [int(row[key]) for row in summary if row['panel_n']=='174']
    assert main[2][i][1:4] == [f'{k}({k/174:.1%})' for k in counts]
    assert main[2][i][4] == ('Notscreened' if key=='S' else summary[2]['background_'+key])
with tempfile.TemporaryDirectory() as tmp:
    copy = Path(tmp) / 'Data_S1'
    shutil.copytree(data, copy, ignore=shutil.ignore_patterns('work','downloads','.venv','__pycache__'))
    subprocess.run([sys.executable, str(copy / 'scripts/review_summary.py')],check=True)
    for p in (data / 'results/revision').glob('*.csv'):
        assert (copy / p.relative_to(data)).read_bytes()==p.read_bytes(), p
print('PASS document tables, justified paragraphs, column layouts, figures and five regenerated summaries')
