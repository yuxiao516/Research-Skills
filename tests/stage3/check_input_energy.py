"""Supplement N03: independently integrate external work, retaining original N03."""
import json, pathlib,sys
import numpy as np
from scipy.integrate import solve_ivp
from run_benchmark import run,model
args=(10.,120.,.95,.14,2e6)
t,s,E=run(*args)
rhs,_=model(*args)
def augmented(t,v):
    return np.r_[rhs(t,v[:5]),120*np.sin(10*t)*v[2]]
sol=solve_ivp(augmented,(0,t[-1]),np.zeros(6),t_eval=t,method='DOP853',rtol=1e-10,atol=1e-12,max_step=2*np.pi/10/40)
assert sol.success
den=float(np.max(np.abs(sol.y[5])))
error=float(np.max(np.abs(E-E[0]-s[4]))/den)
result={'N03_external_work_supplement':'PASS' if error<1e-7 else 'FAIL','maximum_abs_external_work_J':den,'relative_balance_error':error}
print(json.dumps(result,indent=2));sys.exit(0 if error<1e-7 else 1)
