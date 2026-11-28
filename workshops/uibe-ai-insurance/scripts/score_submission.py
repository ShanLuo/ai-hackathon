"""Instructor only: one final test evaluation after teams freeze their models."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import pandas as pd
from insurance_workshop.core import score_frequency

def score(prediction_path, labels_path):
    pred, labels = pd.read_csv(prediction_path), pd.read_csv(labels_path)
    needed = {"IDpol", "predicted_annual_frequency", "predicted_annual_pure_premium"}
    if not needed.issubset(pred):
        raise ValueError(f"Submission must have columns {sorted(needed)}")
    if not pred.IDpol.is_unique or not labels.IDpol.is_unique:
        raise ValueError("Duplicate policy IDs")
    if set(pred.IDpol) != set(labels.IDpol):
        raise ValueError("Submission must contain exactly every test policy ID")
    joined = labels.merge(pred, on="IDpol", validate="one_to_one")
    pure = joined.predicted_annual_pure_premium.to_numpy(dtype=float)
    if not np.isfinite(pure).all() or (pure<=0).any():
        raise ValueError("Pure premiums must be finite and strictly positive")
    metrics = score_frequency(joined, joined.predicted_annual_frequency, Path(prediction_path).stem)
    predicted_cost = float(np.dot(pure, joined.Exposure))
    metrics["observed_cost_eur"] = float(joined.ClaimAmount.sum())
    metrics["expected_cost_eur"] = predicted_cost
    metrics["cost_observed_over_expected"] = float(joined.ClaimAmount.sum()/predicted_cost)
    return metrics

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("predictions", type=Path)
    p.add_argument("--labels", type=Path, required=True)
    a = p.parse_args()
    print(pd.Series(score(a.predictions, a.labels)).to_string())
