"""Socket-free cell validation for restricted runners; not a Jupyter UI test.

Each notebook gets a separate Python process and a fresh IPython namespace.
Use execute_notebooks.py for full Jupyter-kernel execution on normal machines.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
from pathlib import Path
import argparse
import subprocess
import sys
import nbformat

ROOT = Path(__file__).resolve().parents[1]

def run_one(path):
    from IPython.terminal.interactiveshell import TerminalInteractiveShell
    from IPython.utils.capture import capture_output
    shell = TerminalInteractiveShell.instance()
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    os.chdir(ROOT/"notebooks")
    n = 0
    for cell in notebook.cells:
        if cell.cell_type != "code":
            continue
        n += 1
        with capture_output() as captured:
            result = shell.run_cell(cell.source, store_history=False)
        if not result.success:
            print(captured.stdout)
            print(captured.stderr, file=sys.stderr)
            raise RuntimeError(f"{path.name}, code cell {n}: {result.error_in_exec or result.error_before_exec}")
        cell.execution_count = n
        outputs = []
        if captured.stdout:
            outputs.append(nbformat.v4.new_output("stream", name="stdout", text=captured.stdout))
        if captured.stderr:
            outputs.append(nbformat.v4.new_output("stream", name="stderr", text=captured.stderr))
        for item in captured.outputs:
            outputs.append(nbformat.v4.new_output("display_data", data=item.data, metadata=item.metadata))
        cell.outputs = outputs
    out = ROOT/"outputs"/"cell_checked"
    out.mkdir(exist_ok=True, parents=True)
    nbformat.write(notebook, out/path.name)
    print(f"PASS {path.name}: {n} code cells (socket-free IPython)", flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--one", type=Path)
    args = parser.parse_args()
    if args.one:
        run_one(args.one.resolve())
    else:
        for path in sorted((ROOT/"notebooks").glob("*.ipynb")):
            subprocess.run([sys.executable, __file__, "--one", str(path)], check=True)
