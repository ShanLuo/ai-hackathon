# Reference results for discussion

Default settings, fixed sample and split. These are **validation** results, not a target score or a promise of future performance. Use this page if a team needs the paper-based fallback.

Training policies: 30,050; exposure-years: 16,015.68; claim-cost records: 1,184; annual frequency: 0.073928. Training mean severity: **EUR 1,776.41**.

| Model | Weighted Poisson deviance | Observed claims | Expected claims | Observed/expected |
|---|---:|---:|---:|---:|
| Constant | 0.467030 | 374 | 388.76 | 0.9620 |
| glm | 0.453854 | 374 | 390.78 | 0.9571 |
| boosting | 0.450939 | 374 | 391.61 | 0.9550 |

Boosting has a modest advantage in this one comparison. Both fitted models slightly overpredict total validation claims. This does not establish statistical significance or superiority in a different portfolio.

![Training group rates with uncertainty](assets/training_rates.png)

Intervals assume fixed exposure and independent Poisson counts within each group; small counts give wider intervals. They do not account for all sources of uncertainty.

![Validation calibration by age](assets/validation_calibration.png)

Questions: Does a good total hide subgroup differences? Which estimate uses the least evidence? What would you check before using these rates for real business?
