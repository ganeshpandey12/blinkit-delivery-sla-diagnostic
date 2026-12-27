# Part B - Bottleneck Analysis and Statistical Tests

## 1. Executive Summary

The analysis covers 8,734 cleaned orders. The weakest performance is concentrated in specific cluster and time-band combinations rather than being evenly distributed.

The three weakest eligible cells are Andheri | Evening,
Koramangala | Evening, and Whitefield | Lunch.
The weakest overall time band is Evening,
and the weakest category is Fruits & Vegetables.

## 2. Three Worst Bottleneck Cells

| Rank | Cell | Orders | On-time % | Mean delivery (min) |
|---|---|---:|---:|---:|
| 1 | Andheri | Evening | 472 | 8.2627% | 13.6377 |
| 2 | Koramangala | Evening | 484 | 30.5785% | 11.8079 |
| 3 | Whitefield | Lunch | 367 | 51.4986% | 10.4741 |

These three cells contain 1,323 orders in total.
They are the priority areas for further operational investigation.

## 3. Fourth-Lowest Cell Comparison

The fourth-lowest cell is **Powai | Evening**, with an on-time rate of 70.1717% and 466 orders.

It performs 18.6730 percentage points better than the third-lowest cell, Whitefield | Lunch.

This gap suggests a noticeable performance separation between the three weakest cells and the next cell.

## 4. Time-Band Analysis

The weakest time band is **Evening**, with an on-time rate of 54.2256% across 2757 orders.

The evening period deserves attention because it combines weak on-time performance with substantial order volume. Staffing, rider availability, and preparation capacity should be investigated during this period.

## 5. Category Analysis

The weakest category is **Fruits & Vegetables**, with an on-time rate of 62.8239% across 1891 orders.

This pattern may justify investigating picking and packing processes, product availability, and preparation time. The analysis alone does not establish the cause.

## 6. Cluster Analysis

The weakest overall cluster is **Andheri**, with an on-time rate of 64.9351% across 1463 orders.

An overall cluster average can hide important time-specific problems. For example, Andheri's evening performance is much weaker than its morning, lunch, and afternoon performance. Therefore, operational decisions should consider cluster and time band together rather than relying only on cluster averages.

## 7. SLA Boundary: Inclusive vs Strict

The inclusive SLA counts an order as on time when delivery takes 10 minutes or less (`delivery_min <= 10`).

The strict SLA counts an order as on time only when delivery takes less than 10 minutes (`delivery_min < 10`).

- Inclusive on-time rate: 77.9025%
- Strict on-time rate: 65.0905%

The difference occurs because orders taking exactly 10 minutes qualify under the inclusive definition but not under the strict definition. The project uses the inclusive definition for its main on-time KPI.

## 8. Statistical Test 1: Bottleneck vs Remaining Orders

**Purpose:** Test whether the three bottleneck cells have a higher mean delivery time than the remaining orders.

- H0: The bottleneck orders do not have a higher mean delivery time than the remaining orders.
- H1: The bottleneck orders have a higher mean delivery time than the remaining orders.
- Significance level (alpha): 0.05
- Remaining-orders mean: 8.1374 minutes
- Bottleneck-orders mean: 12.0907 minutes
- t-statistic: -52.8482
- Degrees of freedom: 1676.2445
- One-tailed p-value: <0.0001
- Decision: Reject H0

The result provides statistically significant evidence that the bottleneck orders have a higher mean delivery time.

### Type I Error

A Type I error means rejecting a true null hypothesis. In this business context, it would mean concluding that bottleneck orders have higher mean delivery times when they do not. This could lead to unnecessary changes in staffing, rider allocation, or operational budgets.

### Selection Bias Caveat

The three bottleneck cells were selected because they had the lowest observed on-time rates in this same dataset. Testing these selected cells against the remaining orders can exaggerate the apparent difference. The result should be validated using an independent or future dataset.

## 9. Statistical Test 2: Thane vs Powai

**Purpose:** Test whether Thane has a lower mean delivery time than Powai.

- H0: Thane's mean delivery time is not lower than Powai's.
- H1: Thane's mean delivery time is lower than Powai's.
- Significance level (alpha): 0.05
- Thane mean: 8.2602 minutes
- Powai mean: 8.3104 minutes
- t-statistic: -0.6139
- Degrees of freedom: 2882.7790
- One-tailed p-value: 0.2697
- Decision: Fail to reject H0

The test does not provide sufficient evidence that Thane has a lower mean delivery time than Powai. Failing to reject H0 does not prove that the two clusters have equal mean delivery times.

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

The observed cell patterns show associations, not causes. Correlation between operational factors and delivery performance does not prove causation. A relationship between two variables may be influenced by other factors. Potential lurking variables include local traffic and weather conditions, store preparation delays, order complexity, and rider availability. These factors were not fully controlled for in this descriptive analysis.

The bottleneck cells were selected and tested using the same dataset, creating a selection-bias risk. Further validation on independent data is recommended.

## 12. Conclusion

Delivery performance varies considerably across clusters, time bands, and product categories. The weakest cells provide focused areas for operational investigation, while overall averages can hide important local patterns.

The statistical tests provide evidence about differences in the analysed sample, but they do not prove what caused those differences. Future analysis should validate these findings with independent operational data.\n