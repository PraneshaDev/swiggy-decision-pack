import sys
sys.path.insert(0, ".")
import os
import pandas as pd
from helpers import fmt
from part_a import clean_data
from part_b import build_tables


def score_table(cuisine, w):
    """z-score three columns across the 12 cuisines, then combine with weights w = (orders, rating, restaurants)."""
    t = pd.DataFrame(index=cuisine.index)
    t["z_mean_orders"] = (cuisine["mean_orders"] - cuisine["mean_orders"].mean()) / cuisine["mean_orders"].std()
    t["z_mean_rating"] = (cuisine["mean_rating"] - cuisine["mean_rating"].mean()) / cuisine["mean_rating"].std()
    t["z_restaurants"] = (cuisine["restaurants"] - cuisine["restaurants"].mean()) / cuisine["restaurants"].std()
    t["score"] = w[0] * t["z_mean_orders"] + w[1] * t["z_mean_rating"] + w[2] * t["z_restaurants"]
    return t.sort_values(by="score", ascending=False)


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df, _ = clean_data()
    cuisine, tier, cell = build_tables(df)   # full-precision cuisine table, kept in memory

    base = score_table(cuisine, (0.50, 0.30, -0.20))
    base.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    alt_weights = {"demand": (0.70, 0.20, -0.10),
                   "quality": (0.30, 0.50, -0.20),
                   "headroom": (0.40, 0.20, -0.40)}
    top3 = {"base": list(base.index[:3])}
    for name, w in alt_weights.items():
        top3[name] = list(score_table(cuisine, w).index[:3])

    stable = [c for c in top3["base"]
              if c in top3["demand"] and c in top3["quality"] and c in top3["headroom"]]

    res = {}
    for i in range(3):
        res[f"pick_{i + 1}"] = base.index[i]
        res[f"pick_{i + 1}_score"] = float(base.iloc[i]["score"])
    res["top3_demand"] = "; ".join(top3["demand"])
    res["top3_quality"] = "; ".join(top3["quality"])
    res["top3_headroom"] = "; ".join(top3["headroom"])
    res["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    res["count_stable_in_all_four"] = len(stable)

    KEYS = ["pick_1", "pick_2", "pick_3", "pick_1_score", "pick_2_score", "pick_3_score",
            "top3_demand", "top3_quality", "top3_headroom",
            "stable_in_all_four", "count_stable_in_all_four"]
    with open("outputs/part_c_results.txt", "w") as f:
        for k in KEYS:
            f.write(f"{k} = {fmt(res[k])}\n")
    print(open("outputs/part_c_results.txt").read())
    print(open("outputs/part_c_scores.csv").read())
