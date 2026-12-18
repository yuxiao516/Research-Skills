"""Local, read-only static regression. Python 3.9+ and PyYAML required.
Run: python tests/verify_governance_v1_6.py
Optional: --baseline /path/to/verified/v1.5/snapshot
Does not run AI behavior tests or scientific calculations.
"""
from pathlib import Path
import argparse, re
import yaml

parser = argparse.ArgumentParser()
parser.add_argument('--baseline', type=Path)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
ids = {f'RS-{n:02d}' for n in range(1,21)}
skills = list((root/'skills').glob('*/SKILL.md'))
found = {}
for p in skills:
    s = p.read_text(encoding='utf-8')
    fm = yaml.safe_load(s.split('---',2)[1])
    m = fm['metadata']
    sid = m['id']
    assert sid not in found and sid in ids
    assert re.search(r'^# '+sid+r'\b',s,re.M)
    assert fm['name'] == p.parent.name and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',fm['name'])
    assert 1 <= len(fm['name']) <= 64 and 1 <= len(fm['description']) <= 1024
    assert all(isinstance(k,str) and isinstance(v,str) for k,v in m.items())
    assert m['suite_version'] == '1.6-rc1'
    assert '../../docs/contract-v1.6.md' in s and '../../docs/routing-v1.6.md' in s
    assert not re.search(r'workflow-v1\.[12345]\.md',s),p
    found[sid]=p
assert len(skills)==20 and set(found)==ids
route=(root/'docs/routing-v1.6.md').read_text(encoding='utf-8')
assert set(re.findall(r'^\| (RS-\d+) \|',route,re.M))==ids
assert len(re.findall(r'^\| RS-\d+ \|',route,re.M))==20
readme=(root/'README.md').read_text(encoding='utf-8')
for sid,p in found.items():
    assert f'| {sid} | [{p.parent.name}]({p.relative_to(root).as_posix()})' in readme
print('PASS: 20/20 skill metadata, unique ID, README and routing coverage, current contract links')
links=0; outside=0
for p in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)\s]+)\)',p.read_text(encoding='utf-8')):
        if re.match(r'^(https?:|#|mailto:)',link):continue
        target=(p.parent/link.split('#',1)[0]).resolve()
        assert target.is_file(),(p.relative_to(root),link)
        links+=1
        # Python 3.9+ is_relative_to
        if p.name=='SKILL.md' and not target.is_relative_to(p.parent.resolve()):outside+=1
print(f'PASS: {links}/{links} explicit repo-relative Markdown file links; isolated-package external links={outside} (not fixed by stage 1)')
cases={'acceptance-cases.md':(r'^\| T\d+ \|',30),'academic-expression-cases.md':(r'^\d+\. ',16),'original-research-cases.md':(r'^\|T\d+\|',28),'manuscript-benchmark-cases.md':(r'^\| B\d+ \|',26),'governance-v1.6-cases.md':(r'^\| GV\d+ \|',16)}
for filename,(pattern,count) in cases.items():
    matches=re.findall(pattern,(root/'tests'/filename).read_text(encoding='utf-8'),re.M)
    assert len(matches)==count and len(set(matches))==count,filename
print('PASS: 100 legacy + 16 governance scenarios counted; namespace IDs distinct; not behavior-tested')
if args.baseline:
    baseline=args.baseline.resolve()
    paths=[p for p in baseline.rglob('*') if p.is_file()]
    assert len(paths)==40
    allowed={'README.md','docs/changelog.md','templates/records.md'}|{p.relative_to(root).as_posix() for p in skills}
    preserved=0
    for old in paths:
        rel=old.relative_to(baseline)
        assert (root/rel).is_file(),rel
        if rel.as_posix() not in allowed:
            assert old.read_bytes()==(root/rel).read_bytes(),rel
            preserved+=1
        elif rel.name=='SKILL.md':
            before=yaml.safe_load(old.read_text(encoding='utf-8').split('---',2)[1])
            after=yaml.safe_load((root/rel).read_text(encoding='utf-8').split('---',2)[1])
            assert before['name']==after['name'] and before['description']==after['description'] and before['metadata']['version']==after['metadata']['version']
    print(f'PASS: all 40 baseline paths retained, {preserved}/17 unmodified historical files byte-identical; all 20 domain versions preserved')
else:
    print('NOT_RUN: baseline byte comparison (pass --baseline)')
