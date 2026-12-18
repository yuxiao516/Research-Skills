"""Independent result-table implementation (not independently authored)."""
import argparse,csv,json,math,pathlib
p=argparse.ArgumentParser();p.add_argument('folder',type=pathlib.Path);a=p.parse_args()
with (a.folder/'runs.csv').open() as f: rows=list(csv.DictReader(f))
for x in rows:
 for k in ('w','F','eta','zeta','beta','rms','travel','vertical_element_force'):
  x[k]=float(x[k]);assert math.isfinite(x[k])
 assert (x['feasible']=='True')==(x['travel']<=.035 and x['vertical_element_force']<=600)
keys=[tuple(x[k] for k in ('group','w','F','eta','zeta','beta')) for x in rows]
assert len(keys)==len(set(keys))==70
s=json.loads((a.folder/'summary.json').read_text())
for b in (0.,2e6):
 groups={}
 for x in rows:
  if x['group']=='train' and x['beta']==b:groups.setdefault((x['eta'],x['zeta']),[]).append(x)
 assert len(groups)==9
 viable=[]
 for design,g in groups.items():
  assert {x['w'] for x in g}=={8.5,10.,11.5} and len(g)==3 and {x['F'] for x in g}=={120.}
  if all(x['feasible']=='True' for x in g):viable.append((max(x['rms'] for x in g),*design))
 score,eta,zeta=sorted(viable)[0]
 v=s['checks']['N06']['winners'][str(b)]
 assert (eta,zeta,len(viable))==(v['eta'],v['zeta'],v['feasible_designs'])
 assert math.isclose(score,v['train_worst_rms'],rel_tol=1e-12)
 held=[x for x in rows if x['group']=='holdout' and x['beta']==b]
 assert {(x['w'],x['F'],x['eta'],x['zeta']) for x in held}=={(9.2,150.,eta,zeta),(10.8,150.,eta,zeta)}
 assert math.isclose(max(x['rms'] for x in held),v['holdout_worst_rms'],rel_tol=1e-12)
 assert all(x['feasible']=='True' for x in held)==v['holdout_feasible']
 print(f'PASS beta={b:g}: {len(viable)}/9 feasible training designs; independently reconstructed best and holdout')
for w in (8.5,10.,11.5):
 g=[x for x in rows if x['group']=='factorial' and x['w']==w];assert len(g)==4
 vals={(x['beta'],x['zeta']):x['rms'] for x in g};assert len(vals)==4
 i=(vals[2e6,.14]-vals[0.,.14])-(vals[2e6,.07]-vals[0.,.07])
 assert math.isclose(i,s['checks']['N05']['interaction_rms_m'][str(w)],rel_tol=1e-12)
print('PASS 70 unique cases, constraints, winners, all three interactions')
