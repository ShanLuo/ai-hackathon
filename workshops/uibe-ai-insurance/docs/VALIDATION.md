# Validation record

Initial authoring validation: **28 November 2026**.

## Confirmed in the authoring environment

- Clean Python **3.12.14** virtual environment on **Linux x86-64**; pinned requirements installed successfully; `pip check` passed.
- Seven automated tests passed: data checksums and partition separation by both ID and risk-profile group; outcome/exposure exclusion from predictors; exposure-weighted Poisson arithmetic; zero-claim uncertainty; positive predictions with unseen categories; price-loading arithmetic; and strict submission ID/value checks.
- All **22 code cells in all six notebooks** executed successfully, each notebook in a fresh Python process with IPython. Notebook schemas validated. This socket-free check uses `scripts/check_notebook_cells.py`.
- Both default models trained and generated validation predictions on the full bundled data. Approximate fit+predict times were 0.05 seconds for the GLM and 0.16 seconds for boosting with two numerical threads on this host. Laptop timings will differ.
- Notebook 04 created a complete 10,008-policy submission. The instructor scorer aligned and evaluated it against the separately held test labels. Test results are omitted from student material.
- Validation reference tables and charts were generated from the code.

## Not yet confirmed

- Full Jupyter kernel/server execution was attempted here but the host blocks socket binding (both TCP and IPC). Therefore the socket-free notebook check is **not** evidence of a browser/Jupyter server smoke test.
- This host has no Docker engine; a Docker build/start/persistence rehearsal has not been run here.
- Native Windows, native macOS, Intel Mac and Apple silicon host operation have not been physically tested here.
- The repository includes a GitHub Actions matrix for Linux, Windows and macOS Python 3.12, plus a Linux Docker job. A workflow file is **not a passing run**; check actual Actions results after publishing.

Do not state that Docker or all host operating systems are certified. Before classroom delivery, run `scripts/execute_notebooks.py` in a normal environment, start Jupyter in a browser, verify saving after restart, and test the preinstalled/prebuilt setup offline on representative classroom devices.

## Classroom rehearsal log

| Date | OS and CPU | Route/version | All notebooks | Browser startup | Offline startup | Files persist | Tester |
|---|---|---|---|---|---|---|---|
| To complete | Windows laptop | Docker or Python 3.12 | — | — | — | — | — |
| To complete | Mac laptop | Docker or Python 3.12 | — | — | — | — | — |

Routine validation commands are in `instructor/GUIDE.md`. Main model metrics are in `docs/REFERENCE_RESULTS.md`. The dataset manifest contains exact source and teaching-file checksums.
