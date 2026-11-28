"""Exposure-aware models and diagnostics. No data is downloaded on import."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.stats import chi2
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import PoissonRegressor
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_poisson_deviance

ROOT = Path(__file__).resolve().parents[1]
SEED = 2026
NUMERIC = ["DrivAge", "VehAge", "BonusMalus", "VehPower", "LogDensity"]
CATEGORICAL = ["DrivAgeBand", "VehAgeBand", "VehGas", "Area", "VehBrand", "Region"]
FORBIDDEN = {"IDpol", "Exposure", "ClaimCount", "ClaimAmount", "ReportedClaimCount", "GroupID"}
GROUP_ORDER = {"DrivAgeBand": ["under 25", "25–39", "40–59", "60–79", "80+"],
               "VehAgeBand": ["0", "1–4", "5–9", "10–19", "20+"]}


def engineer(df):
    """Fixed transformations; no estimates are learned from validation/test."""
    df = df.copy()
    df["DrivAgeBand"] = pd.cut(df.DrivAge, [0, 25, 40, 60, 80, np.inf],
        right=False, labels=["under 25", "25–39", "40–59", "60–79", "80+"]).astype(str)
    df["VehAgeBand"] = pd.cut(df.VehAge, [-1, 1, 5, 10, 20, np.inf],
        right=False, labels=["0", "1–4", "5–9", "10–19", "20+"]).astype(str)
    df["LogDensity"] = np.log1p(df.Density)
    return df


def load_split(split="train", root=ROOT):
    if split not in {"train", "validation", "test_features"}:
        raise ValueError("Choose train, validation or test_features.")
    path = Path(root) / "data" / f"{split}.csv.gz"
    if not path.exists():
        raise FileNotFoundError(f"Missing {path.name}. Extract the complete workshop folder, including data/.")
    return engineer(pd.read_csv(path))


def model_features(kind="glm", preset="basic", use_bonus_malus=True):
    if kind not in {"glm", "boosting"} or preset not in {"basic", "extended"}:
        raise ValueError("kind: glm/boosting; preset: basic/extended")
    # Same underlying age information, but fixed bands for the GLM.
    features = (["DrivAgeBand", "VehAgeBand"] if kind == "glm"
                else ["DrivAge", "VehAge"]) + ["VehGas"]
    if use_bonus_malus:
        features.append("BonusMalus")
    if preset == "extended":
        features += ["VehPower", "LogDensity", "Area", "VehBrand", "Region"]
    return features


def build_model(kind="glm", preset="basic", use_bonus_malus=True,
                alpha=0.01, max_leaf_nodes=7, learning_rate=0.05, max_iter=100):
    features = model_features(kind, preset, use_bonus_malus)
    cat = [c for c in features if c in CATEGORICAL]
    num = [c for c in features if c in NUMERIC]
    pre = ColumnTransformer([
        ("numeric", StandardScaler(), num),
        ("category", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat)
    ], remainder="drop")
    if kind == "glm":
        estimator = PoissonRegressor(alpha=alpha, max_iter=500, tol=1e-7)
    elif kind == "boosting":
        estimator = HistGradientBoostingRegressor(
            loss="poisson", max_leaf_nodes=max_leaf_nodes,
            learning_rate=learning_rate, max_iter=max_iter,
            min_samples_leaf=100, l2_regularization=1.0,
            early_stopping=False, random_state=SEED)
    else:
        raise ValueError("Unknown model")
    return Pipeline([("prepare", pre), ("model", estimator)]), features


def fit_model(train, kind="glm", **kwargs):
    model, features = build_model(kind, **kwargs)
    model.fit(train[features], train.ClaimCount / train.Exposure,
              model__sample_weight=train.Exposure)
    return model, features


def annual_rate(df):
    return float(df.ClaimCount.sum() / df.Exposure.sum())


def mean_severity(train):
    """Portfolio-wide cost per claim, estimated from training labels ONLY."""
    if train.ClaimCount.sum() <= 0:
        raise ValueError("No training claims available to estimate mean severity")
    return float(train.ClaimAmount.sum() / train.ClaimCount.sum())


def score_frequency(df, prediction, label="model"):
    pred = np.asarray(prediction, dtype=float)
    if pred.shape != (len(df),) or not np.all(np.isfinite(pred)) or np.any(pred <= 0):
        raise ValueError("Provide one finite, strictly positive annual frequency per policy")
    observed = float(df.ClaimCount.sum())
    expected = float(np.dot(pred, df.Exposure))
    return {"model": label,
            "Poisson deviance (lower better)": float(mean_poisson_deviance(
                df.ClaimCount / df.Exposure, pred, sample_weight=df.Exposure)),
            "observed claims": observed, "expected claims": expected,
            "observed / expected (near 1)": observed / expected}


def group_statistics(df, group="DrivAgeBand"):
    if group not in {"DrivAgeBand", "VehAgeBand", "VehGas", "Area", "Region"}:
        raise ValueError("Choose a displayed grouping variable")
    g = df.groupby(group, observed=True).agg(policies=("IDpol", "size"),
        exposure_years=("Exposure", "sum"), claims=("ClaimCount", "sum"),
        total_cost=("ClaimAmount", "sum"))
    g["claims_per_100_years"] = 100 * g.claims / g.exposure_years
    # Exact Poisson count intervals; fixed exposure, independent constant rate
    # within each group. A zero-count group still has a positive upper bound.
    n = g.claims.to_numpy()
    g["lower_95"] = 100 * np.where(n > 0, 0.5 * chi2.ppf(.025, 2*n), 0) / g.exposure_years
    g["upper_95"] = 100 * 0.5 * chi2.ppf(.975, 2*(n+1)) / g.exposure_years
    if group in GROUP_ORDER:
        g = g.reindex([value for value in GROUP_ORDER[group] if value in g.index])
    return g


def calibration_table(df, pred, group="DrivAgeBand"):
    tmp = df.copy()
    tmp["ExpectedClaims"] = np.asarray(pred) * tmp.Exposure
    g = tmp.groupby(group, observed=True).agg(
        exposure_years=("Exposure", "sum"), observed=("ClaimCount", "sum"),
        expected=("ExpectedClaims", "sum"))
    g["observed_per_100_years"] = 100*g.observed/g.exposure_years
    g["predicted_per_100_years"] = 100*g.expected/g.exposure_years
    if group in GROUP_ORDER:
        g = g.reindex([value for value in GROUP_ORDER[group] if value in g.index])
    return g


def quote(frequency, severity, expense_rate=.25, margin_rate=.05, fixed_expense=30):
    """Illustrative annual EUR price; variable loads are fractions of price."""
    if expense_rate < 0 or margin_rate < 0 or expense_rate + margin_rate >= 1:
        raise ValueError("Expense and margin fractions must be nonnegative and sum to less than 1")
    if severity < 0 or fixed_expense < 0 or np.any(np.asarray(frequency) < 0):
        raise ValueError("Frequency, severity and fixed expense must be nonnegative")
    pure = np.asarray(frequency) * severity
    return (pure + fixed_expense)/(1-expense_rate-margin_rate)


def save_submission(team, kind="glm", preset="basic", use_bonus_malus=True,
                    alpha=.01, max_leaf_nodes=7, learning_rate=.05, max_iter=100):
    import re
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,40}", team):
        raise ValueError("Team name: 1–40 letters, numbers, hyphens or underscores")
    config = dict(preset=preset, use_bonus_malus=use_bonus_malus,
                  alpha=alpha, max_leaf_nodes=max_leaf_nodes,
                  learning_rate=learning_rate, max_iter=max_iter)
    train, test = load_split("train"), load_split("test_features")
    model, features = fit_model(train, kind, **config)
    frequency = model.predict(test[features])
    severity = mean_severity(train)
    output = ROOT / "submissions"
    output.mkdir(exist_ok=True)
    table = pd.DataFrame({"IDpol": test.IDpol,
        "predicted_annual_frequency": frequency,
        "predicted_annual_pure_premium": frequency*severity})
    csv = output / f"{team}_predictions.csv"
    table.to_csv(csv, index=False)
    (output / f"{team}_config.json").write_text(json.dumps(
        {"team": team, "model": kind, "features": features,
         "training_mean_severity_eur": severity, **config}, indent=2), encoding="utf-8")
    return csv
