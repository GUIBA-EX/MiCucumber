"""Validate the current, self-contained Data S1 and the repository download paths."""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

from sync_readme import render

root = Path(__file__).resolve().parents[1]
data = root / 'Data_S1'
if not __debug__:
    sys.exit('Assertions must be enabled')
en = (root / 'README.md').read_text()
zh = (root / 'README.zh-CN.md').read_text()
assert en == render(), 'Run python3 scripts/sync_readme.py'
assert en.startswith('**English** · [简体中文](README.zh-CN.md)')
assert zh.startswith('[English](README.md) · **简体中文**')
assert 'P-45' not in en + zh
assert en.split('## References\n')[1].split('\n---\n')[0] == zh.split('## 参考文献\n')[1].split('\n---\n')[0]

def homepage_data(page):
    images = re.findall(r'!\[.*?\]\(([^)]+)\)', page)
    sequences = re.findall(r'[ACGTRYMKSWBDHVN]{12,}', page)
    tables = [re.findall(r'\d+', row) for row in page.splitlines() if row.startswith('|')]
    return images, sequences, tables


assert homepage_data(en) == homepage_data(zh), 'Check bilingual tables, figures and sequences'
subprocess.run([sys.executable, str(data / 'scripts/check_data.py')], check=True)
for f in [*root.glob('*.md'), *data.rglob('*.md'), *(root / 'publications').rglob('*.md')]:
    for link in re.findall(r'\]\(([^)]+)\)', f.read_text()):
        if link.startswith(('https:', 'http:', 'mailto:', '#')):
            continue
        assert (f.parent / unquote(link.split('#')[0])).exists(), (f, link)
print('PASS manuscript sync and relative links')
