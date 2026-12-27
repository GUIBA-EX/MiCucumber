"""Validate the current, self-contained Data S1 and the repository download paths."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

from sync_readme import render

root = Path(__file__).resolve().parents[1]
data = root / 'Data_S1'
pub = root / 'publications/submission'
if not __debug__:
    sys.exit('Assertions must be enabled')
assert (root / 'README.md').read_text() == render(), 'Run python3 scripts/sync_readme.py'
subprocess.run([sys.executable, str(data / 'scripts/check_data.py')], check=True)
for folder in ('sequences', 'results/revision', 'results/comparison_202612'):
    for src in (data / folder).iterdir():
        if src.is_file():
            assert src.read_bytes() == (root / src.relative_to(data)).read_bytes(), src
assert (pub / 'supplementary_primers.csv').read_bytes() == (data / 'sequences/MiCucumber_pairs_with_spans.csv').read_bytes()
manifest = pub / 'SHA256SUMS_revision.txt'
for line in manifest.read_text().splitlines():
    digest, name = line.split('  ', 1)
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
for name in ('README.md','README.zh-CN.md','PROJECT_FILES.md','publications/README.md',
             'publications/submission/MiCucumber_revision.md','publications/submission/Supplementary.md',
             'Data_S1/README.md','results/comparison_202612/README.md','scripts/review/README.md'):
    f = root / name
    for link in re.findall(r'\]\(([^)]+)\)', f.read_text()):
        if link.startswith(('https:', 'http:', 'mailto:', '#')):
            continue
        assert (f.parent / unquote(link.split('#')[0])).exists(), (name,link)
print('PASS repository copies, revision checksums and relative links')
