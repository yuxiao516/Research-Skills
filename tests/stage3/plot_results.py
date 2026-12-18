"""Render actual factorial output; no fabricated/interpolated frequency sweep."""
import argparse,csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=argparse.ArgumentParser();p.add_argument('--csv',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
with a.csv.open() as f: rows=list(csv.DictReader(f))
fig,ax=plt.subplots(figsize=(7,4.2),layout='constrained')
for b,color in [(0.,'#335787'),(2e6,'#A24939')]:
 for z,mark,line in [(.07,'o','-'),(.14,'s','--')]:
  vals=sorted((float(x['w']),1000*float(x['rms'])) for x in rows if x['group']=='factorial' and float(x['beta'])==b and float(x['zeta'])==z)
  assert len(vals)==3
  ax.plot(*zip(*vals),label=f"beta={b:.0e} N/m³, zeta={z:.2f}",color=color,marker=mark,linestyle=line)
ax.set(xlabel='Forcing angular frequency (rad/s)',ylabel='Primary RMS displacement (mm)',xticks=[8.5,10,11.5],title='Synthetic factorial comparison, F = 120 N\nLines connect sampled points only')
ax.legend(fontsize=8);ax.grid(alpha=.2);fig.savefig(a.out,dpi=180)
