"""Reproduce and export the district- and state-level tables, figures and model summary."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (FEATURE_SETS, MEASURES, ROOT, aggregate_states, complete_cases, clustered_ols,
                    cv_predict, fit_ols, load_districts, metrics)

FIG, TAB = ROOT / "outputs" / "figures", ROOT / "outputs" / "tables"


def main():
    FIG.mkdir(parents=True, exist_ok=True); TAB.mkdir(parents=True, exist_ok=True)
    raw, scaler = load_districts()
    d = complete_cases(raw)
    st = aggregate_states(raw)
    groups = d["abbr"]

    # ---------- district level: leave-one-state-out CV ----------
    comp_rows, st_rows, preds = [], [], {}
    for name, feats in FEATURE_SETS.items():
        p = cv_predict(d, feats, groups); preds[name] = p
        comp_rows.append({"Model": name, "Predictors": ", ".join(feats), **metrics(d.distress, p)})
        t = pd.DataFrame({"abbr": d.abbr, "e": d.distress - p})
        m = t.groupby("abbr").agg(districts=("e", "size"), MAE=("e", lambda v: v.abs().mean()),
                                  MSE=("e", lambda v: (v ** 2).mean())).reset_index()
        m["RMSE"] = np.sqrt(m.MSE); m["Model"] = name; st_rows.append(m)
    comparison = pd.DataFrame(comp_rows).sort_values("RMSE").reset_index(drop=True)
    sm = pd.concat(st_rows, ignore_index=True)
    balanced = sm.groupby("Model").agg(mean_state_RMSE=("RMSE", "mean"), median_state_RMSE=("RMSE", "median"),
                                       mean_state_MAE=("MAE", "mean"), median_state_MAE=("MAE", "median")
                                       ).sort_values("mean_state_RMSE").reset_index()
    piv = sm.pivot(index="abbr", columns="Model", values="RMSE")
    d["cv_pred"] = preds["Combined"]; d["cv_resid"] = d.distress - d.cv_pred
    bias = d.groupby("abbr").agg(districts=("code", "size"), mean_residual=("cv_resid", "mean"),
                                 mean_absolute_residual=("cv_resid", lambda v: v.abs().mean())
                                 ).sort_values("mean_absolute_residual", ascending=False).reset_index()
    coefs = clustered_ols(d, ["depression", "hardship"], groups)
    zs = pd.DataFrame(StandardScaler().fit_transform(d[["depression", "hardship", "distress"]]),
                      columns=["depression", "hardship", "distress"])
    stdc = clustered_ols(zs, ["depression", "hardship"], groups.to_numpy())[
        ["term", "coefficient", "clustered_standard_error", "p_value"]].rename(columns={"coefficient": "standardized_coefficient"})
    cols = ["depression", "insurance", "fuel", "bank", "sanitation", "hardship", "distress"]
    corr = d[cols].corr().rename_axis("measure").reset_index()
    miss = pd.DataFrame({"missing_count": raw[list(MEASURES)].isna().sum(),
                         "missing_percent": raw[list(MEASURES)].isna().mean() * 100}).rename_axis("measure").reset_index()

    # ---------- state level: leave-one-out CV on pop-weighted state means ----------
    srows, spred = [], {}
    for name, feats in FEATURE_SETS.items():
        p = cv_predict(st, feats); spred[name] = p
        srows.append({"Model": name, "Predictors": ", ".join(feats), **metrics(st.distress, p)})
    rf = cv_predict(st, ["depression", "hardship"], model=RandomForestRegressor(n_estimators=300, random_state=42))
    srows.append({"Model": "Random forest (benchmark)", "Predictors": "depression, hardship", **metrics(st.distress, rf)})
    state_cmp = pd.DataFrame(srows)
    s_int, s_co = fit_ols(st, ["depression", "hardship"])
    s_fit = clustered_ols(st, ["depression", "hardship"], st.abbr)  # each state is its own cluster -> HC-style SEs
    st["cv_pred"] = spred["Combined"]

    d_int, d_co = fit_ols(d, ["depression", "hardship"])
    d["pred"] = d_int + d_co["depression"] * d.depression + d_co["hardship"] * d.hardship

    exports = {
        "district_missingness_summary.csv": miss, "district_measure_correlations.csv": corr,
        "district_model_comparison.csv": comparison, "district_state_balanced_model_comparison.csv": balanced,
        "district_state_model_metrics.csv": sm.sort_values(["Model", "RMSE"], ascending=[True, False]),
        "district_combined_not_better_than_depression.csv": piv.loc[piv.Combined >= piv["Depression only"]].reset_index(),
        "district_combined_not_better_than_financial.csv": piv.loc[piv.Combined >= piv["Hardship only"]].reset_index(),
        "district_state_residual_bias.csv": bias, "district_clustered_coefficients.csv": coefs,
        "district_standardized_coefficients.csv": stdc, "state_model_comparison.csv": state_cmp,
        "state_coefficients.csv": s_fit,
        "district_predictions.csv": d[["state", "abbr", "district", "code", "pop", "depression", "hardship", "distress", "cv_pred", "cv_resid"]],
        "state_predictions.csv": st[["state", "abbr", "population", "depression", "hardship", "distress", "cv_pred"]],
    }
    for fn, t in exports.items():
        t.to_csv(TAB / fn, index=False, float_format="%.6f")

    # ---------- figures ----------
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(1, 3, figsize=(15, 4))
    for c, a in zip(["depression", "hardship", "distress"], ax):
        sns.histplot(d, x=c, bins=30, kde=True, ax=a, color="#8e2a23"); a.set_title(c.title()); a.set_ylabel("Districts")
    fig.tight_layout(); fig.savefig(FIG / "district_measure_distributions.png", dpi=200); plt.close(fig)
    fig, a = plt.subplots(figsize=(9, 7)); sns.heatmap(d[cols].corr(), annot=True, fmt=".2f", cmap="vlag", center=0, square=True, ax=a)
    a.set_title("District-level correlations (mock data)"); fig.tight_layout(); fig.savefig(FIG / "district_measure_correlations.png", dpi=200); plt.close(fig)
    lo, hi = min(d.distress.min(), d.cv_pred.min()), max(d.distress.max(), d.cv_pred.max())
    fig, a = plt.subplots(figsize=(7, 6)); sns.scatterplot(d, x="distress", y="cv_pred", hue="abbr", legend=False, alpha=.6, s=22, ax=a)
    a.plot([lo, hi], [lo, hi], "k--"); a.set_xlabel("Observed frequent mental distress (%)"); a.set_ylabel("Leave-one-state-out prediction (%)")
    a.set_title("Observed vs predicted · districts"); fig.tight_layout(); fig.savefig(FIG / "district_observed_vs_predicted.png", dpi=200); plt.close(fig)
    fig, ax = plt.subplots(1, 2, figsize=(13, 5)); sns.scatterplot(d, x="cv_pred", y="cv_resid", alpha=.5, s=20, ax=ax[0]); ax[0].axhline(0, color="k", ls="--")
    ax[0].set_title("Residuals vs predicted"); sns.histplot(d, x="cv_resid", bins=30, kde=True, ax=ax[1], color="#3d6b3d"); ax[1].set_title("Residual distribution")
    fig.tight_layout(); fig.savefig(FIG / "district_residual_diagnostics.png", dpi=200); plt.close(fig)
    fig, a = plt.subplots(figsize=(7, 6)); a.scatter(st.distress, st.cv_pred, c="#8e2a23", s=st.population / 4e6 + 12)
    for _, r in st.iterrows(): a.annotate(r.abbr, (r.distress, r.cv_pred), fontsize=7, xytext=(3, 3), textcoords="offset points")
    lo, hi = min(st.distress.min(), st.cv_pred.min()), max(st.distress.max(), st.cv_pred.max()); a.plot([lo, hi], [lo, hi], "k--")
    a.set_xlabel("Observed (%)"); a.set_ylabel("Leave-one-out prediction (%)"); a.set_title("Observed vs predicted · states (bubble = population)")
    fig.tight_layout(); fig.savefig(FIG / "state_observed_vs_predicted.png", dpi=200); plt.close(fig)

    cmp_d = comparison.set_index("Model"); cmp_s = state_cmp.set_index("Model")
    summary = {
        "state": {"intercept": s_int, "depression": s_co["depression"], "hardship": s_co["hardship"], "n": len(st),
                  "r2_cv": cmp_s.loc["Combined", "R2"], "rmse_cv": cmp_s.loc["Combined", "RMSE"], "mae_cv": cmp_s.loc["Combined", "MAE"],
                  "r2_dep_only": cmp_s.loc["Depression only", "R2"], "r2_hard_only": cmp_s.loc["Hardship only", "R2"],
                  "r2_rf": cmp_s.loc["Random forest (benchmark)", "R2"]},
        "district": {"intercept": d_int, "depression": d_co["depression"], "hardship": d_co["hardship"], "n": len(d),
                     "n_total": len(raw), "n_states": int(d.abbr.nunique()),
                     "r2_cv": cmp_d.loc["Combined", "R2"], "rmse_cv": cmp_d.loc["Combined", "RMSE"], "mae_cv": cmp_d.loc["Combined", "MAE"],
                     "r2_dep_only": cmp_d.loc["Depression only", "R2"], "r2_hard_only": cmp_d.loc["Hardship only", "R2"]},
        "ranges": {"depression": [float(d.depression.min()), float(d.depression.max())],
                   "hardship": [float(d.hardship.min()), float(d.hardship.max())],
                   "distress": [float(d.distress.min()), float(d.distress.max())]},
        "missing_states": sorted(set(raw.abbr) - set(d.abbr)),
        "hardship_scaler": {k: list(v) for k, v in scaler.items()},
    }
    (ROOT / "outputs" / "model_summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    print(comparison.round(3).to_string()); print(state_cmp.round(3).to_string()); print(coefs.round(4).to_string())


if __name__ == "__main__":
    main()
