# AI Hackathon

Practical AI workshops and mini-hackathons, with guided notebooks, datasets and teaching resources. Each workshop has its own folder and setup instructions so that new topics can be added independently.

## Workshops

| Workshop | Audience | Activities |
|---|---|---|
| [UIBE · Car Insurance Pricing](workshops/uibe-ai-insurance/README.md) | First-year actuarial science students; little programming experience needed | Explore real motor-insurance data, compare a Poisson GLM with boosted trees, and explain an illustrative price |

## Start the UIBE workshop

1. Download this repository with **Code → Download ZIP** and extract it, or clone it.
2. Open **`workshops/uibe-ai-insurance`** in your terminal.
3. Follow the workshop's [setup instructions](workshops/uibe-ai-insurance/docs/SETUP.md) for Docker or Python 3.12.
4. Open **`notebooks/00_start_here.ipynb`** in JupyterLab.

The UIBE workshop is CPU-only and includes the teaching dataset, so no API key, GPU or workshop-day data download is needed. Complete software installation before the session.

## Teaching resources

- [Workshop plan and assessment](workshops/uibe-ai-insurance/docs/WORKSHOP_PLAN.md)
- [Student worksheet](workshops/uibe-ai-insurance/docs/STUDENT_WORKSHEET.md)
- [Instructor guide](workshops/uibe-ai-insurance/instructor/GUIDE.md)
- [Data provenance and limitations](workshops/uibe-ai-insurance/data/DATA_CARD.md)
- [Validation and classroom rehearsal record](workshops/uibe-ai-insurance/docs/VALIDATION.md)

Instructor test labels and participant submissions are excluded from Git. Keep the separately supplied instructor pack outside this repository.

## Checks and licences

GitHub Actions is configured to run the UIBE checks on Linux, Windows and macOS, plus a Linux Docker job. Consult the actual run results and the workshop validation record before classroom use.

The UIBE code and teaching materials use the [MIT licence](workshops/uibe-ai-insurance/LICENSE); the bundled dataset has separate [CC0 terms](workshops/uibe-ai-insurance/data/DATA_LICENSE.md). Future workshops can document their own requirements and licences.
