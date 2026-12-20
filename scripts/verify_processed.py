"""Verify manuscript summary statistics using preserved scores, not raw DFT."""
import csv,json,math
import numpy as np
from pathlib import Path
from statistics import mean,median
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[1]
def read(name):
    with (ROOT/'data'/name).open(newline='') as f:return list(csv.DictReader(f))
r=read('paired_scores_308k.csv')
assert sorted(int(x['ik']) for x in r)==list(range(1,309))
a=[float(x['ASFROH_rmse_fermi_mev']) for x in r];q=[float(x['Q2_rmse_fermi_mev']) for x in r]
b=[float(x['Bnear_rmse_fermi_mev']) for x in r]
s=[float(x['floor_F0_mev']) for x in r]
stars=defaultdict(list)
for row,u,v in zip(r,a,q):stars[row['star_id']].append(u-v)
assert len(stars)==37
assert sum(u>v for u,v in zip(a,q))==306
assert sum(mean(g)>0 for g in stars.values())==36
assert sum(u-v>5*w for u,v,w in zip(b,a,s))==308
assert sum(u-v>5*w for u,v,w in zip(a,q,s))==306
assert [int(row['ik']) for row in r if row['kkprime_placeholder_flag']=='1']==[115,229]
expected=json.loads((ROOT/'data/quadratic_reconciliation.json').read_text())
assert math.isclose(mean(a),expected['asfroh']['fermi']['mean'],abs_tol=1e-12)
assert math.isclose(mean(q),expected['quadratic']['fermi']['mean'],abs_tol=1e-12)
# Recompute the recorded size-weighted whole-star bootstrap.
rng=np.random.default_rng(20261220)
ids=np.unique([int(row['star_id']) for row in r])
groups={i:np.array(stars[str(i)]) for i in ids}
samples=[np.concatenate([groups[k] for k in rng.choice(ids,size=len(ids),replace=True)]).mean() for _ in range(5000)]
ci=np.percentile(samples,[2.5,97.5])
assert np.allclose(ci,expected['quad_vs_asfroh']['star_bootstrap_95ci_mean_diff_mev'],atol=1e-12,rtol=0)
print(json.dumps(dict(bootstrap_95ci_mev=ci.tolist(),valid_k=len(r),asfroh_mean_mev=mean(a),q2_mean_mev=mean(q),q2_median_mev=median(q),q2_reduction_percent=100*(1-mean(q)/mean(a)),q2_wins=306,star_wins=36,mean_zero_field_scale_mev=mean(s)),indent=2))
