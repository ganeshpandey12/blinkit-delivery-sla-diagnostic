
import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def standardise_cluster(value):
    value = value.strip().lower()

    mapping = {
        "andheri": "Andheri",
        "andheri w": "Andheri",
        "powai": "Powai",
        "thane": "Thane",
        "koramangala": "Koramangala",
        "kormangala": "Koramangala",
        "whitefield": "Whitefield",
        "white field": "Whitefield",
        "hsr": "HSR Layout",
        "hsr layout": "HSR Layout"
    }

    return mapping[value]


def standardise_category(value):
    value = value.strip().lower()
    value = value.replace(" and ", " & ")
    return value.title()


def get_order_hour(ts):
    return int(ts[11:13])


def get_time_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 14:
        return "Lunch"
    elif 15 <= hour <= 18:
        return "Afternoon"
    else:
        return "Evening"


def clean_orders():
    # 1. Load raw data
    df = load_csv("data/orders_raw.csv")
    raw_rows = len(df)

    # 2. Count and remove exact duplicates
    df = drop_exact_duplicates(df)
    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows - rows_after_dedupe

    # 3. Count defects before making corrections
    blank_delivery_min = int(df["delivery_min"].isna().sum())

    impossible_delivery = int(
        (df["delivery_min"] > 90).sum()
    )

    impossible_distance = int(
        (df["distance_km"] > 10).sum()
    )

    distinct_cluster_spellings_before = count_distinct(
        df["cluster"]
    )

    distinct_category_spellings_before = count_distinct(
        df["category"]
    )

    # 4. Calculate medians from valid values before replacement
    median_valid_delivery = df.loc[
        df["delivery_min"] <= 90, "delivery_min"
    ].median()

    median_valid_distance = df.loc[
        df["distance_km"] <= 10, "distance_km"
    ].median()

    # 5. Standardise cluster and category names
    df["cluster"] = df["cluster"].map(standardise_cluster)
    df["category"] = df["category"].map(standardise_category)

    distinct_cluster_after = count_distinct(df["cluster"])
    distinct_category_after = count_distinct(df["category"])

    # 6. Replace impossible values using the previously calculated medians
    df.loc[
        df["delivery_min"] > 90, "delivery_min"
    ] = median_valid_delivery

    df.loc[
        df["distance_km"] > 10, "distance_km"
    ] = median_valid_distance

    # 7. Remove rows with missing delivery time
    df = df.dropna(subset=["delivery_min"]).copy()

    rows_clean = len(df)

    # 8. Create derived columns
    df["order_date"] = pd.to_datetime(
        df["order_ts"]
    ).dt.normalize()

    df["order_hour"] = df["order_ts"].map(get_order_hour)

    df["band"] = df["order_hour"].map(get_time_band)

    # Inclusive SLA: 10 minutes or less
    df["on_time"] = (
        df["delivery_min"] <= 10
    ).astype(int)

    # Strict SLA: less than 10 minutes
    df["on_time_strict"] = (
        df["delivery_min"] < 10
    ).astype(int)

    df["fruits_veg"] = (
        df["category"] == "Fruits & Vegetables"
    ).astype(int)

    df["evening_peak"] = (
        df["band"] == "Evening"
    ).astype(int)

    # 9. Calculate final Part A results
    results = {
        "raw_rows": int(raw_rows),
        "duplicate_rows": int(duplicate_rows),
        "rows_after_dedupe": int(rows_after_dedupe),
        "blank_delivery_min": int(blank_delivery_min),
        "impossible_delivery": int(impossible_delivery),
        "impossible_distance": int(impossible_distance),
        "distinct_cluster_spellings_before": int(distinct_cluster_spellings_before),
        "distinct_category_spellings_before": int(distinct_category_spellings_before),
        "distinct_cluster_after": int(distinct_cluster_after),
        "distinct_category_after": int(distinct_category_after),
        "median_valid_delivery": median_valid_delivery,
        "median_valid_distance": median_valid_distance,
        "rows_clean": int(rows_clean),
        "distinct_order_dates": count_distinct(df["order_date"]),
        "orders_mumbai": int((df["city"] == "Mumbai").sum()),
        "orders_bengaluru": int((df["city"] == "Bengaluru").sum()),
        "on_time_pct": df["on_time"].mean() * 100,
        "on_time_pct_strict": df["on_time_strict"].mean() * 100,
        "mean_delivery_min": df["delivery_min"].mean(),
        "median_delivery_min": df["delivery_min"].median(),
        "fruits_veg_orders": int(df["fruits_veg"].sum()),
        "evening_peak_orders": int(df["evening_peak"].sum())
    }

    return df, results


def main():
    df_clean, results = clean_orders()

    # Write results file
    with open(
        "outputs/part_a_results.txt",
        "w",
        encoding="utf-8"
    ) as file:

        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    print("PART A ANALYSIS COMPLETED")
    print("Clean rows:", len(df_clean))
    print("\nPart A results:")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")


if __name__ == "__main__":
    main()
