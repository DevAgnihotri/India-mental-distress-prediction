"""Shared data prep + modelling helpers for the India district/state analysis.

Mirrors the structure of the original US project (CDC PLACES) with these deliberate fixes:
  * no mean-imputation, no fabricated rows, no national-aggregate row
  * state values are population-weighted means of district values
  * performance is reported with cross-validation (leave-one-state-out / leave-one-out)
  * cluster-robust (by state) standard errors for the district model
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import LeaveOneGroupOut, LeaveOneOut, cross_val_predict

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "india_mock_health_dataset_20k.csv"

MEASURES = {
    "depression": "Depression among adults",
    "distress": "Frequent mental distress among adults",
    "insurance": "Households with health insurance coverage",
    "fuel": "Households using clean cooking fuel",
    "bank": "Women with a bank or savings account they use",
    "sanitation": "Households with improved sanitation facility",
}
GAPS = ["insurance", "fuel", "bank", "sanitation"]  # 100 - coverage = deprivation (%)
FEATURE_SETS = {
    "Depression only": ["depression"],
    "Hardship only": ["hardship"],
    "Combined": ["depression", "hardship"],
}


def load_districts(path=DATA_PATH):
    """One row per district with the six study measures + hardship index (NaN where not computable)."""
    raw = pd.read_csv(path)
    meta = raw.drop_duplicates("DistrictCode")[
        ["StateName", "StateCode", "DistrictName", "DistrictCode", "TotalPopulation", "Geolocation"]
    ].set_index("DistrictCode")
    xy = meta.Geolocation.str.extract(r"POINT \(([-\d.]+) ([-\d.]+)\)").astype(float)
    meta["lon"], meta["lat"] = xy[0], xy[1]
    sel = raw[raw.Measure.isin(MEASURES.values())]
    wide = sel.pivot(index="DistrictCode", columns="Measure", values="Data_Value")
    wide = wide.rename(columns={v: k for k, v in MEASURES.items()})
    df = meta.drop(columns="Geolocation").join(wide).reset_index()
    df = df.rename(columns={"StateName": "state", "StateCode": "abbr", "DistrictName": "district",
                            "DistrictCode": "code", "TotalPopulation": "pop"})
    scaler = {}
    z = pd.DataFrame(index=df.index)
    for g in GAPS:
        gap = 100 - df[g]
        scaler[g] = (float(gap.mean()), float(gap.std(ddof=0)))
        z[g] = (gap - gap.mean()) / gap.std(ddof=0)
    df["hardship"] = z.mean(axis=1).where(z.notna().sum(axis=1) >= 3)
    return df, scaler


def complete_cases(df):
    return df.dropna(subset=["depression", "hardship", "distress"]).copy()


def aggregate_states(df):
    """Population-weighted state means (each measure uses only districts where it is observed)."""
    rows = []
    for (abbr, state), g in df.groupby(["abbr", "state"]):
        r = {"abbr": abbr, "state": state, "population": int(g["pop"].sum()), "districts": len(g)}
        for col in ["depression", "distress", "hardship"]:
            ok = g[col].notna()
            r[col] = float(np.average(g.loc[ok, col], weights=g.loc[ok, "pop"])) if ok.any() else np.nan
        rows.append(r)
    out = pd.DataFrame(rows)
    return out.dropna(subset=["depression", "distress", "hardship"]).reset_index(drop=True)


def metrics(y, pred):
    return {"R2": r2_score(y, pred), "RMSE": mean_squared_error(y, pred) ** 0.5, "MAE": mean_absolute_error(y, pred)}


def cv_predict(df, features, groups=None, model=None):
    model = LinearRegression() if model is None else model
    cv = LeaveOneGroupOut() if groups is not None else LeaveOneOut()
    return cross_val_predict(model, df[features], df["distress"], groups=groups, cv=cv)


def fit_ols(df, features):
    m = LinearRegression().fit(df[features], df["distress"])
    return float(m.intercept_), dict(zip(features, map(float, m.coef_)))


def clustered_ols(df, features, groups, target="distress"):
    """OLS with state-clustered standard errors (CR1 sandwich, normal approximation)."""
    X = np.column_stack([np.ones(len(df)), df[features].to_numpy(float)])
    y = df[target].to_numpy(float)
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    u = y - X @ b
    bread = np.linalg.inv(X.T @ X)
    meat = np.zeros((X.shape[1],) * 2)
    g = np.asarray(groups)
    for k in np.unique(g):
        s = X[g == k].T @ u[g == k]
        meat += np.outer(s, s)
    G, n, p = len(np.unique(g)), len(y), X.shape[1]
    se = np.sqrt(np.diag(bread @ meat @ bread * G / (G - 1) * (n - 1) / (n - p)))
    z = b / se
    return pd.DataFrame({"term": ["const"] + features, "coefficient": b, "clustered_standard_error": se,
                         "p_value": 2 * (1 - norm.cdf(np.abs(z))),
                         "ci_lower_95": b - 1.96 * se, "ci_upper_95": b + 1.96 * se})
