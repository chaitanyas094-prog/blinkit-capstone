import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt, welch_test
from part_a import build_clean


def table_for(df, key):
    g = df.groupby(key)
    t = pd.DataFrame({
        "orders": g["on_time"].count(),
        "on_time_pct": g["on_time"].mean() * 100,
        "mean_delivery_min": g["delivery_min"].mean(),
    })
    return t.sort_values(by="on_time_pct", ascending=True)


if __name__ == "__main__":
    df = build_clean()
    df["cell"] = df["cluster"] + " | " + df["band"]

    cell = table_for(df, "cell")
    cell = cell[cell["orders"] >= 150]
    band = table_for(df, "band")
    cat = table_for(df, "category")
    clu = table_for(df, "cluster")

    cell.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    band.to_csv("outputs/part_b_band_table.csv", index_label="band", float_format="%.4f")
    cat.to_csv("outputs/part_b_category_table.csv", index_label="category", float_format="%.4f")
    clu.to_csv("outputs/part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    top3 = list(cell.index[:3])
    in_b = df["cell"].isin(top3)
    r = {}
    r["cells_with_150_or_more"] = len(cell)
    for i in range(3):
        r[f"bottleneck_{i+1}"] = cell.index[i]
        r[f"bottleneck_{i+1}_on_time_pct"] = float(cell.iloc[i]["on_time_pct"])
    r["fourth_lowest_cell"] = cell.index[3]
    r["fourth_lowest_on_time_pct"] = float(cell.iloc[3]["on_time_pct"])
    r["lowest_band"] = band.index[0]
    r["lowest_band_on_time_pct"] = float(band.iloc[0]["on_time_pct"])
    r["lowest_category"] = cat.index[0]
    r["lowest_category_on_time_pct"] = float(cat.iloc[0]["on_time_pct"])
    r["lowest_cluster"] = clu.index[0]
    r["lowest_cluster_on_time_pct"] = float(clu.iloc[0]["on_time_pct"])
    r["bottleneck_orders"] = int(in_b.sum())

    ma, mb, t, dof, p = welch_test(df[~in_b]["delivery_min"], df[in_b]["delivery_min"])
    r.update(test1_mean_a=ma, test1_mean_b=mb, test1_t=t, test1_df=dof, test1_p_one_tail=p, test1_reject_h0=bool(p < 0.05))
    ma, mb, t, dof, p = welch_test(df[df["cluster"] == "Thane"]["delivery_min"],
                                   df[df["cluster"] == "Powai"]["delivery_min"])
    r.update(test2_mean_a=ma, test2_mean_b=mb, test2_t=t, test2_df=dof, test2_p_one_tail=p, test2_reject_h0=bool(p < 0.05))

    with open("outputs/part_b_results.txt", "w") as f:
        for k, v in r.items():
            f.write(f"{k} = {fmt(v)}\n")
    print(open("outputs/part_b_results.txt").read())
    for n in ["cell", "band", "category", "cluster"]:
        print(open(f"outputs/part_b_{n}_table.csv").read())
