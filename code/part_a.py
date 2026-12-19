import sys
sys.path.insert(0, ".")
import os
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]

KEYS = ["raw_rows", "duplicate_rows", "rows_after_dedupe", "blank_rating",
        "impossible_rating", "impossible_price", "negative_orders",
        "distinct_city_spellings_before", "distinct_cuisine_spellings_before",
        "distinct_city_after", "distinct_cuisine_after",
        "median_valid_rating", "median_valid_price", "median_valid_orders",
        "mean_rating_observed", "tier1_rows", "tier2_rows_excluded",
        "chain_restaurants", "tier_Budget", "tier_Mid", "tier_Premium", "tier_Luxe",
        "total_monthly_orders", "mean_monthly_orders", "mean_rating_clean"]


def clean_city(x):
    s = str(x).strip().lower()
    synonyms = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                "calcutta": "Kolkata", "madras": "Chennai"}
    if s in synonyms:
        return synonyms[s]
    return s.title()


def clean_cuisine(x):
    s = str(x).strip().lower().replace("-", " ")
    if s == "fastfood":
        s = "fast food"
    return s.title()


def clean_chain(x):
    s = str(x).strip().lower()
    return 1 if s in ("yes", "y") else 0


def price_tier(p):
    if p < 300:
        return "Budget"
    elif p < 600:
        return "Mid"
    elif p < 1000:
        return "Premium"
    else:
        return "Luxe"


def clean_data():
    """Runs the pinned cleaning rules from the raw file. Returns (cleaned Tier-1 table, results dict)."""
    r = {}
    raw = load_csv("data/restaurants_raw.csv")
    r["raw_rows"] = len(raw)

    # Rule 1: duplicates
    df = drop_exact_duplicates(raw).copy()
    r["rows_after_dedupe"] = len(df)
    r["duplicate_rows"] = r["raw_rows"] - r["rows_after_dedupe"]

    # Rule 2: count defects (after dedupe, before any change)
    r["blank_rating"] = int(df["rating"].isna().sum())
    r["impossible_rating"] = int((df["rating"] > 5).sum())
    r["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    r["negative_orders"] = int((df["monthly_orders"] < 0).sum())
    r["distinct_city_spellings_before"] = count_distinct(df["city"])
    r["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])

    # Rule 3: standardise text
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    r["distinct_city_after"] = count_distinct(df["city"])
    r["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # Rule 4: impossible values -> median of valid values (computed first)
    r["median_valid_rating"] = float(df.loc[df["rating"] <= 5, "rating"].median())
    r["median_valid_price"] = float(df.loc[df["price_for_two"] <= 3000, "price_for_two"].median())
    r["median_valid_orders"] = float(df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median())
    df.loc[df["rating"] > 5, "rating"] = r["median_valid_rating"]
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = r["median_valid_price"]
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = r["median_valid_orders"]

    # Rule 5: blank ratings -> mean of non-blank ratings
    r["mean_rating_observed"] = float(df["rating"].mean())
    df["rating"] = df["rating"].fillna(r["mean_rating_observed"])

    # Rule 6: Tier-1 only
    r["tier1_rows"] = int(df["city"].isin(TIER1).sum())
    r["tier2_rows_excluded"] = r["rows_after_dedupe"] - r["tier1_rows"]
    df = df[df["city"].isin(TIER1)].copy()

    # Rule 7: price tier
    df["price_tier"] = df["price_for_two"].map(price_tier)

    r["chain_restaurants"] = int(df["is_chain"].sum())
    for t in ["Budget", "Mid", "Premium", "Luxe"]:
        r["tier_" + t] = int((df["price_tier"] == t).sum())
    r["total_monthly_orders"] = int(df["monthly_orders"].sum())
    r["mean_monthly_orders"] = float(df["monthly_orders"].mean())
    r["mean_rating_clean"] = float(df["rating"].mean())
    return df, r


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    raw = load_csv("data/restaurants_raw.csv")
    fp = [f"restaurants_raw.csv rows = {len(raw)}",
          f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}",
          f"sum of price_for_two = {int(raw['price_for_two'].sum())}"]
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fp) + "\n")

    df, results = clean_data()
    with open("outputs/part_a_results.txt", "w") as f:
        for k in KEYS:
            f.write(f"{k} = {fmt(results[k])}\n")
    print(open("outputs/fingerprint.txt").read())
    print(open("outputs/part_a_results.txt").read())
