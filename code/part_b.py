
import sys
from pathlib import Path

import numpy as np
import pandas as pd

# Make the project root accessible
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from helpers import load_csv, drop_exact_duplicates, welch_test, fmt


# --------------------------------------------------
# 1. LOAD AND CLEAN DATA
# --------------------------------------------------

df = load_csv(PROJECT_ROOT / "data" / "orders_raw.csv")

# Remove exact duplicates
df = drop_exact_duplicates(df)

# Convert numeric columns
df["delivery_min"] = pd.to_numeric(
    df["delivery_min"], errors="coerce"
)
df["distance_km"] = pd.to_numeric(
    df["distance_km"], errors="coerce"
)

# Calculate medians using valid values
median_delivery = df.loc[
    df["delivery_min"].between(0, 90), "delivery_min"
].median()

median_distance = df.loc[
    df["distance_km"].between(0, 10), "distance_km"
].median()

# Replace impossible values with valid medians
df.loc[
    (df["delivery_min"] < 0) | (df["delivery_min"] > 90),
    "delivery_min"
] = median_delivery

df.loc[
    (df["distance_km"] < 0) | (df["distance_km"] > 10),
    "distance_km"
] = median_distance

# Remove rows with blank delivery time
df = df.dropna(subset=["delivery_min"]).copy()

# Standardise cluster names
cluster_mapping = {
    "Andheri W": "Andheri",
    "andheri": "Andheri",
    "POWAI": "Powai",
    "powai ": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala",
    "Kormangala": "Koramangala",
    "whitefield": "Whitefield",
    "White Field": "Whitefield",
    "HSR": "HSR Layout",
    "hsr layout": "HSR Layout"
}

df["cluster"] = df["cluster"].replace(cluster_mapping)

# Standardise category names
category_mapping = {
    "Dairy and Bread": "Dairy & Bread",
    "dairy & bread": "Dairy & Bread",
    "Fruits and Vegetables": "Fruits & Vegetables",
    "fruits & vegetables": "Fruits & Vegetables",
    "snacks & beverages": "Snacks & Beverages"
}

df["category"] = df["category"].replace(category_mapping)

# Create time-based columns
df["order_ts"] = pd.to_datetime(df["order_ts"])
df["order_date"] = df["order_ts"].dt.date
df["hour"] = df["order_ts"].dt.hour

conditions = [
    df["hour"].between(6, 10),
    df["hour"].between(11, 14),
    df["hour"].between(15, 18)
]

choices = ["Morning", "Lunch", "Afternoon"]

df["band"] = np.select(
    conditions,
    choices,
    default="Evening"
)

# Create strict on-time indicator
df["on_time_inclusive"] = (
    df["delivery_min"] <= 10
).astype(int)


# --------------------------------------------------
# 2. CREATE PERFORMANCE TABLES
# --------------------------------------------------

def performance_table(data, group_column):
    """Calculate order count, on-time percentage and mean delivery time."""

    result = (
        data.groupby(group_column)
        .agg(
            orders=("order_id", "count"),
            on_time_pct=("on_time_inclusive", "mean"),
            mean_delivery_min=("delivery_min", "mean")
        )
        .reset_index()
    )

    result["on_time_pct"] = result["on_time_pct"] * 100

    return result.sort_values(
        "on_time_pct", ascending=True
    ).reset_index(drop=True)


# Cluster × time-band table
cell_table = (
    df.groupby(["cluster", "band"])
    .agg(
        orders=("order_id", "count"),
        on_time_pct=("on_time_inclusive", "mean"),
        mean_delivery_min=("delivery_min", "mean")
    )
    .reset_index()
)

cell_table["on_time_pct"] *= 100

# Include only cells with at least 150 orders
cell_table = cell_table[cell_table["orders"] >= 150].copy()

cell_table["cell"] = (
    cell_table["cluster"] + " | " + cell_table["band"]
)

cell_table = (
    cell_table[
        ["cell", "orders", "on_time_pct", "mean_delivery_min"]
    ]
    .sort_values("on_time_pct", ascending=True)
    .reset_index(drop=True)
)

# Overall time-band table
band_table = performance_table(df, "band")

# Category table
category_table = performance_table(df, "category")

# Overall cluster table
cluster_table = performance_table(df, "cluster")


# --------------------------------------------------
# 3. SAVE FOUR CSV FILES
# --------------------------------------------------

OUTPUT_DIR = PROJECT_ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

cell_table.to_csv(
    OUTPUT_DIR / "part_b_cell_table.csv", index=False
)

band_table.to_csv(
    OUTPUT_DIR / "part_b_band_table.csv", index=False
)

category_table.to_csv(
    OUTPUT_DIR / "part_b_category_table.csv", index=False
)

cluster_table.to_csv(
    OUTPUT_DIR / "part_b_cluster_table.csv", index=False
)


# --------------------------------------------------
# 4. STATISTICAL TEST 1
# --------------------------------------------------

# Select the three worst cluster × time-band cells
worst_cells = cell_table.head(3)["cell"].tolist()

bottleneck_mask = (
    df["cluster"] + " | " + df["band"]
).isin(worst_cells)

bottleneck_orders = df.loc[
    bottleneck_mask, "delivery_min"
]

remaining_orders = df.loc[
    ~bottleneck_mask, "delivery_min"
]

# H1: Bottleneck mean delivery time is greater.
# The helper tests whether mean(a) < mean(b).
# Therefore, pass remaining orders first.
mean_remaining, mean_bottleneck, t1, dof1, p1 = welch_test(
    remaining_orders,
    bottleneck_orders
)

reject1 = p1 < 0.05


# --------------------------------------------------
# 5. STATISTICAL TEST 2
# --------------------------------------------------

thane = df.loc[
    df["cluster"] == "Thane", "delivery_min"
]

powai = df.loc[
    df["cluster"] == "Powai", "delivery_min"
]

# H1: Thane mean delivery time is lower than Powai.
mean_thane, mean_powai, t2, dof2, p2 = welch_test(
    thane,
    powai
)

reject2 = p2 < 0.05


# --------------------------------------------------

# 6. SAVE STATISTICAL TEST RESULTS

# Identify the three worst-performing cells and the fourth-lowest cell
bottleneck_1 = cell_table.iloc[0]
bottleneck_2 = cell_table.iloc[1]
bottleneck_3 = cell_table.iloc[2]
fourth_lowest = cell_table.iloc[3]

# Identify the lowest-performing band, category, and cluster
lowest_band = band_table.iloc[0]
lowest_category = category_table.iloc[0]
lowest_cluster = cluster_table.iloc[0]

# Count orders belonging to the three bottleneck cells
bottleneck_order_count = int(bottleneck_mask.sum())

results = [
    "PART B - REQUIRED SUMMARY METRICS",
    "",
    f"cells_with_150_or_more = {len(cell_table)}",
    f"bottleneck_1 = {bottleneck_1['cell']}",
    f"bottleneck_1_on_time_pct = {fmt(bottleneck_1['on_time_pct'])}",
    f"bottleneck_2 = {bottleneck_2['cell']}",
    f"bottleneck_2_on_time_pct = {fmt(bottleneck_2['on_time_pct'])}",
    f"bottleneck_3 = {bottleneck_3['cell']}",
    f"bottleneck_3_on_time_pct = {fmt(bottleneck_3['on_time_pct'])}",
    f"fourth_lowest_cell = {fourth_lowest['cell']}",
    f"fourth_lowest_on_time_pct = {fmt(fourth_lowest['on_time_pct'])}",
    f"lowest_band = {lowest_band['band']}",
    f"lowest_band_on_time_pct = {fmt(lowest_band['on_time_pct'])}",
    f"lowest_category = {lowest_category['category']}",
    f"lowest_category_on_time_pct = {fmt(lowest_category['on_time_pct'])}",
    f"lowest_cluster = {lowest_cluster['cluster']}",
    f"lowest_cluster_on_time_pct = {fmt(lowest_cluster['on_time_pct'])}",
    f"bottleneck_orders = {bottleneck_order_count}",
    "",
    "TEST 1: REMAINING ORDERS VS BOTTLENECK ORDERS",
    f"test1_mean_a = {fmt(mean_remaining)}",
    f"test1_mean_b = {fmt(mean_bottleneck)}",
    f"test1_t = {fmt(t1)}",
    f"test1_df = {fmt(dof1)}",
    f"test1_p_one_tail = {fmt(p1)}",
    f"test1_reject_h0 = {'yes' if reject1 else 'no'}",
    "",
    "TEST 2: THANE VS POWAI",
    f"test2_mean_a = {fmt(mean_thane)}",
    f"test2_mean_b = {fmt(mean_powai)}",
    f"test2_t = {fmt(t2)}",
    f"test2_df = {fmt(dof2)}",
    f"test2_p_one_tail = {fmt(p2)}",
    f"test2_reject_h0 = {'yes' if reject2 else 'no'}",
]

(OUTPUT_DIR / "part_b_results.txt").write_text(
    "\\n".join(results),
    encoding="utf-8"
)


# 7. CREATE PART B FINDINGS DOCUMENT

# Calculate both SLA definitions
inclusive_sla = (df["delivery_min"] <= 10).mean() * 100
strict_sla = (df["delivery_min"] < 10).mean() * 100

# Format very small p-values clearly
p1_text = "<0.0001" if p1 < 0.0001 else fmt(p1)
p2_text = "<0.0001" if p2 < 0.0001 else fmt(p2)

findings = f"""
# Part B - Bottleneck Analysis and Statistical Tests

## 1. Executive Summary

The analysis covers {len(df):,} cleaned orders. The weakest performance is concentrated in specific cluster and time-band combinations rather than being evenly distributed.

The three weakest eligible cells are {bottleneck_1['cell']},
{bottleneck_2['cell']}, and {bottleneck_3['cell']}.
The weakest overall time band is {lowest_band['band']},
and the weakest category is {lowest_category['category']}.

## 2. Three Worst Bottleneck Cells

| Rank | Cell | Orders | On-time % | Mean delivery (min) |
|---|---|---:|---:|---:|
| 1 | {bottleneck_1['cell']} | {int(bottleneck_1['orders'])} | {fmt(bottleneck_1['on_time_pct'])}% | {fmt(bottleneck_1['mean_delivery_min'])} |
| 2 | {bottleneck_2['cell']} | {int(bottleneck_2['orders'])} | {fmt(bottleneck_2['on_time_pct'])}% | {fmt(bottleneck_2['mean_delivery_min'])} |
| 3 | {bottleneck_3['cell']} | {int(bottleneck_3['orders'])} | {fmt(bottleneck_3['on_time_pct'])}% | {fmt(bottleneck_3['mean_delivery_min'])} |

These three cells contain {bottleneck_order_count:,} orders in total.
They are the priority areas for further operational investigation.

## 3. Fourth-Lowest Cell Comparison

The fourth-lowest cell is **{fourth_lowest['cell']}**, with an on-time rate of {fmt(fourth_lowest['on_time_pct'])}% and {int(fourth_lowest['orders'])} orders.

It performs {fmt(fourth_lowest['on_time_pct'] - bottleneck_3['on_time_pct'])} percentage points better than the third-lowest cell, {bottleneck_3['cell']}.

This gap suggests a noticeable performance separation between the three weakest cells and the next cell.

## 4. Time-Band Analysis

The weakest time band is **{lowest_band['band']}**, with an on-time rate of {fmt(lowest_band['on_time_pct'])}% across {int(lowest_band['orders'])} orders.

The evening period deserves attention because it combines weak on-time performance with substantial order volume. Staffing, rider availability, and preparation capacity should be investigated during this period.

## 5. Category Analysis

The weakest category is **{lowest_category['category']}**, with an on-time rate of {fmt(lowest_category['on_time_pct'])}% across {int(lowest_category['orders'])} orders.

This pattern may justify investigating picking and packing processes, product availability, and preparation time. The analysis alone does not establish the cause.

## 6. Cluster Analysis

The weakest overall cluster is **{lowest_cluster['cluster']}**, with an on-time rate of {fmt(lowest_cluster['on_time_pct'])}% across {int(lowest_cluster['orders'])} orders.

An overall cluster average can hide important time-specific problems. For example, Andheri's evening performance is much weaker than its morning, lunch, and afternoon performance. Therefore, operational decisions should consider cluster and time band together rather than relying only on cluster averages.

## 7. SLA Boundary: Inclusive vs Strict

The inclusive SLA counts an order as on time when delivery takes 10 minutes or less (`delivery_min <= 10`).

The strict SLA counts an order as on time only when delivery takes less than 10 minutes (`delivery_min < 10`).

- Inclusive on-time rate: {fmt(inclusive_sla)}%
- Strict on-time rate: {fmt(strict_sla)}%

The difference occurs because orders taking exactly 10 minutes qualify under the inclusive definition but not under the strict definition. The project uses the inclusive definition for its main on-time KPI.

## 8. Statistical Test 1: Bottleneck vs Remaining Orders

**Purpose:** Test whether the three bottleneck cells have a higher mean delivery time than the remaining orders.

- H0: The bottleneck orders do not have a higher mean delivery time than the remaining orders.
- H1: The bottleneck orders have a higher mean delivery time than the remaining orders.
- Significance level (alpha): 0.05
- Remaining-orders mean: {fmt(mean_remaining)} minutes
- Bottleneck-orders mean: {fmt(mean_bottleneck)} minutes
- t-statistic: {fmt(t1)}
- Degrees of freedom: {fmt(dof1)}
- One-tailed p-value: {p1_text}
- Decision: {"Reject H0" if reject1 else "Fail to reject H0"}

{"The result provides statistically significant evidence that the bottleneck orders have a higher mean delivery time." if reject1 else "The result does not provide sufficient evidence that the bottleneck orders have a higher mean delivery time."}

### Type I Error

A Type I error means rejecting a true null hypothesis. In this business context, it would mean concluding that bottleneck orders have higher mean delivery times when they do not. This could lead to unnecessary changes in staffing, rider allocation, or operational budgets.

### Selection Bias Caveat

The three bottleneck cells were selected because they had the lowest observed on-time rates in this same dataset. Testing these selected cells against the remaining orders can exaggerate the apparent difference. The result should be validated using an independent or future dataset.

## 9. Statistical Test 2: Thane vs Powai

**Purpose:** Test whether Thane has a lower mean delivery time than Powai.

- H0: Thane's mean delivery time is not lower than Powai's.
- H1: Thane's mean delivery time is lower than Powai's.
- Significance level (alpha): 0.05
- Thane mean: {fmt(mean_thane)} minutes
- Powai mean: {fmt(mean_powai)} minutes
- t-statistic: {fmt(t2)}
- Degrees of freedom: {fmt(dof2)}
- One-tailed p-value: {p2_text}
- Decision: {"Reject H0" if reject2 else "Fail to reject H0"}

{"The test provides statistically significant evidence that Thane has a lower mean delivery time than Powai." if reject2 else "The test does not provide sufficient evidence that Thane has a lower mean delivery time than Powai. Failing to reject H0 does not prove that the two clusters have equal mean delivery times."}

### Type II Error

A Type II error means failing to reject a false null hypothesis. In this context, it could mean missing a real delivery-time advantage for Thane. The probability of this error is beta, and statistical power is 1 minus beta.

## 10. Operational Recommendations

1. Investigate rider availability, order volume, and preparation capacity in the three weakest cells.
2. Review evening staffing and rider allocation, particularly in the weakest evening-performing clusters.
3. Examine picking and packing processes for the weakest product category.
4. Monitor cluster performance by time band instead of relying only on overall cluster averages.
5. Recheck performance after operational changes using new data.

These are investigation priorities, not proven causal solutions.

## 11. Limitations and Possible Lurking Variables

This analysis uses a synthetic dataset and may not represent actual Blinkit operations.

The observed cell patterns show associations, not causes. Potential lurking variables include local traffic and weather conditions, store preparation delays, order complexity, and rider availability. These factors were not fully controlled for in this descriptive analysis.

The bottleneck cells were selected and tested using the same dataset, creating a selection-bias risk. Further validation on independent data is recommended.

## 12. Conclusion

Delivery performance varies considerably across clusters, time bands, and product categories. The weakest cells provide focused areas for operational investigation, while overall averages can hide important local patterns.

The statistical tests provide evidence about differences in the analysed sample, but they do not prove what caused those differences. Future analysis should validate these findings with independent operational data.
"""

(PROJECT_ROOT / "docs" / "part_b_findings.md").write_text(
    findings.strip() + "\\n",
    encoding="utf-8"
)

print("Part B findings document section updated successfully!")
# 8. DISPLAY COMPLETION SUMMARY
# --------------------------------------------------

print("PART B ANALYSIS COMPLETED")
print("Clean rows:", len(df))

print("\nThree worst bottleneck cells:")
print(cell_table.head(3).to_string(index=False))

print("\nTime-band performance:")
print(band_table.to_string(index=False))

print("\nCategory performance:")
print(category_table.to_string(index=False))

print("\nCluster performance:")
print(cluster_table.to_string(index=False))

print("\nStatistical test results:")
print("\n".join(results))

print("\nPart B output files saved successfully.")
