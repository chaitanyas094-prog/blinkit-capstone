import sys
sys.path.insert(0, ".")

from helpers import fmt, ols_report
from part_a import build_clean

PRED = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
FINAL = ["items", "distance_km", "evening_peak", "fruits_veg"]

if __name__ == "__main__":
    df = build_clean()
    r = {}
    c = df[PRED].corr()
    r["corr_riders_evening_peak"] = float(c.loc["riders_per_open_order", "evening_peak"])
    r["corr_items_distance"] = float(c.loc["items", "distance_km"])

    ft, fr2, _ = ols_report(df[PRED], df["delivery_min"])
    r["full_model_r2"] = float(fr2)
    r["full_model_coef_evening_peak"] = float(ft.loc["evening_peak", "coef"])
    r["full_model_coef_riders"] = float(ft.loc["riders_per_open_order", "coef"])

    tab, r2, n = ols_report(df[FINAL], df["delivery_min"])
    tab.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")
    r["model_n"] = int(n)
    r["model_r2"] = float(r2)
    for term in ["intercept"] + FINAL:
        r[f"coef_{term}"] = float(tab.loc[term, "coef"])
        r[f"p_{term}"] = float(tab.loc[term, "p_value"])

    ep_orders = int(df["evening_peak"].sum())
    fv_orders = int(df["fruits_veg"].sum())
    fixes = {
        "evening_peak_capacity": r["coef_evening_peak"] * ep_orders,
        "fruits_veg_picking": r["coef_fruits_veg"] * fv_orders,
        "shorter_radius_0_5km": r["coef_distance_km"] * 0.5 * r["model_n"],
    }
    ranked = sorted(fixes.items(), key=lambda kv: kv[1], reverse=True)
    for i, (k, v) in enumerate(ranked):
        r[f"fix_rank_{i+1}"] = k
        r[f"fix_rank_{i+1}_minutes_saved"] = float(v)

    def predict(row):
        return (r["coef_intercept"] + r["coef_items"] * row["items"] + r["coef_distance_km"] * row["distance_km"]
                + r["coef_evening_peak"] * row["evening_peak"] + r["coef_fruits_veg"] * row["fruits_veg"])

    df["prediction"] = df.apply(predict, axis=1)
    df["residual"] = df["delivery_min"] - df["prediction"]
    res = df.groupby("cluster")["residual"].mean().sort_values(ascending=False)
    res.to_frame("residual").to_csv("outputs/part_c_residual_by_cluster.csv", index_label="cluster", float_format="%.4f")
    flagged = sorted(res[res > 0.5].index)
    r["clusters_flagged_residual_gt_0_5"] = "; ".join(flagged) if flagged else "none"
    r["top_residual_cluster"] = res.index[0]
    r["top_residual_cluster_mean"] = float(res.iloc[0])

    with open("outputs/part_c_results.txt", "w") as f:
        for k, v in r.items():
            f.write(f"{k} = {fmt(v)}\n")
    print(open("outputs/part_c_results.txt").read())
    print(open("outputs/part_c_regression.csv").read())
    print(open("outputs/part_c_residual_by_cluster.csv").read())
