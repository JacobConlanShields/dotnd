"""Validate public DNA without network or access to private records."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def verify(base=None):
    start = (ROOT / 'tactical/START.md').read_text()
    paths = re.findall(r'^\d+\. `([\w/]+\.md)`$', start, re.M)
    expected = [f'{tier}/{name}.md' for tier, names in (
        ('constitutional', 'IDENTITY VOICE BOUNDARIES'),
        ('strategic', 'SOUL SPIRIT GOALS AGENTS USER EPISTEMOLOGY'),
        ('tactical', 'MEMORY PROJECTS CONTEXT')) for name in names.split()]
    require(paths == expected, 'Check required files and startup order')
    for path in paths:
        text = (ROOT / path).read_text()
        require(text.strip() and '## Placeholder' not in text, 'Incomplete ' + path)
    for name, tier in [('USER','strategic'), ('GOALS','strategic'), ('PROJECTS','tactical')]:
        require(f'({tier}/{name}.md)' in (ROOT / (name + '.md')).read_text(), name)
    for p in ROOT.rglob('*.md'):
        if '.git' in p.parts:
            continue
        text = p.read_text()
        for link in re.findall(r'\]\(([^)]+)\)', text):
            if ':' not in link and not link.startswith('#'):
                require((p.parent / link.split('#')[0]).is_file(), f'{p.name}: {link}')
        if 'adapters' in p.parts and p.name != 'project.md':
            require('tactical/START.md' in text and 'strategic/MEMORY.md' not in text, p.name)
    require('@YOURUSER' not in (ROOT / '.github/CODEOWNERS').read_text(), 'Check owners')
    if base:
        def old(path):
            return subprocess.check_output(['git','show',base + ':' + path], cwd=ROOT)
        subprocess.run(['git','diff','--exit-code',base,'--','constitutional'], cwd=ROOT, check=True)
        log = 'changelog/EVOLUTION.md'
        require((ROOT / log).read_bytes().startswith(old(log)), 'History was rewritten')
        marker = b'## Rules That Never Bend'
        require(old('CONTRIBUTING.md').split(marker)[1] ==
                (ROOT/'CONTRIBUTING.md').read_bytes().split(marker)[1], 'Protected rules changed')
    print('Verified startup, references, adapters and ownership' + (' against ' + base if base else ''))


if __name__ == '__main__':
    verify(*sys.argv[1:])
