"""Checks for meaningful failure modes: leakage, exposure, data and submissions."""
from pathlib import Path
import hashlib
import json
import tempfile
import unittest
import numpy as np
import pandas as pd
from sklearn.linear_model import PoissonRegressor
from threadpoolctl import threadpool_limits
from insurance_workshop.core import (ROOT, load_split, model_features, fit_model,
    FORBIDDEN, group_statistics, quote, score_frequency, mean_severity)
from scripts.score_submission import score

class WorkshopTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.train = load_split("train")
        cls.val = load_split("validation")
        cls.test = load_split("test_features")

    def test_checksums_and_no_split_overlap(self):
        manifest = json.loads((ROOT/"data"/"manifest.json").read_text())
        for name, meta in manifest["files"].items():
            self.assertEqual(hashlib.sha256((ROOT/"data"/name).read_bytes()).hexdigest(), meta["sha256"])
        for column in ["IDpol", "GroupID"]:
            parts = [set(frame[column]) for frame in [self.train,self.val,self.test]]
            self.assertTrue(parts[0].isdisjoint(parts[1]))
            self.assertTrue(parts[0].isdisjoint(parts[2]))
            self.assertTrue(parts[1].isdisjoint(parts[2]))
        self.assertTrue({"ClaimCount","ClaimAmount","ReportedClaimCount"}.isdisjoint(self.test.columns))
        self.assertTrue((self.train.Exposure>0).all())
        self.assertTrue((self.train.ClaimCount>=0).all())

    def test_no_outcome_or_exposure_predictor(self):
        for kind in ["glm","boosting"]:
            for preset in ["basic","extended"]:
                self.assertTrue(set(model_features(kind,preset)).isdisjoint(FORBIDDEN))

    def test_exposure_weighted_poisson_intercept(self):
        counts, exposure = np.array([0.,1.,2.]), np.array([1.,.5,2.])
        model = PoissonRegressor(alpha=0,tol=1e-10)
        model.fit(np.zeros((3,1)), counts/exposure, sample_weight=exposure)
        self.assertAlmostEqual(model.predict([[0]])[0], counts.sum()/exposure.sum(), places=7)

    def test_zero_claim_interval_is_not_certain_zero(self):
        frame = self.train.head(5).copy()
        frame["ClaimCount"] = 0
        g = group_statistics(frame,"VehGas")
        self.assertTrue((g.lower_95==0).all())
        self.assertTrue((g.upper_95>0).all())

    def test_default_models_positive_and_unknown_category_safe(self):
        sample = self.train.sample(4000,random_state=1)
        check = self.val.head(30).copy()
        check["VehGas"] = "unseen_fuel"
        with threadpool_limits(limits=2):
            for kind in ["glm","boosting"]:
                model, features = fit_model(sample,kind)
                pred = model.predict(check[features])
                self.assertTrue(np.isfinite(pred).all())
                self.assertTrue((pred>0).all())

    def test_pricing_units_and_loading_definition(self):
        self.assertAlmostEqual(float(quote(.1,2000,.25,.05,30)),230/.7)
        with self.assertRaises(ValueError): quote(.1,2000,.8,.2)
        self.assertGreater(mean_severity(self.train),0)

    def test_submission_alignment_and_bad_values(self):
        labels = self.val.head(10)[["IDpol","Exposure","ClaimCount","ClaimAmount"]]
        pred = pd.DataFrame({"IDpol":labels.IDpol,
            "predicted_annual_frequency":.1,"predicted_annual_pure_premium":200.})
        with tempfile.TemporaryDirectory() as d:
            p,l = Path(d)/"pred.csv",Path(d)/"labels.csv"
            labels.to_csv(l,index=False)
            pred.iloc[::-1].to_csv(p,index=False)
            metrics=score(p,l)
            self.assertAlmostEqual(metrics["expected claims"], .1*labels.Exposure.sum())
            pred.iloc[:-1].to_csv(p,index=False)
            with self.assertRaises(ValueError): score(p,l)
            pred.loc[pred.index[0],"predicted_annual_frequency"] = np.nan
            pred.to_csv(p,index=False)
            with self.assertRaises(ValueError): score(p,l)

if __name__ == "__main__":
    unittest.main()
