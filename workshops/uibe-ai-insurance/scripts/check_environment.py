"""Run from the workshop folder: python scripts/check_environment.py"""
import importlib.metadata
import platform
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from insurance_workshop.core import load_split

print(f"Python {platform.python_version()} on {platform.system()} {platform.machine()}")
if sys.version_info[:2] != (3,12):
    print("Note: the reference environment uses Python 3.12.")
for name in ["numpy", "pandas", "scipy", "scikit-learn", "matplotlib", "jupyterlab"]:
    print(name, importlib.metadata.version(name))
for split in ["train", "validation", "test_features"]:
    print(split, len(load_split(split)), "policies")
print("Ready. Start JupyterLab and open notebooks/00_start_here.ipynb.")
