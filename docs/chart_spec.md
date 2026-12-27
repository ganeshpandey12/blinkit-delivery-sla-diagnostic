# Part D.3 — Dashboard Chart Specification

## Dashboard title
Blinkit 10-Minute Delivery SLA: Mumbai & Bengaluru

**Purpose:** Identify where the 10-minute delivery promise is breaking and compare the estimated impact of three operational improvements.

**Data note:** All figures come from a synthetic four-week dataset. They are not verified Blinkit production results.

---

## Chart 1 — Worst Delivery Bottlenecks

### Business question
Which cluster and time-band combinations have the weakest 10-minute on-time delivery performance?

### Chart type and selection rule
Horizontal bar chart.

A horizontal bar chart is appropriate because it makes it easy to compare the three worst-performing combinations and read their labels.

### Axes and units
- X-axis: On-time delivery rate (%).
- Y-axis: Cluster and time-band combination.

### Baseline and lie-factor rule
- Start the percentage axis at zero.
- Do not truncate the axis to exaggerate differences.
- Keep the same scale when comparing these combinations.
- Lie factor target: 1.0; visual bar lengths must represent the actual values proportionally.

### Colour rule
Use a colourblind-friendly palette:
- Dark blue (#0072B2) for the bars.
- Dark grey (#333333) for labels.
- Avoid rainbow gradients and red-green-only distinctions.

### Data table

| Cluster and time band | Orders | On-time rate (%) |
|---|---:|---:|
| Andheri — Evening | 472 | 8.26 |
| Koramangala — Evening | 484 | 30.58 |
| Whitefield — Lunch | 367 | 51.50 |

**Interpretation:** Andheri Evening is the most severe bottleneck, with only 8.26% of orders meeting the 10-minute SLA.

---

## Chart 2 — On-Time Performance by Product Category

### Business question
Which product categories have the weakest on-time delivery performance?

### Chart type and selection rule
Horizontal bar chart, sorted from lowest to highest on-time rate.

This chart allows operations managers to identify categories that may need fulfilment or picking improvements.

### Axes and units
- X-axis: On-time delivery rate (%).
- Y-axis: Product category.

### Baseline and lie-factor rule
- Start the percentage axis at zero.
- Use a consistent scale from zero to 100%.
- Do not truncate the axis.
- Lie factor target: 1.0; bar lengths must accurately represent the percentages.

### Colour rule
- Use a single accessible blue colour (#0072B2) for all category bars.
- Highlight Fruits & Vegetables using a distinct orange (#E69F00).
- Do not use rainbow colours or rely only on red and green.

### Data table

| Product category | Orders | On-time rate (%) |
|---|---:|---:|
| Fruits & Vegetables | 1,891 | 62.82 |
| Dairy & Bread | 2,645 | 81.85 |
| Snacks & Beverages | 2,091 | 81.97 |
| Household | 1,064 | 82.24 |
| Personal Care | 1,043 | 82.65 |

**Interpretation:** Fruits & Vegetables has the weakest category performance, with a 62.82% on-time rate across 1,891 orders.

**Additional context:** The Evening time band has a 54.23% on-time rate across 2,757 orders. This is the weakest time band in the analysis.

---

## Chart 3 — Estimated Minutes Saved by Operational Fix

### Business question
Which proposed intervention has the largest estimated delivery-time saving?

### Chart type and selection rule
Horizontal bar chart, sorted from highest to lowest estimated minutes saved.

A horizontal bar chart makes the relative estimated impact of the three interventions easy to compare.

### Axes and units
- X-axis: Estimated delivery minutes saved (minutes).
- Y-axis: Operational intervention.

### Baseline and lie-factor rule
- Start the savings axis at zero.
- Use a consistent linear scale.
- Do not truncate the axis.
- Lie factor target: 1.0; bar lengths must be proportional to the estimated minutes saved.

### Colour rule
- Use dark blue (#0072B2) for all bars.
- Use orange (#E69F00) to highlight the recommended first operational priority, evening capacity.
- Avoid rainbow colours and red-green-only distinctions.

### Data table

| Operational intervention | Estimated minutes saved |
|---|---:|
| Delivery-radius reduction | 9,028.50 |
| Evening-peak capacity | 7,017.75 |
| Fruits & Vegetables picking | 2,960.51 |

**Interpretation:** Delivery-radius reduction has the largest estimated saving. However, evening capacity is the first recommended operational priority because the evening SLA failure is particularly severe.

**Caveat:** These are model-based estimates, not guaranteed savings. They require validation through controlled operational pilots and actual delivery data.

---

## Dashboard layout and interaction

### Layout
Use a tiled dashboard layout with three separate chart panels:
1. Worst delivery bottlenecks — top-left.
2. Category performance — top-right.
3. Estimated minutes saved — full-width bottom panel.

Keep chart titles, axes, units and data labels visible. Avoid floating charts that overlap or obscure other information.

### Suggested filters
- City: Mumbai / Bengaluru.
- Cluster: Andheri / Powai / Thane / Koramangala / HSR Layout / Whitefield.
- Time band: Morning / Lunch / Afternoon / Evening.
- Product category: Fruits & Vegetables / Dairy & Bread / Snacks & Beverages / Household / Personal Care.

Filters should update only the charts and values relevant to the selected data. The intervention savings chart should remain clearly labelled as model-based estimates.

### Dashboard-wide design rules
- Use clear titles and concise explanatory subtitles.
- Display percentages with two decimal places.
- Display estimated savings with two decimal places and the unit minutes.
- Show order counts alongside on-time percentages where relevant.
- Maintain consistent colours, fonts and axis formatting.
- Use zero baselines for all three bar charts.
- Do not imply that correlation or regression establishes causation.
- Display a visible note that the dataset is synthetic and covers four weeks.
