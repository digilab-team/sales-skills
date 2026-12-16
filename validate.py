"""Offline structural checks. Run with python3 validate.py."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent
readme = (root / 'README.md').read_text()
cases = json.loads((root / 'evals.json').read_text())
folders = sorted((root / 'skills').iterdir())
assert folders and sorted(cases) == [p.name for p in folders]
for folder in folders:
    slug = folder.name
    doc = (folder / 'SKILL.md').read_text()
    assert len(slug) <= 64 and re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', slug), slug
    assert doc.startswith('---\nname: ' + slug + '\ndescription: '), slug
    description = json.loads(doc.splitlines()[2][13:])
    assert 1 <= len(description) <= 1024 and '\n---\n' in doc[4:], slug
    assert f'(skills/{slug}/SKILL.md)' in readme, slug
    assert cases[slug]['prompt'] in doc and cases[slug]['expect'] in doc, slug
    assert len(re.findall(r'^\d+\. ', doc, re.M)) >= 4, slug
for path in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
        if not link.startswith(('https://', '#')):
            assert (path.parent / link).exists(), (path, link)
print(f'OK: {len(folders)} skills, example pairs and relative links')
