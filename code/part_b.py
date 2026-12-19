import sys
sys.path.insert(0, ".")
import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import clean_data


def build_tables(df):
    # one groupby per column, one key at a time
    cuisine = pd.DataFrame({
        "restaurants": df.groupby("cuisine")["monthly_orders"].count(),
        "total_orders": df.groupby("cuisine")["monthly_orders"].sum(),
        "mean_orders": df.groupby("cuisine")["monthly_orders"].mean(),
        "mean_rating": df.groupby("cuisine")["rating"].mean(),
    }).sort_values(by="total_orders", ascending=False)

    tier = pd.DataFrame({
        "restaurants": df.groupby("price_tier")["monthly_orders"].count(),
        "total_orders": df.groupby("price_tier")["monthly_orders"].sum(),
        "mean_orders": df.groupby("price_tier")["monthly_orders"].mean(),
    }).sort_values(by="mean_orders", ascending=False)

    d = df.copy()
    d["cell"] = d["cuisine"] + " | " + d["price_tier"]
    cell = pd.DataFrame({
        "restaurants": d.groupby("cell")["monthly_orders"].count(),
        "mean_orders": d.groupby("cell")["monthly_orders"].mean(),
    })
    cell = cell[cell["restaurants"] >= 10].sort_values(by="mean_orders", ascending=False)
    return cuisine, tier, cell


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df, _ = clean_data()
    cuisine, tier, cell = build_tables(df)

    cuisine.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cell.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    by_mean = cuisine.sort_values(by="mean_orders", ascending=False)

    res = {}
    res["top_cuisine_by_total_orders"] = cuisine.index[0]
    res["top_cuisine_total_orders"] = int(cuisine.iloc[0]["total_orders"])
    res["top_cuisine_by_mean_orders"] = by_mean.index[0]
    res["top_cuisine_mean_orders"] = float(by_mean.iloc[0]["mean_orders"])
    res["top_price_tier_by_mean_orders"] = tier.index[0]
    for t in ["Budget", "Mid", "Premium", "Luxe"]:
        res["mean_orders_" + t] = float(tier.loc[t, "mean_orders"])
    res["cells_with_10_or_more"] = len(cell)
    res["best_cell"] = cell.index[0]
    res["best_cell_mean_orders"] = float(cell.iloc[0]["mean_orders"])

    # Test 1: Premium vs Mid; Test 2: Pizza vs Mughlai (H1: mean(a) < mean(b))
    pairs = {
        1: (df[df["price_tier"] == "Premium"]["monthly_orders"], df[df["price_tier"] == "Mid"]["monthly_orders"]),
        2: (df[df["cuisine"] == "Pizza"]["monthly_orders"], df[df["cuisine"] == "Mughlai"]["monthly_orders"]),
    }
    for n, (a, b) in pairs.items():
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        res[f"test{n}_mean_a"] = float(mean_a)
        res[f"test{n}_mean_b"] = float(mean_b)
        res[f"test{n}_t"] = float(t)
        res[f"test{n}_df"] = float(dof)
        res[f"test{n}_p_one_tail"] = float(p)
        res[f"test{n}_reject_h0"] = bool(p < 0.05)

    KEYS = ["top_cuisine_by_total_orders", "top_cuisine_total_orders", "top_cuisine_by_mean_orders",
            "top_cuisine_mean_orders", "top_price_tier_by_mean_orders", "mean_orders_Budget",
            "mean_orders_Mid", "mean_orders_Premium", "mean_orders_Luxe", "cells_with_10_or_more",
            "best_cell", "best_cell_mean_orders",
            "test1_mean_a", "test1_mean_b", "test1_t", "test1_df", "test1_p_one_tail", "test1_reject_h0",
            "test2_mean_a", "test2_mean_b", "test2_t", "test2_df", "test2_p_one_tail", "test2_reject_h0"]
    with open("outputs/part_b_results.txt", "w") as f:
        for k in KEYS:
            f.write(f"{k} = {fmt(res[k])}\n")
    print(open("outputs/part_b_results.txt").read())
    for fn in ["cuisine", "tier", "cell"]:
        print(open(f"outputs/part_b_{fn}_table.csv").read())
