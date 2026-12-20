"""Regenerate Figure 5; use exact archived values and non-overlapping labels."""
from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
j=json.loads((ROOT/'data/robustness.json').read_text())['R6_energy_reference']['constant_shift_mean_rmse_mev']
q=json.loads((ROOT/'data/quadratic_reconciliation.json').read_text())
x=sorted([float(k) for k in j]+[0.0])
y=[q['asfroh']['fermi']['mean'] if k==0 else j[str(k)] for k in x]
fig,ax=plt.subplots(figsize=(7.0,4.3))
ax.plot(x,y,'o-',color='#257de0',lw=2.5,ms=7,mec='white',mew=1.5)
ax.set_xscale('symlog',linthresh=0.1)
ax.set_yscale('log')
ax.set_xlabel('Constant shift added to anchor eigenvalues before inference (eV)')
ax.set_ylabel('Mean RMSE after removing shift (meV)')
ax.set_title('AS-FROH is not shift-covariant: zero-filled directions sit at E = 0')
for k,v in zip(x,y):
    ax.annotate(f'{v:.2f}',(k,v),xytext=((-6,8) if k==0.1 else (6,8)),textcoords='offset points',ha='right' if k==0.1 else 'left',fontsize=9)
ax.set_ylim(2.5,1300); ax.set_xlim(-5.7,7.8)
ax.grid(alpha=.35);ax.spines[['top','right']].set_visible(False)
fig.tight_layout()
out=ROOT/'generated';out.mkdir(exist_ok=True)
for ext in ('png','pdf'):fig.savefig(out/f'Fig5_energy_reference_sensitivity.{ext}',dpi=300,bbox_inches='tight')
