# Setup and operating systems

Prepare one laptop per team before the event. The code is pure Python with common scientific packages and needs no GPU, robot, API key or model download. A browser is the interface; computation happens locally.

## Working directory (all routes)

Download and extract the entire repository, or clone it. Open a terminal at the extracted repository root and run:

```sh
cd workshops/uibe-ai-insurance
```

This command works in PowerShell, macOS and Linux. If you are already in the workshop folder, do not run it again. All subsequent host commands in this guide run from this workshop folder, which contains `requirements.txt`, `compose.yaml`, `scripts/`, `notebooks/` and `data/`. Reopen your terminal here on later days too.

## Compatibility

| Platform | Docker route | Native Python route | Verification |
|---|---|---|---|
| Windows 11, x86-64 | Docker Desktop, Linux containers, preferably WSL 2 | Python 3.12; PowerShell commands below | Designed to work; see current validation report / Actions |
| macOS, Apple silicon | Matching Docker Desktop ARM build; do not force amd64 | Native ARM Python 3.12 | Designed to work; see current validation report / Actions |
| macOS, Intel | Matching Docker Desktop Intel build | x86-64 Python 3.12 | Designed to work; not separately certified |
| Linux, x86-64 | Docker Engine + Compose plugin | Python 3.12 | Python route tested in the supplied Linux environment |
| iPad / phone / Chromebook | Not a supported local route for this package | Not a supported local route | Use a prepared team laptop or an organiser-hosted service |

Docker Desktop has its own supported-OS and hardware requirements; check [Windows instructions](https://docs.docker.com/desktop/setup/install/windows-install/) or [Mac instructions](https://docs.docker.com/desktop/setup/install/mac-install/). The table is a portability design, not a claim that every OS/CPU combination has been physically tested. No forced Docker platform is set; the base Python image selects the host architecture.

## A. Docker

1. Download/extract the entire repository. Start Docker Desktop (Windows/Mac) or Docker Engine with the Compose plugin (Linux) and wait until its engine is running.
2. Open a terminal in the workshop folder containing `compose.yaml` (see Working directory above).
3. Run `docker compose up --build`. The first run downloads an image and Python packages.
4. Copy the token from the terminal; open `http://127.0.0.1:8888/lab?token=YOUR_ACTUAL_TOKEN`.
5. Open `notebooks/00_start_here.ipynb` and run its first code cell.

The Compose port only binds to localhost. Do not disable Jupyter authentication. This Compose file is for a single team's laptop, not a shared public classroom server. A multi-user server needs an institution-managed service with separate user accounts.

Changes persist in your extracted workshop folder. Close the server with Ctrl+C; use `docker compose down` to remove the stopped container. Do not delete the extracted folder. If Linux file ownership causes save errors, use `docker compose run --service-ports --user "$(id -u):$(id -g)" -e HOME=/tmp workshop` from your own Linux account (the folder must be writable by that account). Stop any existing Compose server first. On Windows/Mac, allow Docker access to the extracted folder if asked.

### Offline classroom preparation

Internet is needed once for the image and dependencies. Build on the target OS/architecture before travelling with `docker compose build`; a laptop can then run `docker compose up --no-build --pull never` offline. The real dataset is already in `data/`.

For distribution by USB, an instructor can run `docker save -o uibe-ai-insurance-2026.tar uibe-ai-insurance:2026` after building, then `docker load -i uibe-ai-insurance-2026.tar` on a matching-architecture machine. Distribute the full repository too, because Compose mounts the workshop folder over `/workshop`. Build/export a separate image for Apple silicon if necessary. A saved image may be large; test it in advance. Do not rely on live access to GitHub, OpenML, package indexes or a cloud notebook service during the UIBE session.

## B. Native Python 3.12

Install Python 3.12 using your institution's approved route. All commands below run **from the workshop folder (`workshops/uibe-ai-insurance`), not the repository root**. No virtual-environment activation is required, avoiding PowerShell activation-policy problems.

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/check_environment.py
.\.venv\Scripts\python.exe -m jupyterlab
```

macOS / Linux:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/check_environment.py
.venv/bin/python -m jupyterlab
```

Open `notebooks/00_start_here.ipynb` in JupyterLab. On a later day, return to the workshop folder and run just the last command. Always use the same virtual-environment Python for installation and execution. If Linux says `venv` is missing, ask IT to install the Python 3.12 venv package. If `python3.12` or `py -3.12` is not found, install/check Python 3.12 before continuing.

For offline native use, complete installation and the environment check on each target laptop while online, then disconnect and rehearse notebook startup. Do not copy a virtual environment between machines; it may contain machine-specific paths and binaries.

## Problems and recoveries

| Symptom | Action |
|---|---|
| `docker` is not recognised / engine unavailable | Install/start Docker Desktop or Linux Docker Engine; check with `docker version`. Use the native route if Docker is unavailable. |
| Port 8888 already in use | Stop the previous server, or change only the first port in Compose to `127.0.0.1:8889:8888`; then browse to port 8889. |
| Token requested | Copy the actual token in the running terminal; do not type the example text `YOUR_ACTUAL_TOKEN`. |
| `ModuleNotFoundError` | Launch Jupyter through the same Python used for requirements installation. In a notebook, `import sys; print(sys.executable)` identifies its interpreter. |
| Missing CSV / helper package | Extract the whole ZIP; do not download only a notebook. Open Jupyter from the workshop folder, not the repository root. |
| Saved files are missing | Look in the workshop's `submissions/` folder, not inside `notebooks/`. |
| Notebook cell error after editing | Restore the supplied settings; use Kernel → Restart Kernel and Run All Cells. Ask a helper to read the first error line. |
| No internet on the day | Use the prebuilt/preinstalled environment. The notebooks do not fetch data or call APIs. |
| Laptop cannot be repaired quickly | Join a working team; use the worksheet and reference-results handout. |

Before the workshop, the instructor should run the health check, all notebooks and both models on an actual Windows laptop and an actual Mac, verify that a submission persists after restarting Docker, and record the result in `docs/VALIDATION.md`. Hosted CI results are not classroom-device checks; see [the validation record](VALIDATION.md).
