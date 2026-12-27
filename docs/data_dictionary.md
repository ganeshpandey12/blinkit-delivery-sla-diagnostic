
# Data Dictionary — Blinkit Delivery SLA Diagnostic

Source table: `orders_raw.csv`

The dataset contains order-level records used to analyse delivery performance.
The data is synthetic and is not actual Blinkit production data.

| Table | Column | Meaning | Unit / Allowed Values | Owning Team | Data-Quality Risk |
|---|---|---|---|---|---|
| orders_raw | order_id | Unique identifier assigned to an order. | Order ID; should be unique. | Data Engineering | Duplicate order records were present: 60 exact duplicate rows were removed, retaining the first occurrence. Duplicate records can inflate order counts and distort KPIs. |
| orders_raw | store_id | Identifier of the store fulfilling the order. | Store ID; integer identifier. | Store Operations | Incorrect or inconsistent store IDs can assign orders to the wrong store and distort store-level comparisons. |
| orders_raw | cluster | Operational delivery area associated with the order. | Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout after standardisation. | City Operations | 17 distinct spellings were reduced to 6 standardised clusters. Inconsistent spelling can split the same area's performance across multiple groups. |
| orders_raw | city | City in which the order was placed. | Mumbai or Bengaluru. | City Operations | Incorrect city labels can distort city-level order volumes and comparisons. |
| orders_raw | category | Product category associated with the order. | Dairy & Bread, Fruits & Vegetables, Snacks & Beverages, Household, Personal Care after standardisation. | Category Operations | 10 distinct spellings were reduced to 5 standardised categories. Inconsistent labels can split category-level performance. |
| orders_raw | order_ts | Timestamp when the order was placed. | Date and time; used to derive order date and hour. | Data Engineering | Invalid or incorrectly formatted timestamps can produce incorrect date, time-band and peak-period analysis. |
| orders_raw | items | Number of items in the order. | Non-negative item count. | Store Operations | Missing or incorrect item counts can distort workload analysis and the relationship between basket size and delivery time. |
| orders_raw | distance_km | Delivery distance from the store to the customer. | Kilometres; valid values are 0 to 10 km for this analysis. | Logistics Operations | 42 impossible values above 10 km were replaced with the median valid distance of 1.8 km. Incorrect distances can distort route and delivery-time analysis. |
| orders_raw | riders_per_open_order | Rider availability relative to open orders. | Numeric ratio; riders per open order. | Rider Operations | Missing, inaccurate or inconsistent availability measurements can misrepresent rider capacity and its relationship with delivery time. |
| orders_raw | delivery_min | Total order delivery time. | Minutes; valid values are 0 to 90 minutes for this analysis. | Delivery Operations | 266 missing values were excluded. 23 impossible values above 90 minutes were replaced with the median valid delivery time of 9 minutes. Errors directly affect SLA calculations. |

## Data Quality Summary

| Data-quality issue | Count | Treatment |
|---|---:|---|
| Exact duplicate rows | 60 | Removed, keeping the first occurrence. |
| Missing delivery times | 266 | Rows removed because delivery time is required for SLA analysis. |
| Impossible delivery times above 90 minutes | 23 | Replaced with the median valid delivery time of 9 minutes. |
| Impossible distances above 10 km | 42 | Replaced with the median valid distance of 1.8 km. |
| Cluster spellings before standardisation | 17 | Standardised into 6 clusters. |
| Category spellings before standardisation | 10 | Standardised into 5 categories. |

**Note:** Median replacement is a cleaning assumption, not a recovery of the original unknown values. It can reduce the influence of extreme invalid values but may also hide some underlying data-quality problems.
