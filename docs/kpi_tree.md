
# Blinkit Delivery SLA Diagnostic – KPI Tree

## 1. North Star Metric

**Metric:** On-Time Delivery Percentage (`on_time_pct`)

**Current value:** 77.9025%

**Formula:**
(Number of orders delivered in 10 minutes or less / Total clean orders) × 100

**Business meaning:** This measures the percentage of orders delivered within the promised 10-minute SLA. A higher value indicates better delivery performance.

**Owner:** Delivery Operations Manager

## 2. Influencing Metrics

These metrics help explain operational factors that may influence the North Star metric.

| Metric | Formula | Current Value | How it influences on-time delivery | Owner |
|---|---|---:|---|---|
| Evening peak order share | (evening_peak_orders / rows_clean) × 100 | 31.5663% | A higher share of evening orders may increase delivery pressure and reduce the on-time rate if staffing capacity is insufficient. | Workforce Planning Manager |
| Fruits & Vegetables order share | (fruits_veg_orders / rows_clean) × 100 | 21.6510% | A higher share may increase picking and preparation time, potentially reducing on-time delivery. | Category Operations Manager |
| Average delivery time | Mean of `delivery_min` | 8.7362 minutes | A higher average delivery time indicates slower fulfilment and can reduce the percentage of orders delivered within 10 minutes. | Delivery Operations Manager |
| Average daily order volume | rows_clean / distinct_order_dates | 311.93 orders/day | Higher daily order volume may create operational pressure if rider and store capacity do not increase accordingly. | City Operations Manager |

## 3. Guardrail Metrics

Guardrails ensure that improving the North Star metric does not create other operational or data-quality problems.

| Guardrail | Formula | Current Value | Risk if the North Star is prioritised without protecting this metric | Owner |
|---|---|---:|---|---|
| Strict on-time delivery percentage | (Orders with delivery_min < 10 / Total clean orders) × 100 | 65.0905% | Teams could focus on the inclusive 10-minute SLA while performance for orders delivered in strictly less than 10 minutes remains weak. | Quality Assurance Manager |
| Median delivery time | Median of `delivery_min` | 9.0000 minutes | Focusing only on the on-time percentage could hide worsening delivery times among slower orders. | Delivery Operations Manager |
| Missing delivery-time share | (blank_delivery_min / rows_after_dedupe) × 100 | 2.9556% | Teams could improve reported SLA performance by excluding orders with missing delivery times, making the reported result less reliable. | Data Quality Manager |

## 4. KPI Tree Interpretation

The North Star is on-time delivery percentage. Evening demand, product-category mix, delivery time and daily order volume are influencing metrics that help describe operational performance. Strict SLA performance, median delivery time and missing delivery-time share act as guardrails.

**Analysis type:** This KPI tree is descriptive because it explains current performance and relationships between metrics. Part C adds regression analysis to estimate the relationship between selected operational factors and delivery time.
