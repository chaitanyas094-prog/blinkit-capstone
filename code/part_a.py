import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

CLUSTER_MAP = {
    "andheri": "Andheri", "andheri w": "Andheri", "powai": "Powai", "thane": "Thane",
    "koramangala": "Koramangala", "kormangala": "Koramangala",
    "whitefield": "Whitefield", "white field": "Whitefield",
    "hsr": "HSR Layout", "hsr layout": "HSR Layout",
}


def clean_cluster(x):
    return CLUSTER_MAP[x.strip().lower()]


def clean_category(x):
    return x.strip().lower().replace("and", "&").title()


def hour_of(ts):
    return int(ts[11:13])


def band_of(h):
    if 6 <= h <= 10:
        return "Morning"
    if 11 <= h <= 14:
        return "Lunch"
    if 15 <= h <= 18:
        return "Afternoon"
    return "Evening"


def build_clean(return_stats=False):
    """Apply the pinned Part A cleaning rules; return the clean table (and a stats dict)."""
    raw = load_csv("data/orders_raw.csv")
    s = {"raw_rows": len(raw)}

    # 1. duplicates
    df = drop_exact_duplicates(raw).copy()
    s["rows_after_dedupe"] = len(df)
    s["duplicate_rows"] = s["raw_rows"] - s["rows_after_dedupe"]

    # 2. defect counts (after dedupe, before any replacement)
    s["blank_delivery_min"] = int(df["delivery_min"].isna().sum())
    s["impossible_delivery"] = int((df["delivery_min"] > 90).sum())
    s["impossible_distance"] = int((df["distance_km"] > 10).sum())
    s["distinct_cluster_spellings_before"] = count_distinct(df["cluster"])
    s["distinct_category_spellings_before"] = count_distinct(df["category"])

    # 3. standardise text
    df["cluster"] = df["cluster"].map(clean_cluster)
    df["category"] = df["category"].map(clean_category)
    s["distinct_cluster_after"] = count_distinct(df["cluster"])
    s["distinct_category_after"] = count_distinct(df["category"])

    # 4. impossible values -> median of valid values (computed BEFORE replacing)
    med_del = float(df[df["delivery_min"] <= 90]["delivery_min"].median())
    med_dist = float(df[df["distance_km"] <= 10]["distance_km"].median())
    s["median_valid_delivery"] = med_del
    s["median_valid_distance"] = med_dist
    df.loc[df["delivery_min"] > 90, "delivery_min"] = med_del
    df.loc[df["distance_km"] > 10, "distance_km"] = med_dist

    # 5. drop blank delivery times
    df = df.dropna()
    s["rows_clean"] = len(df)

    # 6. derived columns
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(hour_of)
    df["band"] = df["order_hour"].map(band_of)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)

    s["distinct_order_dates"] = count_distinct(df["order_date"])
    s["orders_mumbai"] = int((df["city"] == "Mumbai").sum())
    s["orders_bengaluru"] = int((df["city"] == "Bengaluru").sum())
    s["on_time_pct"] = float(df["on_time"].mean() * 100)
    s["on_time_pct_strict"] = float(df["on_time_strict"].mean() * 100)
    s["mean_delivery_min"] = float(df["delivery_min"].mean())
    s["median_delivery_min"] = float(df["delivery_min"].median())
    s["fruits_veg_orders"] = int(df["fruits_veg"].sum())
    s["evening_peak_orders"] = int(df["evening_peak"].sum())
    return (df, s) if return_stats else df


KEYS = ["raw_rows", "duplicate_rows", "rows_after_dedupe", "blank_delivery_min", "impossible_delivery",
        "impossible_distance", "distinct_cluster_spellings_before", "distinct_category_spellings_before",
        "distinct_cluster_after", "distinct_category_after", "median_valid_delivery", "median_valid_distance",
        "rows_clean", "distinct_order_dates", "orders_mumbai", "orders_bengaluru", "on_time_pct",
        "on_time_pct_strict", "mean_delivery_min", "median_delivery_min", "fruits_veg_orders",
        "evening_peak_orders"]


if __name__ == "__main__":
    raw = load_csv("data/orders_raw.csv")
    fp = [f"orders_raw.csv rows = {len(raw)}",
          f"sum of items = {int(raw['items'].sum())}",
          f"sum of store_id = {int(raw['store_id'].sum())}"]
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fp) + "\n")
    df, s = build_clean(return_stats=True)
    with open("outputs/part_a_results.txt", "w") as f:
        for k in KEYS:
            f.write(f"{k} = {fmt(s[k])}\n")
    print("\n".join(fp))
    print(open("outputs/part_a_results.txt").read())
