#!/usr/bin/env python3
"""Build standalone instruction-only packages from canonical sources.
Python 3.9+, standard library only. No network, installation or source edits.
"""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, os, posixpath, re, shutil, tempfile, zipfile

ROOT = Path(__file__).resolve().parents[1]
SUITE = '1.6-rc1-stage2'
BASE = 'ca3a61d768511b1a20613d8939d9398974f0346c'
URL = 'https://github.com/yuxiao516/Research-Skills/blob/' + BASE + '/'
LINK = re.compile(r'\]\(([^)\s]+)\)')
# Recognize text-form repository paths, but never rewrite paths in external URLs.
PLAIN = re.compile(r'(?<![\w/])(?:docs|templates|tests)/[a-zA-Z0-9_.-]+\.md\b')
CURRENT = {'docs/contract-v1.6.md', 'docs/routing-v1.6.md',
           'docs/manuscript-workflow-v1.6.md', 'docs/academic-expression-workflow-v1.6.md',
           'docs/original-research-workflow-v1.6.md', 'templates/records.md'}
SUPPORT = {'docs/source-audit.md','docs/academic-expression-sources.md',
           'docs/civil-style-reference.md','docs/original-research-sources.md',
           'tests/original-research-cases.md'}
HISTORY = {'docs/manuscript-benchmark-validation-v1.5.md'}
RS20 = 'skills/high-quality-paper-benchmarking/SKILL.md'
HEX = re.compile(r'^[a-f0-9]{64}$')

def digest(b): return hashlib.sha256(b).hexdigest()
def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode('utf-8'))
def source(path):
    p = ROOT / path
    if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(ROOT):
        raise ValueError('Missing or unsafe source: '+path)
    return p.read_bytes().decode('utf-8')

def local(link):
    return not link.startswith(('http://','https://','#','mailto:'))
def destination(path, entry):
    if path == entry: return 'SKILL.md'
    if path == RS20: return 'references/skills/high-quality-paper-benchmarking.md'
    if path in CURRENT | SUPPORT: return 'references/'+path
    raise ValueError('Unapproved package dependency: '+path)
def rel(from_path,to_path): return posixpath.relpath(to_path,posixpath.dirname(from_path) or '.')
def sha_map(root):
    return {p.relative_to(root).as_posix():digest(p.read_bytes())
            for p in sorted(root.rglob('*')) if p.is_file()}

def transform(path, entry, needed):
    text = source(path)
    dest = destination(path,entry)
    def convert(match):
        link=match.group(1)
        if not local(link): return match.group(0)
        url, sep, frag=link.partition('#')
        target=posixpath.normpath(posixpath.join(posixpath.dirname(path),url))
        if target in HISTORY:
            # Preserve history as provenance, not active or offline-required governance.
            source(target)
            return ']('+URL+target+(sep+frag if sep else '')+')'
        needed.add(target)
        return ']('+rel(dest,destination(target,entry))+(sep+frag if sep else '')+')'
    text=LINK.sub(convert,text)
    # Split off Markdown links so text-path rewriting cannot rewrite generated URLs.
    parts=re.split(r'(\[[^\]\n]+\]\([^\n)]+\))',text)
    for i in range(0,len(parts),2):
        def plain(m):
            target=m.group(0)
            needed.add(target)
            return '['+PurePosixPath(target).name+']('+rel(dest,destination(target,entry))+')'
        parts[i]=PLAIN.sub(plain,parts[i])
    text=''.join(parts)
    if path=='docs/contract-v1.6.md':
        text=text.replace('读取 README、此契约、','独立包读取本包SKILL.md入口及此契约（完整仓库模式另读README）、')
    if path=='tests/original-research-cases.md':
        text='> 历史合成情境，仅供参考；不是现行治理规则或实测结果。\n\n'+text
    if path==RS20 and path!=entry:
        text=text.split('---',2)[2].lstrip()
        text='> RS-20普通参考资料（不是已安装技能）；仅在适用任务时参考。不得声称已自动调用另一技能。\n\n'+text
    if path==entry:
        # Preserve source front matter byte-for-byte; prepend portable-only operational note to body.
        fm,body=text.split('---',2)[1:]
        text='---'+fm+'---\n\n> 独立包 '+SUITE+'：从本技能目录解析以下相对资源；不可默认访问仓库或其他已安装技能。直接引用的RS-20规则以普通参考资料随包提供，仅在适用时阅读。其他协同技能须实际可用/按需获取；缺失时报告并继续独立部分，不假称已调用。资源中历史外链只供追溯；不要求联网才能读取本包治理规则。\n'+body
    return text

def validate_package(pkg):
    if pkg.is_symlink() or not pkg.is_dir():raise ValueError('Unsafe package')
    manifest=json.loads((pkg/'manifest.json').read_text(encoding='utf-8'))
    for required in ('SKILL.md','references/docs/contract-v1.6.md','references/docs/routing-v1.6.md','references/templates/records.md'):
        if not (pkg/required).is_file():raise ValueError('Missing required resource: '+required)
    files=sha_map(pkg)
    files.pop('manifest.json',None)
    if files!=manifest['files']:raise ValueError('Package hash or membership mismatch: '+pkg.name)
    if manifest['package']!=pkg.name or manifest['suite']!=SUITE:raise ValueError('Wrong package identity')
    if any(p.is_symlink() for p in pkg.rglob('*')):raise ValueError('Symlink in package')
    entry=(pkg/'SKILL.md').read_text(encoding='utf-8')
    name=re.search(r'^name:\s*([a-z0-9-]+)\s*$',entry.split('---',2)[1],re.M)
    if not name or name.group(1)!=pkg.name:raise ValueError('Skill name mismatch')
    checked=0
    for p in pkg.rglob('*.md'):
        if p.name=='SKILL.md' and p.parent!=pkg:raise ValueError('Nested discoverable skill')
        for link in LINK.findall(p.read_text(encoding='utf-8')):
            if not local(link):continue
            target=(p.parent/link.split('#',1)[0]).resolve()
            if not target.is_relative_to(pkg.resolve()) or not target.is_file():
                raise ValueError('Broken or escaping dependency: '+str(p)+' '+link)
            checked+=1
    return checked

def build(out):
    if out.exists():raise FileExistsError('Output already exists; choose an unused directory: '+str(out))
    out.parent.mkdir(parents=True,exist_ok=True)
    # Stage all packages before exposing output. No partial packages on failure.
    with tempfile.TemporaryDirectory(dir=out.parent) as temp:
        staging=Path(temp)/'build';staging.mkdir()
        rows=[]
        for p in sorted((ROOT/'skills').glob('*/SKILL.md')):
            name=p.parent.name;entry=p.relative_to(ROOT).as_posix()
            pkg=staging/'skills'/name;pkg.mkdir(parents=True)
            # Include mandatory shared contract, routes and canonical records for every package.
            needed={entry, 'docs/contract-v1.6.md','docs/routing-v1.6.md','templates/records.md'}
            done=set()
            while needed-done:
                src=sorted(needed-done)[0]
                write(pkg/destination(src,entry),transform(src,entry,needed));done.add(src)
            manifest={'package':name,'suite':SUITE,'stage1_baseline':BASE,
                'source_files':{p:digest((ROOT/p).read_bytes()) for p in sorted(done)},
                'files':sha_map(pkg)}
            write(pkg/'manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
            count=validate_package(pkg)
            z=staging/'zip'/(name+'.zip');z.parent.mkdir(exist_ok=True)
            with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as f:
                for filename in sorted(pkg.rglob('*')):
                    if not filename.is_file():continue
                    zi=zipfile.ZipInfo(name+'/'+filename.relative_to(pkg).as_posix(),date_time=(2026,12,18,0,0,0))
                    zi.external_attr=0o100644<<16;zi.compress_type=zipfile.ZIP_DEFLATED
                    f.writestr(zi,filename.read_bytes(),compresslevel=9)
            rows.append({'name':name,'files':len(manifest['files'])+1,'links':count,'zip_sha256':digest(z.read_bytes())})
        if len(rows)!=20:raise ValueError('Expected exactly 20 skills')
        write(staging/'manifest.json',json.dumps({'suite':SUITE,'packages':rows},indent=2,sort_keys=True)+'\n')
        staging.rename(out)
    print(f'Built {len(rows)} standalone packages and ZIPs; {sum(x["links"] for x in rows)} local link occurrences checked; output {out}')

def verify(out):
    rows=json.loads((out/'manifest.json').read_text(encoding='utf-8'))
    paths=sorted((out/'skills').iterdir())
    if rows['suite']!=SUITE or len(paths)!=20 or len(rows['packages'])!=20:
        raise ValueError('Expected exactly 20 packages')
    if [r['name'] for r in rows['packages']]!=[p.name for p in paths]:
        raise ValueError('Package list mismatch')
    if sorted(p.name for p in (out/'zip').iterdir())!=[p.name+'.zip' for p in paths]:
        raise ValueError('ZIP list mismatch')
    count=0
    for pkg,row in zip(paths,rows['packages']):
        links=validate_package(pkg); count+=links
        files=sha_map(pkg)
        z=out/'zip'/(pkg.name+'.zip')
        if digest(z.read_bytes())!=row['zip_sha256'] or len(files)!=row['files'] or links!=row['links']:
            raise ValueError('Distribution manifest mismatch: '+pkg.name)
        with zipfile.ZipFile(z) as f:
            expected={pkg.name+'/'+name:sha for name,sha in files.items()}
            if sorted(f.namelist())!=sorted(expected) or any(digest(f.read(n))!=sha for n,sha in expected.items()):
                raise ValueError('ZIP membership/content mismatch: '+pkg.name)
    print('Verified 20 packages and ZIPs, links:',count)

def deploy(out,target,names):
    # Explicit target only. Preflight every package; never overwrite foreign or changed directories.
    if target.is_symlink():raise ValueError('Target is a symlink')
    available={p.name:p for p in (out/'skills').iterdir() if p.is_dir()}
    selected=sorted(set(names) if names else available)
    if not selected or any(n not in available for n in selected):raise ValueError('Unknown or empty selection')
    for n in selected:
        validate_package(available[n]);d=target/n
        if d.is_symlink() or (d.exists() and (not d.is_dir() or sha_map(d)!=sha_map(available[n]))):
            raise FileExistsError('Refusing to overwrite existing package: '+str(d))
    target.mkdir(parents=True,exist_ok=True)
    created=[]
    try:
        for n in selected:
            d=target/n
            if d.exists():continue
            # Stage copy in target; use atomic rename where supported.
            with tempfile.TemporaryDirectory(dir=target) as tmp:
                item=Path(tmp)/n;shutil.copytree(available[n],item);validate_package(item)
                if d.exists():raise FileExistsError(str(d))
                item.rename(d);created.append(d)
    except Exception:
        for d in created:shutil.rmtree(d)
        raise
    print(f'Deployed {len(created)} new; {len(selected)-len(created)} byte-identical already present. Target: {target}')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='cmd',required=True)
    b=sub.add_parser('build');b.add_argument('--out',type=Path,required=True)
    v=sub.add_parser('verify');v.add_argument('--out',type=Path,required=True)
    d=sub.add_parser('deploy');d.add_argument('--out',type=Path,required=True);d.add_argument('--target',type=Path,required=True);d.add_argument('--skill',action='append',default=[])
    a=ap.parse_args()
    if a.cmd=='build':build(a.out.absolute())
    elif a.cmd=='verify':verify(a.out.absolute())
    else:deploy(a.out.absolute(),a.target.absolute(),a.skill)
if __name__=='__main__':main()
