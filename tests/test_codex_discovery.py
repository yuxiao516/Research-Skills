"""Real Codex app-server skills/list test, isolated HOME, no login/model execution.
Requires locally installed Codex CLI and Git. No current account or project config changed.
"""
import json, os, pathlib, queue, subprocess, tempfile, threading
ROOT=pathlib.Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'scripts/build_skill_packages.py'
def discover(cwd,home):
    env=os.environ.copy();env.update(HOME=str(home),CODEX_HOME=str(home/'.codex'))
    # Use fresh home. No copied authentication files.
    q=subprocess.Popen(['codex','app-server','--listen','stdio://'],cwd=cwd,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
    lines=queue.Queue()
    def reader():
        for l in q.stdout:lines.put(l)
        lines.put(None)
    threading.Thread(target=reader,daemon=True).start()
    def req(data):
        q.stdin.write(json.dumps(data)+'\n');q.stdin.flush()
        if 'id' not in data:return None
        while True:
            line=lines.get(timeout=15)
            if line is None:raise RuntimeError('App server closed')
            v=json.loads(line)
            if v.get('id')==data['id']:
                if 'error'in v:raise RuntimeError(v['error'].get('message'))
                return v['result']
    try:
        req({'id':1,'method':'initialize','params':{'clientInfo':{'name':'research-skills-compat-test','version':'1.0'}}})
        req({'method':'initialized'})
        return req({'id':2,'method':'skills/list','params':{'cwds':[str(cwd)],'forceReload':True}})['data'][0]
    finally:
        q.terminate();q.wait(timeout=5)

def command(*args):subprocess.run(['python',str(SCRIPT),*map(str,args)],check=True)
def matched(data,names,scope,target):
    skills=[x for x in data['skills'] if x['name'] in names]
    assert len(skills)==len(names) and {x['name'] for x in skills}==names,skills
    for x in skills:
        assert x['scope']==scope and x['enabled'] and pathlib.Path(x['path']).resolve()==(target/x['name']/'SKILL.md').resolve(),x
    assert not [x for x in data.get('errors',[]) if str(target) in x.get('path','')]
    return len(skills)

with tempfile.TemporaryDirectory() as d:
    tmp=pathlib.Path(d);home=tmp/'home';(home/'.codex').mkdir(parents=True)
    out=tmp/'dist';command('build','--out',out)
    names={p.name for p in (out/'skills').iterdir()}
    print(subprocess.check_output(['codex','--version'],text=True).strip())
    proj=tmp/'workspace';proj.mkdir();subprocess.run(['git','init','-q',str(proj)],check=True)
    rt=proj/'.agents'/'skills';command('deploy','--out',out,'--target',rt)
    print('PASS actual Codex repo discover:',matched(discover(proj,home),names,'repo',rt),'/20')
    nested=proj/'a'/'b';nested.mkdir(parents=True)
    print('PASS actual Codex repo ancestor discover:',matched(discover(nested,home),names,'repo',rt),'/20')
    # separate clean project and user-scope target, no competing same-name repo skill.
    other=tmp/'other';other.mkdir();subprocess.run(['git','init','-q',str(other)],check=True)
    ut=home/'.agents'/'skills';command('deploy','--out',out,'--target',ut)
    print('PASS actual Codex user discover:',matched(discover(other,home),names,'user',ut),'/20')
print('PASS: discovery only; does not demonstrate explicit/implicit model activation or ChatGPT upload.')
