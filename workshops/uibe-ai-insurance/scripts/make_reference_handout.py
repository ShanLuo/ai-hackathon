"""Generate validation-only reference tables and charts for classroom fallback."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from threadpoolctl import threadpool_limits
from insurance_workshop.core import *

train, validation = load_split('train'),load_split('validation')
assets=ROOT/'docs'/'assets'; assets.mkdir(exist_ok=True)
g=group_statistics(train)
groups=['under 25','25–39','40–59','60–79','80+']
g=g.reindex(groups)
x=np.arange(len(g));rate=g.claims_per_100_years
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig, ax=plt.subplots(figsize=(8,4))
ax.errorbar(x,rate,yerr=[rate-g.lower_95,g.upper_95-rate],fmt='o',capsize=5,color='#147D92')
ax.set(xticks=x,xticklabels=groups,ylabel='Claims per 100 exposure-years',title='Training claim rates: estimates and 95% Poisson intervals')
fig.tight_layout();fig.savefig(assets/'training_rates.png',dpi=180);plt.close(fig)
rows=[score_frequency(validation,np.full(len(validation),annual_rate(train)),'Constant')]
with threadpool_limits(limits=2):
 for kind in ['glm','boosting']:
  model, features=fit_model(train,kind)
  pred=model.predict(validation[features])
  rows.append(score_frequency(validation,pred,kind))
  cal=calibration_table(validation,pred).reindex(groups)
  if kind=='glm': plot=pd.DataFrame({'Observed':cal.observed_per_100_years,'GLM':cal.predicted_per_100_years})
  else: plot['Boosted trees']=cal.predicted_per_100_years
ax=plot.plot.bar(figsize=(8,4),color=['#24374B','#147D92','#F4A340'])
ax.set(title='Validation: observed and predicted annual claim rates',ylabel='Claims per 100 exposure-years',xlabel='Driver age band')
plt.xticks(rotation=0);plt.tight_layout();plt.savefig(assets/'validation_calibration.png',dpi=180);plt.close()
lines=['# Reference results for discussion','',
 'Default settings, fixed sample and split. These are **validation** results, not a target score or a promise of future performance. Use this page if a team needs the paper-based fallback.','',
 f'Training policies: {len(train):,}; exposure-years: {train.Exposure.sum():,.2f}; claim-cost records: {train.ClaimCount.sum():,}; annual frequency: {annual_rate(train):.6f}. Training mean severity: **EUR {mean_severity(train):,.2f}**.','',
 '| Model | Weighted Poisson deviance | Observed claims | Expected claims | Observed/expected |',
 '|---|---:|---:|---:|---:|']
for row in rows:
 lines.append(f'| {row["model"]} | {row["Poisson deviance (lower better)"]:.6f} | {row["observed claims"]:.0f} | {row["expected claims"]:.2f} | {row["observed / expected (near 1)"]:.4f} |')
lines += ['', 'Boosting has a modest advantage in this one comparison. Both fitted models slightly overpredict total validation claims. This does not establish statistical significance or superiority in a different portfolio.','',
 '![Training group rates with uncertainty](assets/training_rates.png)','',
 'Intervals assume fixed exposure and independent Poisson counts within each group; small counts give wider intervals. They do not account for all sources of uncertainty.','',
 '![Validation calibration by age](assets/validation_calibration.png)','',
 'Questions: Does a good total hide subgroup differences? Which estimate uses the least evidence? What would you check before using these rates for real business?']
(ROOT/'docs'/'REFERENCE_RESULTS.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Reference handout and two charts generated')
