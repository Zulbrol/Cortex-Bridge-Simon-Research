#!/usr/bin/env python3
"""Check the frozen translation snapshot, language chooser and local references."""
from hashlib import sha256
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[1]
languages = ('pt-BR','es','fr','zh-Hans','hi','ar','id','bn','ur')
base_set = {'README.md','CHANGELOG.md','presentation/README.md','media/README.md',
            'evidence/README.md','evidence/bridge/pytest-excerpt.md','evidence/simon/faber-excerpt.md'}
base_set |= {str(p.relative_to(root)) for p in (root/'docs').glob('*.md')
             if p.name in ('architecture.md','attribution.md','budget.md','evidence.md','privacy-security.md',
                          'references.md','related-work.md','risks.md','roadmap.md','status.md','sustainability.md','validation-plan.md')}
assert len(base_set) == 19
pages = [root/'README.md'] + [root/'i18n'/x/'README.md' for x in languages]
errors = []
all_docs = sorted(p for p in root.rglob('*.md') if '.git' not in p.parts)
for locale in languages:
    for name in base_set:
        if not (root/'i18n'/locale/name).is_file():
            errors.append(f'missing localization {locale}/{name}')
for menu in [root/'i18n/README.md',*pages]:
    refs = set()
    for link in re.findall(r'\]\(([^)\n]+)\)', menu.read_text()):
        u = urlsplit(link.strip('<>'))
        if u.path and not (u.scheme or u.netloc):
            refs.add((menu.parent/unquote(u.path)).resolve())
    if set(pages) - refs - {menu}:
        errors.append(f'missing languages in selector: {menu.relative_to(root)}')
references = 0
for p in all_docs:
    content = p.read_text(encoding='utf-8')
    for link in re.findall(r'\]\(([^)\n]+)\)|(?:href|src)="([^"\n]+)"',content):
        key = (link[0] or link[1]).strip('<>')
        if ' ' in key:
            key = key.split(' "',1)[0]
        u = urlsplit(key)
        if u.path and not (u.scheme or u.netloc):
            references += 1
            f = (p.parent/unquote(u.path)).resolve()
            if not f.is_relative_to(root) or not f.exists():
                errors.append(f'{p.relative_to(root)}: local target missing or outside repo: {key}')
for manifest in ('SHA256SUMS.txt','PUBLIC-FILES-SHA256.txt'):
    observed = set()
    for line in (root/'evidence'/manifest).read_text().splitlines():
        if not line.strip():
            continue
        m = re.fullmatch(r'([a-f0-9]{64})  (.*)',line)
        if not m:
            errors.append(f'invalid hash line in {manifest}')
            continue
        expected, name = m.groups()
        f = (root/name).resolve()
        if name in observed or not f.is_relative_to(root) or not f.is_file() or sha256(f.read_bytes()).hexdigest()!=expected:
            errors.append(f'invalid or duplicate file digest in {manifest}: {name}')
        observed.add(name)
if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(base_set)} source paths × {len(languages)} localized editions; 10 language choices; '
      f'{len(all_docs)} Markdown pages; {references} relative file references; both manifests matched.')
