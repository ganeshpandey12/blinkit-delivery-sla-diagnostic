
from pathlib import Path
import sys
import numpy as np
import pandas as pd

# --------------------------------------------------
# 1. PROJECT SETUP
# --------------------------------------------------

PROJECT_ROOT = Path(
    "/content/drive/MyDrive/Blinkit_Delivery_SLA_Project"
)

sys.path.insert(0, str(PROJECT_ROOT))

from helpers import load_csv, drop_exact_duplicates, ols_report, fmt

DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


# --------------------------------------------------
# 2. STANDARDISATION FUNCTIONS FROM PART A
# --------------------------------------------------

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


def get_time_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 14:
        return "Lunch"
    elif 15 <= hour <= 18:
        return "Afternoon"
    else:
        return "Evening"


# --------------------------------------------------
# 3. LOAD AND CLEAN DATA
# --------------------------------------------------

df = load_csv(DATA_DIR / "orders_raw.csv")

df = drop_exact_duplicates(df)

df["delivery_min"] = pd.to_numeric(
    df["delivery_min"], errors="coerce"
)

df["distance_km"] = pd.to_numeric(
    df["distance_km"], errors="coerce"
)

# Calculate valid medians before replacement
delivery_median = df.loc[
    df["delivery_min"].between(0, 90),
    "delivery_min"
].median()

distance_median = df.loc[
    df["distance_km"].between(0, 10),
    "distance_km"
].median()

# Replace impossible non-missing delivery values
impossible_delivery = (
    df["delivery_min"].notna()
    & ~df["delivery_min"].between(0, 90)
)

df.loc[
    impossible_delivery,
    "delivery_min"
] = delivery_median

# Drop missing delivery times
df = df.dropna(subset=["delivery_min"])

# Replace impossible distance values
impossible_distance = (
    df["distance_km"].notna()
    & ~df["distance_km"].between(0, 10)
)

df.loc[
    impossible_distance,
    "distance_km"
] = distance_median

# Fill missing distance values
df["distance_km"] = df["distance_km"].fillna(
    distance_median
)

# Apply exactly the same standardisation as Part A
df["cluster"] = df["cluster"].map(standardise_cluster)
df["category"] = df["category"].map(standardise_category)


# --------------------------------------------------
# 4. CREATE REGRESSION PREDICTORS
# --------------------------------------------------

df["order_ts"] = pd.to_datetime(
    df["order_ts"], errors="coerce"
)

df["order_hour"] = df["order_ts"].dt.hour

df["band"] = df["order_hour"].map(get_time_band)

df["evening_peak"] = (
    df["band"] == "Evening"
).astype(int)

df["fruits_veg"] = (
    df["category"] == "Fruits & Vegetables"
).astype(int)


# --------------------------------------------------
# 5. CHECK PREDICTOR CORRELATIONS
# --------------------------------------------------

predictors = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg",
    "riders_per_open_order"
]

correlation_matrix = df[predictors].corr()

corr_riders_evening_peak = correlation_matrix.loc[
    "riders_per_open_order", "evening_peak"
]

corr_items_distance = correlation_matrix.loc[
    "items", "distance_km"
]


# --------------------------------------------------
# 6. FIT FULL REGRESSION MODEL
# --------------------------------------------------

full_table, full_model_r2, full_model_n = ols_report(
    df[predictors],
    df["delivery_min"]
)

full_model_coef_evening_peak = full_table.loc[
    "evening_peak", "coef"
]

full_model_coef_riders = full_table.loc[
    "riders_per_open_order", "coef"
]


# --------------------------------------------------
# 7. FIT FINAL REGRESSION MODEL
# --------------------------------------------------

final_predictors = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg"
]

final_table, model_r2, model_n = ols_report(
    df[final_predictors],
    df["delivery_min"]
)

# Prepare regression output table
regression_table = final_table.reset_index()

regression_table = regression_table.rename(
    columns={"index": "term"}
)

regression_table = regression_table[
    ["term", "coef", "std_err", "t", "p_value"]
]

regression_table.to_csv(
    OUTPUT_DIR / "part_c_regression.csv",
    index=False
)


# --------------------------------------------------
# 8. ESTIMATE AND RANK THE THREE FIXES
# --------------------------------------------------

evening_peak_orders = int(df["evening_peak"].sum())

fruits_veg_orders = int(df["fruits_veg"].sum())

coef_evening_peak = final_table.loc[
    "evening_peak", "coef"
]

coef_fruits_veg = final_table.loc[
    "fruits_veg", "coef"
]

coef_distance_km = final_table.loc[
    "distance_km", "coef"
]

# Use the exact formulas specified in the project brief
fix_estimates = [
    (
        "evening_peak_capacity",
        coef_evening_peak * evening_peak_orders
    ),
    (
        "fruits_veg_picking",
        coef_fruits_veg * fruits_veg_orders
    ),
    (
        "shorter_radius_0_5km",
        coef_distance_km * 0.5 * model_n
    )
]

# Rank fixes from largest estimated savings to smallest
fix_estimates = sorted(
    fix_estimates,
    key=lambda item: item[1],
    reverse=True
)


# --------------------------------------------------
# 9. CALCULATE ORDER-LEVEL PREDICTIONS AND RESIDUALS
# --------------------------------------------------

def predict_delivery(row):
    return (
        final_table.loc["intercept", "coef"]
        + final_table.loc["items", "coef"] * row["items"]
        + final_table.loc["distance_km", "coef"] * row["distance_km"]
        + final_table.loc["evening_peak", "coef"] * row["evening_peak"]
        + final_table.loc["fruits_veg", "coef"] * row["fruits_veg"]
    )


# Calculate prediction for every clean order using apply()
df["predicted_delivery_min"] = df.apply(
    predict_delivery,
    axis=1
)

# Residual = actual delivery time - predicted delivery time
df["residual"] = (
    df["delivery_min"] - df["predicted_delivery_min"]
)


# --------------------------------------------------
# 10. CALCULATE MEAN RESIDUAL BY CLUSTER
# --------------------------------------------------

residual_by_cluster = (
    df.groupby("cluster")["residual"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

residual_by_cluster.columns = [
    "cluster",
    "residual"
]

# Save the required CSV
residual_by_cluster.to_csv(
    OUTPUT_DIR / "part_c_residual_by_cluster.csv",
    index=False
)

# Flag clusters whose mean residual is above +0.5 minutes
flagged_clusters = sorted(
    residual_by_cluster.loc[
        residual_by_cluster["residual"] > 0.5,
        "cluster"
    ].tolist()
)

if flagged_clusters:
    clusters_flagged_residual_gt_0_5 = "; ".join(
        flagged_clusters
    )
else:
    clusters_flagged_residual_gt_0_5 = "none"

# Highest mean residual cluster
top_residual_cluster = residual_by_cluster.iloc[0]["cluster"]

top_residual_cluster_mean = residual_by_cluster.iloc[0]["residual"]


# --------------------------------------------------
# 11. SAVE ALL PART C RESULTS IN REQUIRED ORDER
# --------------------------------------------------

results = [
    f"corr_riders_evening_peak = {fmt(corr_riders_evening_peak)}",
    f"corr_items_distance = {fmt(corr_items_distance)}",

    f"full_model_r2 = {fmt(full_model_r2)}",
    f"full_model_coef_evening_peak = {fmt(full_model_coef_evening_peak)}",
    f"full_model_coef_riders = {fmt(full_model_coef_riders)}",

    f"model_n = {model_n}",
    f"model_r2 = {fmt(model_r2)}",

    f"coef_intercept = {fmt(final_table.loc['intercept', 'coef'])}",
    f"p_intercept = {fmt(final_table.loc['intercept', 'p_value'])}",

    f"coef_items = {fmt(final_table.loc['items', 'coef'])}",
    f"p_items = {fmt(final_table.loc['items', 'p_value'])}",

    f"coef_distance_km = {fmt(final_table.loc['distance_km', 'coef'])}",
    f"p_distance_km = {fmt(final_table.loc['distance_km', 'p_value'])}",

    f"coef_evening_peak = {fmt(final_table.loc['evening_peak', 'coef'])}",
    f"p_evening_peak = {fmt(final_table.loc['evening_peak', 'p_value'])}",

    f"coef_fruits_veg = {fmt(final_table.loc['fruits_veg', 'coef'])}",
    f"p_fruits_veg = {fmt(final_table.loc['fruits_veg', 'p_value'])}",

    f"fix_rank_1 = {fix_estimates[0][0]}",
    f"fix_rank_1_minutes_saved = {fmt(fix_estimates[0][1])}",

    f"fix_rank_2 = {fix_estimates[1][0]}",
    f"fix_rank_2_minutes_saved = {fmt(fix_estimates[1][1])}",

    f"fix_rank_3 = {fix_estimates[2][0]}",
    f"fix_rank_3_minutes_saved = {fmt(fix_estimates[2][1])}",

    f"clusters_flagged_residual_gt_0_5 = {clusters_flagged_residual_gt_0_5}",
    f"top_residual_cluster = {top_residual_cluster}",
    f"top_residual_cluster_mean = {fmt(top_residual_cluster_mean)}"
]

(OUTPUT_DIR / "part_c_results.txt").write_text(
    "\n".join(results) + "\n",
    encoding="utf-8"
)


# --------------------------------------------------
# 12. DISPLAY RESULTS
# --------------------------------------------------

print("PART C.1 AND C.2 ANALYSIS COMPLETED")

print("\nClean rows:", len(df))

print("Evening peak orders:", evening_peak_orders)

print("Fruits & Vegetables orders:", fruits_veg_orders)

print("\nPredictor correlation matrix:")
print(correlation_matrix.round(4))

print("\nFull model R-squared:", fmt(full_model_r2))

print("Full model evening coefficient:",
      fmt(full_model_coef_evening_peak))

print("Full model riders coefficient:",
      fmt(full_model_coef_riders))

print("\nFinal model R-squared:", fmt(model_r2))

print("Final model observations:", model_n)

print("\nFinal regression table:")
print(regression_table.round(4).to_string(index=False))

print("\nTHREE FIXES - RANKED BY ESTIMATED MINUTES SAVED")

for rank, (fix_name, minutes_saved) in enumerate(
    fix_estimates, start=1
):
    print(
        f"{rank}. {fix_name}: {fmt(minutes_saved)} minutes"
    )

print("\nMEAN RESIDUAL BY CLUSTER")
print(residual_by_cluster.round(4).to_string(index=False))

print(
    "\nFlagged clusters (mean residual > +0.5):",
    clusters_flagged_residual_gt_0_5
)

print(
    "Top residual cluster:",
    top_residual_cluster,
    "| Mean residual:",
    fmt(top_residual_cluster_mean)
)

print("\nPart C output files saved successfully.")
