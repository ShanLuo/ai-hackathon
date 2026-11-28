# Team worksheet: from claims to a price

Team: __________  Members: __________  Model choice: __________

Use this beside the notebooks. If your laptop fails, use the instructor's reference results and complete the arithmetic and discussion tasks on paper.

## 1. A rate needs the right denominator

| Policy | Years of cover | Claims |
|---|---:|---:|
| A | 1.0 | 0 |
| B | 0.1 | 1 |

Total exposure: ______ years. Total claims: ______. Portfolio annual frequency: ______.

Why is averaging the two individual rates misleading? ___________________________________

Does zero observed claims mean zero risk? _______________________________________________

## 2. Read a simple group comparison

| Group | Exposure, years | Claims | Claims per 100 exposure-years |
|---|---:|---:|---:|
| X | 20 | 2 | ______ |
| Y | 2,000 | 160 | ______ |

Which has a larger estimated rate? ______. Which is based on more evidence? ______.

Why would you hesitate to make a large price change for group X? ___________________________

From your real-data notebook, write one association with its exposure or uncertainty: __________

One possible confounder: _______________________________________________________________

## 3. Compare models fairly

| Model | Validation Poisson deviance (lower is better) | Observed/expected (near 1) |
|---|---:|---:|
| Constant rate | ______ | ______ |
| Poisson GLM | ______ | ______ |
| Boosted trees | ______ | ______ |

One setting we changed: ______. Result: ______. Interpretation: ___________________________

Why must we use the same validation policies? ____________________________________________

Our selected model and reason: _________________________________________________________

Why keep the final test labels aside until model selection is finished? ______________________

## 4. Work from risk to a price

**Invented arithmetic example:** annual frequency = 0.10; mean severity = EUR 2,000; fixed expense = EUR 30; variable expense rate = 25% of final price; margin = 5% of final price.

Annual pure premium = ______. Annual illustrative price = (______ + 30) / (1 − 0.25 − 0.05) = ______.

Expected claims over six months = ______. Why might the retail price not halve exactly? ______

One reason real prices need more information: _____________________________________________

## 5. Our three messages

1. Data: _____________________________________________________________________________
2. Models: ___________________________________________________________________________
3. Business recommendation and limitation: _______________________________________________

Before submitting: include predictions CSV, configuration JSON and a presentation. Do not tune after seeing the instructor's test result.
