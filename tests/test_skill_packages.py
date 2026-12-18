"""Run portable package regression; no network or actual research data."""
from pathlib import Path, PurePosixPath
import importlib.util, json, shutil, subprocess, sys, tempfile, zipfile
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'scripts/build_skill_packages.py'
spec=importlib.util.spec_from_file_location('pack',SCRIPT)
pack=importlib.util.module_from_spec(spec);spec.loader.exec_module(pack)
def expect_fail(fn,tag):
    try:fn()
    except (ValueError,FileExistsError,FileNotFoundError):print('PASS negative:',tag)
    else:raise AssertionError(tag)
with tempfile.TemporaryDirectory() as d:
    tmp=Path(d); a=tmp/'a'; b=tmp/'b'
    pack.build(a);pack.build(b)
    assert pack.sha_map(a)==pack.sha_map(b)
    print('PASS deterministic bytes: all 20 packages / 20 ZIPs / manifests')
    names=sorted(p.name for p in (a/'skills').iterdir())
    assert len(names)==20
    checks=0
    for name in names:
        # Extract only known safe, regular archive entries into an otherwise empty directory.
        iso=tmp/'isolated'/name;iso.mkdir(parents=True)
        z=a/'zip'/f'{name}.zip'
        with zipfile.ZipFile(z) as f:
            assert f.testzip() is None
            for zi in f.infolist():
                path=PurePosixPath(zi.filename)
                assert not path.is_absolute() and '..' not in path.parts and path.parts[0]==name
                assert (zi.external_attr>>16)&0o170000==0o100000
                dest=iso/str(path);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(f.read(zi))
        pkg=iso/name
        assert pack.sha_map(pkg)==pack.sha_map(a/'skills'/name)
        checks+=pack.validate_package(pkg)
        assert list(iso.iterdir())==[pkg]
    print(f'PASS isolated ZIP extraction: 20/20, {checks} relative links; no repo dependencies')
    target=tmp/'project'/'.agents'/'skills'
    pack.deploy(a,target,[]);pack.deploy(a,target,[])
    assert len(list(target.iterdir()))==20
    single=tmp/'single'/'.agents'/'skills'
    pack.deploy(a,single,['mathematical-verification'])
    assert [p.name for p in single.iterdir()]==['mathematical-verification']
    name='citation-verification';orig=a/'skills'/name
    bad=tmp/'fault'/name;shutil.copytree(orig,bad)
    (bad/'references/docs/contract-v1.6.md').unlink()
    expect_fail(lambda:pack.validate_package(bad),'missing required contract')
    shutil.rmtree(bad);shutil.copytree(orig,bad)
    entry=bad/'SKILL.md';entry.write_text(entry.read_text()+'\n[escape](../../bad.md)\n')
    # Rehash deliberately to test actual path containment, not just corruption detection.
    m=json.loads((bad/'manifest.json').read_text());m['files']['SKILL.md']=pack.digest(entry.read_bytes())
    (bad/'manifest.json').write_text(json.dumps(m))
    expect_fail(lambda:pack.validate_package(bad),'escaping link even if rehashed')
    shutil.rmtree(bad);shutil.copytree(orig,bad)
    entry=bad/'SKILL.md';entry.write_text(entry.read_text()+'\nchanged')
    expect_fail(lambda:pack.validate_package(bad),'tampered content')
    installed=target/name/'SKILL.md';installed.write_text('user customized')
    expect_fail(lambda:pack.deploy(a,target,[]),'existing conflicting skill protected')
    assert installed.read_text()=='user customized'
    expect_fail(lambda:pack.build(a),'existing build output protected')
print('PASS: all portable package regressions')
