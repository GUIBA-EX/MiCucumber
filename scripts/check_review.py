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
assert (root / 'README.md').read_text() == render(), 'Run python3 scripts/sync_readme.py'
subprocess.run([sys.executable, str(data / 'scripts/check_data.py')], check=True)
for f in [*root.glob('*.md'), *data.rglob('*.md'), *(root / 'publications').rglob('*.md')]:
    for link in re.findall(r'\]\(([^)]+)\)', f.read_text()):
        if link.startswith(('https:', 'http:', 'mailto:', '#')):
            continue
        assert (f.parent / unquote(link.split('#')[0])).exists(), (f, link)
print('PASS manuscript sync and relative links')
