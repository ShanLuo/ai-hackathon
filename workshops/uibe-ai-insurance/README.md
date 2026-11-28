# AI for Business: Car Insurance Pricing Mini-Hackathon

**University of International Business and Economics (UIBE)**  
A guided, CPU-only workshop for first-year actuarial science students with little programming experience.

**Challenge:** use historical motor insurance data to estimate annual claim costs, compare an actuarial model with a more flexible AI model, and explain an illustrative insurance price.

**Format:** teams of 3–4 · 20-minute introduction · 90-minute practical · 25-minute presentations.  
**You need:** one prepared laptop per team, a browser, and curiosity. No GPU, API key or paid AI account. Internet is required for initial installation, but the practical runs locally afterwards.

## What you will build

| Stage | Activity | Outcome |
|---|---|---|
| 1 | Explore a real open motor insurance dataset | Exposure-weighted rates, group comparisons and uncertainty |
| 2 | Fit a Poisson generalised linear model (GLM) | An interpretable actuarial benchmark |
| 3 | Fit gradient-boosted trees with Poisson loss | A flexible tabular AI model to compare with the GLM |
| 4 | Estimate pure premium, apply example expenses and present | A pricing explanation supported by evidence |

The afternoon is **predictive modelling**, complementing the morning's generative AI session. The core does not require neural networks, attention models or calculus. Both models use one training-set average claim severity to keep the exercise accessible.

## Before the workshop

**Complete installation before arriving.** An instructor should rehearse the exact image/environment on classroom machines. Choose **one** route below. Download this repository with **Code → Download ZIP** and extract it first, or use Git if you already know it. Open a terminal in **`workshops/uibe-ai-insurance`** inside the extracted repository; this folder contains this README, `requirements.txt` and `compose.yaml`.

Recommended: 8 GB laptop RAM and several GB free disk space. Model fitting uses CPUs. Plan for 20–40 minutes of preparation and downloads; this is outside the 90-minute practical. See [detailed setup and troubleshooting](docs/SETUP.md).

### Option A · Docker (consistent teaching environment)

Install and start [Docker Desktop](https://docs.docker.com/get-docker/desktop/) on Windows or Mac, or Docker Engine plus Compose on Linux. Windows uses Linux containers (WSL 2 is the recommended route); choose the matching Intel or Apple silicon download on Mac.

```sh
docker compose up --build
```

The terminal displays a Jupyter URL with a token. Open the `http://127.0.0.1:8888/lab?token=...` URL (use the actual token from your terminal). If necessary, replace the hostname with `127.0.0.1`. Open **notebooks/00_start_here.ipynb**. The port is bound to your own laptop and token authentication stays enabled.

Save your work normally. Files are stored in the extracted folder through the Compose bind mount. Stop with **Ctrl+C**, then `docker compose down`. On the next visit, use `docker compose up`.

### Option B · Python 3.12 (no Docker)

**Windows PowerShell** — no activation script is needed:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/check_environment.py
.\.venv\Scripts\python.exe -m jupyterlab
```

**macOS / Linux**:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/check_environment.py
.venv/bin/python -m jupyterlab
```

Open **notebooks/00_start_here.ipynb**. Run a cell with **Shift+Enter**. The notebooks are independent: start at the top of each. Working defaults are provided; edit only the clearly marked settings. See [validation status](docs/VALIDATION.md) for what has actually been tested.

## Afternoon programme (Beijing local time)

| Time | Activity | Materials |
|---|---|---|
| 13:30–13:50 | Problem, exposure example, team roles and notebook orientation | [Start here](notebooks/00_start_here.ipynb) |
| 13:50–14:10 | Statistics: data quality, rates and uncertainty | [Step 1](notebooks/01_explore_data.ipynb) |
| 14:10–14:30 | Constant benchmark and Poisson GLM | [Step 2](notebooks/02_poisson_glm.ipynb) |
| 14:30–14:50 | Boosting, fair comparison and one controlled experiment | [Step 3](notebooks/03_gradient_boosting.ipynb) |
| 14:50–15:10 | Pure premium, example loadings and model choice | [Step 4](notebooks/04_price_and_present.ipynb) |
| 15:10–15:20 | Finish submission and rehearse | [Presentation template](docs/TEAM_PRESENTATION.md) |
| 15:20–15:45 | Team presentations and feedback | [Rubric](docs/WORKSHOP_PLAN.md#assessment) |
| 15:45–16:00 | Discussion: reliability, interpretation and business decisions | [Instructor guide](instructor/GUIDE.md) |

## Step 1 · Explore real data

The repository includes a reproducible **50,000-policy sample** from the French Motor Third-Party Liability datasets, OpenML **41214** and **41215**, version 1. Both OpenML metadata records specify **CC0**. No workshop-day download is required.

- Training: **30,050** policies.
- Validation: **9,942** policies.
- Test features: **10,008** policies; outcomes are distributed separately to the instructor.

Compute total claims / total years of exposure. Compare age groups with uncertainty intervals. Discuss why association is not causation and why a zero-claim group may still carry risk.

**Data detail:** our `ClaimCount` counts matched claim-cost records, so it aligns with `ClaimAmount`. It is deliberately different from the original `ClaimNb` for some policies. Missing cost records are treated as zero *recorded* cost, not proof of zero ultimate loss. Read the [data card and dictionary](data/DATA_CARD.md).

## Step 2 · Fit a Poisson GLM

A constant-rate benchmark establishes a starting point. Train the GLM on `ClaimCount / Exposure`, with `Exposure` as sample weight. Try removing bonus–malus or changing regularisation. Interpret **exposure-weighted Poisson deviance** (lower is better), **observed/expected claims** (near 1 is desirable), and group calibration.

## Step 3 · Compare with boosted trees

Fit a `HistGradientBoostingRegressor` with Poisson loss. Use the same splits and underlying rating factors. Try one change to tree complexity and compare training with validation error. The GLM uses fixed age bands; boosting uses continuous ages. A more complex model does not automatically win.

## Step 4 · Price and explain

Both models share the training-only mean severity:

```text
Annual pure premium = predicted annual frequency × training mean severity
Illustrative annual price = (pure premium + fixed expense) / (1 − expense rate − margin rate)
```

All costs are historical **EUR**. Expense and margin settings are teaching assumptions, expressed as fractions of the selling price. These are not production quotations or estimates for the Chinese insurance market.

Submit the generated `teamXX_predictions.csv`, `teamXX_config.json`, and a three-slide or one-page presentation. Freeze model choices before the instructor scores the test set. Explain a statistic, a model comparison, a price and a limitation.

## Resources

- [Full workshop plan and learning outcomes](docs/WORKSHOP_PLAN.md)
- [Student worksheet / programming-free fallback](docs/STUDENT_WORKSHEET.md)
- [Team presentation template](docs/TEAM_PRESENTATION.md)
- [English–Chinese glossary](docs/GLOSSARY.md)
- [Reference results and charts for discussion](docs/REFERENCE_RESULTS.md)
- [Optional bootstrap and feature-availability challenges](notebooks/05_optional_challenges.ipynb)
- [Instructor run sheet](instructor/GUIDE.md) and [answer guide](instructor/ANSWER_KEY.md)
- [Technical notes](docs/MODELLING_NOTES.md), [setup](docs/SETUP.md), and [validation](docs/VALIDATION.md)

The `insurance_workshop/` folder contains inspectable helper code. Training calls are visible in the notebooks. `scripts/prepare_data.py` reproduces the data with checksums; `scripts/run_reference.py` runs the default models; `scripts/score_submission.py` validates and scores a final submission. Private test labels are intentionally excluded from Git.

## Credits and sources

The staged teaching format was inspired by [the Third London Summer School in Robotics and AI](https://github.com/Rancho-zhao/SummerSchool2025). The content and code here were written for actuarial students; no robot hardware is required.

Data: Christophe Dutang / CASdatasets, [freMTPL2freq](https://www.openml.org/search?type=data&id=41214) and [freMTPL2sev](https://www.openml.org/search?type=data&id=41215), with upstream context at [CASdatasets](https://github.com/dutangc/CASdatasets). Method references: scikit-learn's [Poisson insurance example](https://scikit-learn.org/stable/auto_examples/linear_model/plot_poisson_regression_non_normal_loss.html) and [frequency–severity / Tweedie example](https://scikit-learn.org/stable/auto_examples/linear_model/plot_tweedie_regression_insurance_claims.html). The workshop target and split differ from those examples.

Code and teaching materials: [MIT licence](LICENSE). The bundled derived dataset retains its separately stated **CC0** terms; see [DATA_LICENSE.md](data/DATA_LICENSE.md).
