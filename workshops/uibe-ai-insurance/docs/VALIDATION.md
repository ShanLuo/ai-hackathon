# Validation record

Initial authoring validation: **28 November 2026**.

## Confirmed in the authoring environment

- Clean Python **3.12.14** virtual environment on **Linux x86-64**; pinned requirements installed successfully; `pip check` passed.
- Seven automated tests passed: data checksums and partition separation by both ID and risk-profile group; outcome/exposure exclusion from predictors; exposure-weighted Poisson arithmetic; zero-claim uncertainty; positive predictions with unseen categories; price-loading arithmetic; and strict submission ID/value checks.
- All **22 code cells in all six notebooks** executed successfully, each notebook in a fresh Python process with IPython. Notebook schemas validated. This socket-free check uses `scripts/check_notebook_cells.py`.
- Both default models trained and generated validation predictions on the full bundled data. Approximate fit+predict times were 0.05 seconds for the GLM and 0.16 seconds for boosting with two numerical threads on this host. Laptop timings will differ.
- Notebook 04 created a complete 10,008-policy submission. The instructor scorer aligned and evaluated it against the separately held test labels. Test results are omitted from student material.
- Validation reference tables and charts were generated from the code.

## GitHub Actions validation

The initial upload to `ShanLuo/ai-hackathon` passed all four jobs on **28 November 2026**:
[Workshop checks, run 46194691368](https://github.com/ShanLuo/ai-hackathon/actions/runs/46194691368).
The tested source commit is `c27abb339b37263ae6dd1a7bc913edf9e729d990`.

| Environment | Confirmed checks |
|---|---|
| Hosted Linux, Python 3.12 | Requirements installation, environment/data checks, all seven tests, reference models and all six notebooks in Jupyter kernels |
| Hosted Windows, Python 3.12 | Requirements installation, environment/data checks, all seven tests, reference models and all six notebooks in Jupyter kernels |
| Hosted macOS, Python 3.12 | Requirements installation, environment/data checks, all seven tests, reference models and all six notebooks in Jupyter kernels |
| Linux Docker | Compose configuration, image build, all seven tests and all six notebooks in Jupyter kernels |

After placing the workshop under `workshops/uibe-ai-insurance/`, the local seven-test suite and all 22 notebook code cells also passed, and the reference model metrics reproduced. All 47 uploaded files were checked against their local Git blob hashes. Instructor test labels and generated submissions were excluded.

## Documentation review — 3 December 2026

The setup paths were reviewed against `main` at commit `50aa5a875c427c45a9a2ab174a7bd2057e2f1566`. The installation and rehearsal commands are workshop-relative. The four successful historical CI jobs above were checked against the linked Actions run; they are not a fresh CI run on the reorganised tree. No push-triggered workflow run was returned for the reviewed main commit. This documentation review did not execute the workshop or certify any classroom device.

## Classroom checks still to complete

The authoring host blocks socket binding, so its local notebook validation remains a socket-free IPython check. The GitHub runs above independently confirm full Jupyter-kernel execution on hosted runners.

CI does not confirm browser interaction or classroom-machine readiness. Before delivery:

- Start JupyterLab in a browser on representative Windows and Mac laptops, including the relevant Intel or Apple silicon architecture.
- Rehearse the installed Python environment or Docker image without internet.
- Save work, stop and restart the environment, and confirm that the files persist.
- Check classroom-specific permissions, Docker/WSL setup and practical runtimes.

Do not describe every host configuration as certified. Record the actual classroom-device checks below.

## Classroom rehearsal log

| Date | OS and CPU | Route/version | All notebooks | Browser startup | Offline startup | Files persist | Tester |
|---|---|---|---|---|---|---|---|
| To complete | Windows laptop | Docker or Python 3.12 | — | — | — | — | — |
| To complete | Mac laptop | Docker or Python 3.12 | — | — | — | — | — |

Routine validation commands are in `instructor/GUIDE.md`. Main model metrics are in `docs/REFERENCE_RESULTS.md`. The dataset manifest contains exact source and teaching-file checksums.
