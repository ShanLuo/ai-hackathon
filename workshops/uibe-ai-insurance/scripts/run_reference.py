"""Train both defaults and save validation scores; never read test labels."""
import json
from pathlib import Path
import sys
import time
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits
from insurance_workshop.core import ROOT, load_split, fit_model, annual_rate, mean_severity, score_frequency

def main():
    train, validation = load_split("train"), load_split("validation")
    result = [score_frequency(validation, np.full(len(validation), annual_rate(train)), "constant")]
    timings = {}
    with threadpool_limits(limits=2):
        for kind in ["glm", "boosting"]:
            start = time.perf_counter()
            model, features = fit_model(train, kind)
            pred = model.predict(validation[features])
            result.append(score_frequency(validation, pred, kind))
            timings[kind] = round(time.perf_counter()-start, 3)
    out = ROOT/"outputs"
    out.mkdir(exist_ok=True)
    table = pd.DataFrame(result)
    table.to_csv(out/"reference_validation.csv", index=False)
    metadata = {"training_policies":len(train), "validation_policies":len(validation),
                "training_mean_severity_eur":mean_severity(train),
                "training_annual_frequency":annual_rate(train), "fit_and_predict_seconds":timings}
    (out/"reference_run.json").write_text(json.dumps(metadata,indent=2)+"\n")
    print(table.to_string(index=False)); print(json.dumps(metadata,indent=2))

if __name__ == "__main__":
    main()
