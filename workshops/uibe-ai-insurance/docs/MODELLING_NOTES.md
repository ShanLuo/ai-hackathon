# Modelling notes for instructors

## Exposure and the target

Let `c_i` be matched claim-cost record count, `e_i > 0` exposure in years, and `lambda_i` predicted annual frequency. Fit `y_i = c_i/e_i` with sample weight `e_i`. The coefficient-dependent Poisson loss is proportional to `sum(e_i * lambda_i - c_i * log(lambda_i))`, equivalent to a count model with mean `e_i * lambda_i` and offset `log(e_i)`. The weighted rate need not be an integer; the equivalence concerns the objective, not a literal integer Poisson distribution for that rate.

Expected period count is `e_i * lambda_i`. The benchmark is `sum(training counts)/sum(training exposure)`. Never average policy-level rates without exposure weighting.

## Preprocessing and information sets

GLM: fixed driver/vehicle-age bands, one-hot categorical factors and scaled numeric factors. Boosting: continuous ages, one-hot categories and the same optional numeric factors. Scaling is unnecessary for trees but harmless and keeps the pipeline simple. All fitted transformations learn from training only. Unknown categories are ignored safely by the encoder. Fixed age bands and `log1p(Density)` do not learn from outcomes.

The basic information set is driver age, vehicle age, fuel and optional bonus–malus. Extended adds area, brand, region, power and density. Different representations of age are explicit; this is not a claim that both models see an identical design matrix.

Outcome columns, ID, group hash and exposure are excluded from predictors by a fixed allowlist. The bonus–malus assumption should be checked against underwriting timestamps before any real deployment. The optional challenge removes it from both models.

## Models

The GLM has a log link, L2 penalty `alpha=0.01` and up to 500 optimisation iterations. No coefficient significance or confidence intervals are claimed for this penalised fit.

Boosting uses Poisson loss, 100 trees, learning rate 0.05, at most 7 leaves per tree, at least 100 rows per leaf and L2 regularisation 1. Early stopping is disabled so there is no hidden random validation partition. Students tune at most a few choices on the explicit validation set. More searches would increase validation overfitting.

Training and validation are approximately 60/20, grouped by identical observable risk profiles, with a final 20% test partition. There is no reliable calendar or driver-ID holdout in the source, so do not describe the result as a future-period backtest.

## Evaluation

Primary: mean Poisson deviance on annual rates, weighted by exposure. Lower is better. Its absolute scale depends on the portfolio; compare models on the same partition. This measure differs by a model-independent term from count deviance per exposure, so ordering is preserved on the same data.

Calibration: `observed total claims / sum(predicted annual rate * exposure)`. Close to one is desirable, but it says nothing about calibration within each subgroup. Show grouped observed/predicted rates and the volume of evidence.

Cost diagnostic: compare observed total cost with `sum(predicted annual pure premium * exposure)`. This is highly variable with heavy-tailed losses and is not the primary model-selection score. We do not claim a Gini index, p-value, fairness certification or confidence in the small default score difference.

## Severity and price

Training mean severity is `sum(training ClaimAmount)/sum(training ClaimCount)`. It is global, not driver-specific. Annual pure premium is `lambda * mean_severity`. The sample is not outcome balanced and its losses are not capped. Even a few large losses can strongly affect the severity estimate; a training-policy bootstrap illustrates some of this uncertainty.

If variable expenses and desired margin are proportions of final annual price, price is `(pure premium + fixed expense)/(1 - expense_rate - margin_rate)`. It is not `pure premium*(1+expense_rate+margin_rate)`. The model doesn't estimate these business assumptions. Taxes, capital, risk margins, regulation, inflation, development, commission structures and coverage details are outside the exercise.

## Statistical intervals

Grouped rates use Garwood Poisson count intervals divided by exposure, multiplied by 100 for display. A zero-claim group has a positive upper bound. The intervals assume fixed exposure and independent Poisson counts with a common rate within a group; heterogeneous risks and dependence can invalidate their nominal coverage. Overlap is not a formal test of equality, and non-overlap does not establish causation.

## References

- [scikit-learn Poisson model and boosting comparison](https://scikit-learn.org/stable/auto_examples/linear_model/plot_poisson_regression_non_normal_loss.html)
- [scikit-learn frequency–severity and Tweedie insurance example](https://scikit-learn.org/stable/auto_examples/linear_model/plot_tweedie_regression_insurance_claims.html)
- [scikit-learn GLM documentation](https://scikit-learn.org/stable/modules/linear_model.html#generalized-linear-models)
- Source data and preparation: `data/DATA_CARD.md` and `data/manifest.json`.
