# Instructor run sheet

## Before distributing

Run all host commands in this guide from `workshops/uibe-ai-insurance` inside the extracted repository. See [setup instructions](../docs/SETUP.md).

1. Send the student repository/ZIP and setup instructions several days ahead. Ask each team to run notebook 00 before arriving.
2. Keep `private/test_labels.csv.gz` in the separate instructor pack; it is excluded from Git and the student ZIP. Regenerate it with `python scripts/prepare_data.py` if needed. The open sources make it reconstructable, so describe this as a teaching holdout, not a secure contest.
3. Rehearse on an actual Windows laptop and Mac, including any classroom login/network restrictions. Test Docker/native startup, the same Python requirements, all cells, saved outputs and offline reopening. The initial authoring environment cannot certify every host OS.
4. Bring the worksheet, reference-results handout and a spare laptop. The printed route still teaches the main ideas.
5. Assign helpers; recommended ratio is one helper to 15–20 students plus the lead instructor. Avoid installation during the 90-minute practical.

## Technical rehearsal commands

Use the same virtual-environment interpreter used during installation. The commands below use `python` as shorthand: replace it with `.venv/bin/python` on macOS/Linux or `.\.venv\Scripts\python.exe` on Windows PowerShell (including the preparation and scoring commands). Alternatively, activate the environment before using `python`.

```sh
python scripts/check_environment.py
python -m unittest discover -s tests -v
python scripts/run_reference.py
python scripts/execute_notebooks.py
```

The last command starts a clean kernel for each notebook and saves executed copies in `outputs/executed/`. `run_reference.py` never loads test labels. The default submission cell creates example files; do not confuse these with a student's final submission.

Docker rehearsal: `docker compose config --quiet`, `docker compose build`, `docker compose up`, then check notebook execution in the browser. If distributing saved images, build/load them for the matching CPU architecture and test `docker compose up --no-build --pull never` with external internet unavailable (keep localhost access for Jupyter).

## During the introduction (13:30–13:50)

Ask: “If two drivers have identical risk but one buys one month of cover and the other buys twelve, should they have the same expected number of claims?” Work through exposure before showing code. Explain that we model claims with a recorded monetary amount because the two source tables are not fully reconciled.

Show how to select and run a cell, change one setting, undo an edit, save a notebook, and restart the kernel. Avoid live coding a preprocessing pipeline. Name the keyboard, analyst, reviewer and reporter roles.

## Facilitation checkpoints

| Time | Check | If behind |
|---|---|---|
| 14:05 | Can the team explain claims / exposure? | Use the two-policy hand calculation; skip extra group plots |
| 14:25 | Does the team have a constant benchmark and GLM validation score? | Keep the supplied defaults |
| 14:45 | Has the team compared boosting with the GLM? | Run the defaults and discuss; skip tuning |
| 15:05 | Can the team explain pure premium versus selling price? | Use the worksheet's EUR 2,000 arithmetic example |
| 15:15 | Are model choice and presentation ready? | Use the one-page template; no new experiments |

Prompt interpretations rather than syntax: “What is the unit?”, “What was available when the price was set?”, “How much evidence is in this group?”, “What stayed the same in your comparison?” Keep faster teams to one optional challenge.

## Collect and score

Collect each team's predictions CSV, configuration JSON and presentation at 15:20. Confirm their choice is frozen. The scorer requires exactly every test policy ID once, accepts arbitrary row order, and rejects missing/non-finite/nonpositive predictions.

```sh
python scripts/score_submission.py submissions/team01_predictions.csv --labels private/test_labels.csv.gz
```

Do not publish labels before the reflection. Report Poisson deviance and observed/expected claims alongside the reasoning rubric. Cost observed/expected is a noisy diagnostic because of severity tails and the simplified global severity model. Do not describe a tiny difference as statistically significant.

## Presentations and debrief

Up to six teams: three-minute presentations plus one-minute feedback. For 7–12 teams: 90-second pitches plus 30 seconds of feedback. For a larger class, use a gallery walk and a few invited pitches.

Discussion prompts:

- Why can a model predict zero claims for almost everyone yet be useless for pricing?
- Which of the GLM's explanations would you be comfortable giving a manager?
- Does boosting's small gain justify its complexity here?
- What might happen to prices if one very large loss enters the training data?
- Does omitting a protected characteristic remove all proxy effects?
- What new information would make this a credible business model: later-period data, mileage, feature timestamps, coverage/claim definitions, claim development?
- How does this predictive AI exercise differ from the morning's generative AI activities?

Use the four-part rubric in `docs/WORKSHOP_PLAN.md`. Award sound actuarial reasoning, controlled comparisons and clear communication, not coding speed.

## Classroom validation record

After a rehearsal, record date, OS/CPU, Python or Docker version, notebooks passed, offline startup, and file persistence in `docs/VALIDATION.md`. Record physical classroom checks separately from hosted CI. Do not label a platform “tested” based only on dependency documentation or CI configuration.
