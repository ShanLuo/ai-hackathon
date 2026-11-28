# Answer guide

These are explanations and reference points, not a single preferred model choice. Student experiments can legitimately produce different results.

## Exposure arithmetic

The two-policy example has one claim over 1.1 exposure-years, giving **0.9091 claims per year**. The arithmetic average of policy rates is `(0 + 10)/2 = 5`, which gives an extremely short policy the same weight as a full-year policy. Claims divided by two policies is 0.5 per policy, not an annual rate.

Expected frequency is an average over repeated experience or comparable risks. A person cannot make 0.1 realised claims, but their expected count can be 0.1. Frequency is not a probability and can exceed one; for a Poisson count with annual mean lambda, probability of one or more claims is `1-exp(-lambda)`, a different quantity.

Zero observed claims do not imply zero risk. A group with zero claims still has a positive upper Poisson interval bound.

## Group comparison

Worksheet group X: `2/20 * 100 = 10` claims per 100 exposure-years. Group Y: `160/2000 * 100 = 8`. X has the higher point estimate but much less evidence. Rate differences alone are not enough to justify a large price change. Confidence intervals rely on assumptions and do not establish causality.

Fuel, age, region and bonus–malus can be associated with other characteristics such as mileage or driving history. This dataset does not identify causal effects. Small groups and multiple comparisons require caution.

## Data reconciliation

There are 9,117 source policies where original `ClaimNb` differs from matched cost-table counts, and 195 cost records have no matching risk row. The tutorial defines its target explicitly from cost-table records. It does not claim to estimate all reported or ultimate claims. Treating an unmatched policy as having zero recorded cost is a limitation to discuss, not a hidden correction.

## Model evaluation

Poisson deviance rewards sensible positive claim-rate predictions; compare on identical validation data with exposure weighting. Observed/expected above 1 indicates aggregate underprediction; below 1 indicates overprediction. Good overall calibration can conceal subgroup errors.

Increasing tree complexity may reduce training error without improving validation error. If both improve in a particular trial, that alone does not prove future improvement. Increasing GLM alpha can stabilise a fit but also cause underfitting. One controlled change is more interpretable than several simultaneous changes.

There is no required winner. Slightly better boosting validation performance can be outweighed by interpretability, stability, uncertainty in the gain, data quality or operational simplicity. Use the supplied default-reference handout as a fallback, not a target students must reproduce after modifying settings.

Removing bonus–malus may worsen predictions, but it tests dependence on an assumed prior rating feature. Real use needs timestamp evidence. Using an outcome such as `ClaimAmount`, `ClaimCount` or `ReportedClaimCount` as an input would leak the period being predicted.

## Pricing arithmetic

Invented worksheet example: annual frequency 0.10 × severity EUR 2,000 = **EUR 200 annual pure premium**. With EUR 30 fixed expense and 25% expense / 5% margin fractions of final price: `(200+30)/(1-.25-.05) = EUR 328.57`.

Raising the expense fraction to 30% makes the same example `230/.65 = EUR 353.85`. Risk prediction has not changed; a business assumption has. For six months, expected claims are 0.05 under a constant-rate assumption. Fixed administration costs, coverage and contract terms mean the retail price need not halve.

The actual notebook uses the training-set mean severity, not the worksheet's invented EUR 2,000. It is a global average, not a driver-specific severity model. Bootstrap uncertainty can be wide; unobserved extreme losses, inflation and development remain unmodelled.

## Generative versus predictive AI

The GLM and boosted trees predict numerical rates. They are not language models, and neither becomes a generative AI system by being labelled “AI”. Generative tools may help explain code, but the numerical pipeline, data definitions and validation remain the basis for the result.

## Suggested strong final message

“We selected [model] using validation deviance and calibration, after comparing the same information and splits. For [fictional profile] the model gives [frequency] and [pure premium], using a shared training mean severity. Our expense assumptions produce [illustrative price]. Before a real price decision, we would need [specific missing data or validation], because [specific limitation].”
