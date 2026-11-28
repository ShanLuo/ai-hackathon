"""Execute student notebooks independently, from a clean kernel each time."""
from pathlib import Path
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
out = ROOT/"outputs"/"executed"
out.mkdir(parents=True, exist_ok=True)
for path in sorted((ROOT/"notebooks").glob("*.ipynb")):
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    client = NotebookClient(nb, timeout=180, kernel_name="python3",
        resources={"metadata":{"path":str(ROOT/"notebooks")}})
    client.execute()
    nbformat.write(nb, out/path.name)
    print("PASS", path.name, flush=True)
