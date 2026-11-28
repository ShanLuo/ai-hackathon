# Maintain the workshop on GitHub

Repository: [ShanLuo/ai-hackathon](https://github.com/ShanLuo/ai-hackathon).
The UIBE workshop lives in `workshops/uibe-ai-insurance/`; the repository root is a general index for future workshops.

Clone the repository with an account that has access, then enter the workshop folder:

```sh
git clone https://github.com/ShanLuo/ai-hackathon.git
cd ai-hackathon/workshops/uibe-ai-insurance
```

Follow `docs/SETUP.md` before running the checks. All workshop Python and Docker commands should run from this folder. The GitHub Actions workflow is at the repository root, `.github/workflows/checks.yml`, and sets the workshop working directory explicitly.

Before committing changes, run the checks in `instructor/GUIDE.md` and inspect `git status`. Keep instructor test labels in the separate instructor pack; `private/`, generated outputs and participant submissions are ignored. Do not change repository visibility as part of a routine content update.

After pushing, inspect the actual GitHub Actions results. A workflow configuration by itself is not evidence of a successful run.
