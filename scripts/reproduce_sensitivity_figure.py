"""Recreate Figure 4 from processed benchmark evidence."""
from pathlib import Path
import csv,sys,json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
out=root/"generated";out.mkdir(parents=True,exist_ok=True)
def read(p):
    with p.open() as f:return list(csv.DictReader(f))
conv=read(root/'data/per_k_convergence.csv')
scores=read(root/'data/paired_scores_308k.csv')
scales={int(r['ik']):float(r['combined_floor_mev']) for r in conv}
assert len(scales)==324 and len(scores)==308
ids=[int(r['ik']) for r in scores]
assert len(set(ids))==308 and set(ids)==set(range(1,309))
scale=np.array([scales[i] for i in ids])
gain=np.array([float(r['Bnear_rmse_fermi_mev'])-float(r['ASFROH_rmse_fermi_mev']) for r in scores])
qgain=np.array([float(r['ASFROH_rmse_fermi_mev'])-float(r['Q2_rmse_fermi_mev']) for r in scores])
assert (gain>5*scale).sum()==308 and (qgain>5*scale).sum()==306
m=scale.mean()
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':'#e6e6e6','grid.linewidth':.6})
fig,ax=plt.subplots(figsize=(5.2,3.2))
ax.hist(gain,bins=40,color='#257de0',edgecolor='white',linewidth=1,zorder=3)
ax.axvline(m,color='#191919',lw=1.2,ls='--',label=f'Mean scale (308 k): {m:.6f} meV',zorder=4)
ax.axvline(5*m,color='#666666',lw=1.2,ls=':',label=f'Five times mean scale: {5*m:.6f} meV',zorder=4)
ax.set_xlabel('Per-k improvement over Bnear (meV)')
ax.set_ylabel('Number of k-points')
ax.set_title('Improvement versus zero-field numerical sensitivity',fontsize=9)
ax.legend(loc='upper right',fontsize=7,frameon=False)
fig.tight_layout()
fig.savefig(out/'Fig4_zero_field_numerical_sensitivity.png',dpi=300)
fig.savefig(out/'Fig4_zero_field_numerical_sensitivity.pdf')
result={'full_mesh_n':len(scales),'full_mesh_mean_mev':float(np.mean(list(scales.values()))),'full_mesh_max_mev':float(np.max(list(scales.values()))),'predictor_subset_n':len(scale),'predictor_subset_mean_mev':float(m),'predictor_subset_max_mev':float(scale.max()),'AS_FROH_improvement_gt_5x_corresponding_scale':int((gain>5*scale).sum()),'Q2_improvement_gt_5x_corresponding_scale':int((qgain>5*scale).sum())}
(out/'sensitivity_scope.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
