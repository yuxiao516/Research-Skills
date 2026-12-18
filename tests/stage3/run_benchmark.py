"""Actual synthetic mechanics benchmark; numpy/scipy, no network or private data."""
import argparse,csv,json,math,platform
from pathlib import Path
import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.linalg import expm

P=Path(__file__).resolve().parent
M,mh,mv,K,C,r=1000.,30.,20.,1e5,400.,1.5
A=np.array([[M+mh+mv,mh],[mh,mh+mv*r*r]])
AI=np.linalg.inv(A)
def coeff(eta,zeta):
    return A[1,1]*(10*eta)**2/r**2,2*zeta*A[1,1]*10*eta/r**2
def model(w,F,eta,zeta,beta,coord='u',initial=None):
    k,c=coeff(eta,zeta)
    if coord=='u':
        mass=A; damp=np.array([C,c*r*r]); stiff=np.array([K,k*r*r]); b=beta*r**4
    else:
        mass=np.array([[M+mh+mv,mh/r],[mh/r,mh/r**2+mv]])
        damp=np.array([C,c]); stiff=np.array([K,k]); b=beta
    inv=np.linalg.inv(mass)
    def rhs(t,s):
        q,v=s[:2],s[2:4]; fr=F*np.sin(w*t)
        force=np.array([fr,-b*q[1]**3])-damp*v-stiff*q
        return np.r_[v,inv@force,fr*v[0]-np.sum(damp*v*v)]
    def energy(s):
        q,v=s[:2],s[2:4]
        return .5*np.einsum('it,ij,jt->t',v,mass,v)+.5*np.sum(stiff[:,None]*q*q,axis=0)+b*q[1]**4/4
    return rhs,energy
def run(w,F,eta,zeta,beta,coord='u',n=120,initial=None):
    T=2*np.pi/w;t=np.linspace(0,24*T,24*n+1)
    rhs,energy=model(w,F,eta,zeta,beta,coord)
    s=np.zeros(5) if initial is None else np.array(initial,dtype=float)
    sol=solve_ivp(rhs,(0,t[-1]),s,t_eval=t,method='DOP853',rtol=1e-10,atol=1e-12,max_step=T/40)
    if not sol.success or sol.y.shape!=(5,len(t)) or not np.isfinite(sol.y).all():raise RuntimeError(sol.message)
    return t,sol.y,energy(sol.y)
def rms(t,x,n):
    a=16*n
    return float(np.sqrt(np.trapezoid(x[a:]**2,t[a:])/(t[-1]-t[a])))
def row(group,w,F,eta,zeta,beta):
    t,s,E=run(w,F,eta,zeta,beta)
    z=r*s[1];zd=r*s[3];k,c=coeff(eta,zeta)
    travel=float(np.max(np.abs(z)));force=float(np.max(np.abs(k*z+beta*z**3+c*zd)))
    return dict(group=group,w=w,F=F,eta=eta,zeta=zeta,beta=beta,rms=rms(t,s[0],120),travel=travel,vertical_element_force=force,feasible=travel<=.035 and force<=600)
def rk4(w,F,eta,zeta,beta,n):
    rhs,_=model(w,F,eta,zeta,beta);T=2*np.pi/w;dt=T/n
    t=np.arange(24*n+1)*dt;s=np.zeros((5,len(t)))
    for i in range(len(t)-1):
        v=s[:,i];a=rhs(t[i],v);b=rhs(t[i]+dt/2,v+dt*a/2);c=rhs(t[i]+dt/2,v+dt*b/2);d=rhs(t[i]+dt,v+dt*c)
        s[:,i+1]=v+dt*(a+2*b+2*c+d)/6
    return rms(t,s[0],n)
def rel(a,b):return float(np.max(np.abs(a-b))/max(np.max(np.abs(b)),1e-15))
def validate(rows,keys):
    actual=[tuple(x[k] for k in ('group','w','F','eta','zeta','beta')) for x in rows]
    if len(actual)!=len(set(actual)) or set(actual)!=keys:raise ValueError('missing/duplicate/extra keys')
    for x in rows:
        if not all(math.isfinite(x[k]) and x[k]>=0 for k in ('rms','travel','vertical_element_force')):raise ValueError('invalid values')
        if x['feasible']!=(x['travel']<=.035 and x['vertical_element_force']<=600):raise ValueError('false feasible flag')
def main(out):
    out.mkdir(parents=True,exist_ok=False);checks={};rows=[]
    args=(10.,120.,.95,.14,2e6)
    t,s,E=run(*args);tz,sz,Ez=run(*args,coord='z')
    map_err=rel(sz[:2],s[:2]*np.array([[1],[r]]))
    eig=np.linalg.eigvalsh(A)
    checks['N01']={'pass':bool(np.all(eig>0) and map_err<1e-7),'min_mass_eigenvalue':float(min(eig)),'coordinate_error':map_err}
    w,F,eta,zeta=10.,120.,.95,.14;k,c=coeff(eta,zeta)
    t,sl,El=run(w,F,eta,zeta,0.)
    # Exact linear solution with autonomous harmonic forcing states sin, cos.
    L=np.zeros((6,6));L[:2,2:4]=np.eye(2);L[2:4,:2]=-AI@np.diag([K,k*r*r]);L[2:4,2:4]=-AI@np.diag([C,c*r*r]);L[2:4,4]=AI@np.array([F,0]);L[4,5]=w;L[5,4]=-w
    initial=np.array([0,0,0,0,0,1.]);step=expm(L*(t[1]-t[0]));exact=np.empty((6,len(t)));exact[:,0]=initial
    for j in range(1,len(t)):exact[:,j]=step@exact[:,j-1]
    err=rel(sl[:2],exact[:2]);checks['N02']={'pass':err<1e-7,'linear_exact_error':err}
    eb=float(np.max(np.abs(E-E[0]-s[4]))/max(np.max(np.abs(s[4])),1e-15))
    _,_,ef=run(10.,0.,.95,.14,2e6,initial=[.01,.01,0,0,0]);increase=float(np.max(np.diff(ef)))
    checks['N03']={'pass':eb<1e-7 and increase<1e-8,'energy_residual':eb,'free_energy_max_increase_J':increase}
    t2,s2,_=run(*args,n=240)
    base=rms(t2,s2[0],240);coarse=abs(rk4(*args,200)-base)/base;fine=abs(rk4(*args,400)-base)/base
    sample=abs(rms(t,s[0],120)-base)/base
    checks['N04']={'pass':fine<1e-4 and fine<coarse and sample<.005,'rk4_coarse':coarse,'rk4_fine':fine,'rms_sampling':sample}
    for w in (8.5,10.,11.5):
        for beta in (0.,2e6):
            for zeta in (.07,.14):rows.append(row('factorial',w,120.,.95,zeta,beta))
    inter={}
    for w in (8.5,10.,11.5):
        a={(v['beta'],v['zeta']):v['rms'] for v in rows if v['group']=='factorial' and v['w']==w}
        inter[str(w)]=(a[2e6,.14]-a[0.,.14])-(a[2e6,.07]-a[0.,.07])
    checks['N05']={'pass':len(rows)==12,'interaction_rms_m':inter}
    for beta in (0.,2e6):
        for eta in (.85,.95,1.05):
            for zeta in (.07,.14,.21):
                for w in (8.5,10.,11.5):rows.append(row('train',w,120.,eta,zeta,beta))
    winners={}
    for beta in (0.,2e6):
        cand=[]
        for eta in (.85,.95,1.05):
            for zeta in (.07,.14,.21):
                batch=[x for x in rows if x['group']=='train' and (x['beta'],x['eta'],x['zeta'])==(beta,eta,zeta)]
                if all(x['feasible'] for x in batch):cand.append((max(x['rms'] for x in batch),eta,zeta))
        if cand:
            score,eta,zeta=min(cand);held=[row('holdout',w,150.,eta,zeta,beta) for w in (9.2,10.8)];rows.extend(held)
            winners[str(beta)]={'eta':eta,'zeta':zeta,'feasible_designs':len(cand),'train_worst_rms':score,'holdout_worst_rms':max(x['rms'] for x in held),'holdout_feasible':all(x['feasible'] for x in held)}
        else:winners[str(beta)]={'feasible_designs':0}
    checks['N06']={'pass':len([x for x in rows if x['group']=='train'])==54,'winners':winners}
    keys={('factorial',w,120.,.95,z,b) for w in (8.5,10.,11.5) for z in (.07,.14) for b in (0.,2e6)}|{('train',w,120.,e,z,b) for w in (8.5,10.,11.5) for e in (.85,.95,1.05) for z in (.07,.14,.21) for b in (0.,2e6)}
    for b,v in winners.items():
        if v['feasible_designs']:keys|={('holdout',w,150.,v['eta'],v['zeta'],float(b)) for w in (9.2,10.8)}
    validate(rows,keys)
    failures=[]
    for tag,bad in [('missing',rows[:-1]),('duplicate',rows+[rows[0]]),('nonfinite',[dict(rows[0],rms=float('nan'))]+rows[1:]),('false_feasible',[dict(rows[0],feasible=not rows[0]['feasible'])]+rows[1:])]:
        try:validate(bad,keys)
        except ValueError:failures.append(tag)
    checks['N07']={'pass':len(failures)==4,'rejected':failures}
    with (out/'runs.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    summary={'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'rows':len(rows),'checks':checks}
    (out/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    print(json.dumps(summary,indent=2));return 0 if all(c['pass'] for c in checks.values()) else 1
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True)
    raise SystemExit(main(p.parse_args().out))
