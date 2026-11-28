# Mini-hackathon plan: AI for car insurance pricing

## Audience and scope

First-year undergraduate students in actuarial science, with limited programming and statistical analysis experience. Teams of 3–4 share one prepared laptop. Use a single business case: annual expected claim costs for motor third-party liability insurance. The practical assumes basic arithmetic and percentages, not prior Python or calculus.

The afternoon follows the morning's generative AI tutorial but uses predictive modelling. It stands on its own: students do not need to complete or understand a language-model training exercise before joining.

## Learning outcomes

By the end, students should be able to:

1. Distinguish policy, claim, exposure, frequency, severity, pure premium and retail price.
2. Calculate a portfolio rate using total claims / total exposure and explain why a simple policy average can mislead.
3. Describe one risk association with uncertainty and a limitation, without claiming causation.
4. Train and evaluate a Poisson GLM and gradient-boosted trees using supplied code.
5. Use training data to fit, validation data to choose, and a final test set only after selection.
6. Translate a frequency prediction into a simplified price and explain the assumptions to a nontechnical audience.

## Data and model design

**Data:** a bundled 50,000-policy sample derived from the open French motor datasets, OpenML 41214/41215 v1 (CC0). Local files avoid workshop-day downloads. Both frequency and monetary targets come from matched cost-table records; the source reconciliation is documented in the data card. Identical observable risk profiles stay in one partition. Training/validation/test sizes are 30,050 / 9,942 / 10,008.

| Model | Why include it | Student changes | Key lesson |
|---|---|---|---|
| Constant-rate benchmark | Establishes a meaningful starting point | None required | A model must justify its complexity |
| Poisson GLM with log link | Familiar actuarial method and multiplicative interpretation | One feature preset or regularisation strength | Exposure, interpretable risk factors, calibration |
| Gradient-boosted trees with Poisson loss | Flexible modern model for tabular risk data, CPU-friendly | Leaf count or number of trees | Nonlinearity, interactions, overfitting, fair comparison |

The constant benchmark is not a third taught model. Both fitted models share a training-only mean severity. A separate severity model or neural network belongs in a longer follow-up, not the core first-year exercise. Small gains from boosting should be discussed, not assumed to be important.

## Timetable

All times below follow the supplied workshop programme in **Beijing local time**. Date to follow the event's final confirmation.

| Time | Instructor action | Student task / evidence |
|---|---|---|
| 13:30–13:35 | Explain insurer's question and policy/claim distinction | Form teams; state one risk hypothesis |
| 13:35–13:40 | Work through exposure and frequency × severity | Hand calculation; explain units |
| 13:40–13:45 | Demonstrate Shift+Enter and one editable setting | Run notebook 00 and save it |
| 13:45–13:50 | Explain splits, roles and presentation expectations | Assign roles and open notebook 01 |
| 13:50–14:10 | Circulate; check exposure arithmetic | Inspect data, compare groups, interpret uncertainty |
| 14:10–14:30 | Explain constant benchmark and GLM | Fit GLM; change one setting; record validation results |
| 14:30–14:50 | Explain trees and overfitting | Fit boosting; one controlled comparison; choose a model |
| 14:50–15:10 | Explain expenses versus claims cost | Price fictional profiles; write three key messages |
| 15:10–15:20 | Freeze models and collect files | Submit CSV/JSON; rehearse presentation |
| 15:20–15:45 | Facilitate presentations and feedback | Present data, models, pricing and limitations |
| 15:45–16:00 | Connect results to actuarial judgement and wider AI | Discuss reliability, evidence and next steps |

For up to six teams, allocate three minutes per presentation plus one minute for feedback (24 minutes). With 7–12 teams, use 90-second pitches plus 30 seconds of feedback per team. Above 12 teams, use a poster/gallery format with three volunteer pitches. Do not cut the final reflection to accommodate long technical presentations.

## Differentiation and practical exercises

**Core route, every team:** run supplied cells; calculate one correct portfolio statistic; train both defaults; make one controlled change; create one illustrative price; explain one limitation. A successful team need not write new code.

**Supported route:** one helper drives the keyboard, while students calculate, interpret plots and present. If equipment fails, use the printable worksheet and reference results. Keep the same learning outcomes.

**Stretch route:** pick one optional notebook challenge: bootstrap mean severity; remove bonus–malus from both models; compare basic and extended rating information. Do not start a new model family during the timed practical.

Statistical practice includes descriptive summaries, zero-claim proportions, ratios versus averages, grouped rates, Poisson intervals, confounding, model comparison and uncertainty in mean severity. Intervals are introduced visually, without a derivation.

## Assessment

| Criterion | Points | Evidence |
|---|---:|---|
| Data and statistical reasoning | 30 | Correct exposure rate; an association with exposure/uncertainty; one data limitation |
| Model comparison and evaluation | 25 | Both models and constant benchmark; same splits; one controlled trial; justified selection |
| Pricing and business interpretation | 25 | Correct units and loading arithmetic; assumptions and limitations; a clear recommendation |
| Communication and teamwork | 20 | Understandable three-minute story; readable results; shared participation |
| **Total** | **100** | |

Use final test metrics as feedback, not as the entire mark. A tiny deviance gain on a few hundred claims should not outweigh clear reasoning. Do not penalise a team for selecting the GLM with a sound explanation. No classification-accuracy leaderboard.

## Staffing, equipment and preparation

Recommend one lead instructor and one roaming helper per 15–20 students. Bring a projector, power strips, a spare prepared laptop and offline copies of the student pack and reference handout. A minimum viable team has one working laptop; no robots are needed for this activity.

One week before: confirm team count and machine permissions; send setup instructions; prepare native Python or Docker environments. Two days before: test an actual Windows machine and Mac, run all notebooks, save/reopen a submission, and check offline startup. On the day: run a five-minute health check before lunch, keep test labels with the instructor, and nominate someone to collect team outputs.

## Completion criteria

The folder contains six runnable notebooks, real local data, staged code, an instructor answer guide, a worksheet, presentation template, Docker/native setup and automated checks. A live delivery is ready only after the organiser completes the classroom-device and offline rehearsal in the instructor guide. See `VALIDATION.md` for the current technical evidence.
