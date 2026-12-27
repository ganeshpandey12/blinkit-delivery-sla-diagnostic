# Blinkit 10-Minute Delivery SLA Diagnostic
## Mumbai and Bengaluru

## 1. Project Overview

This project analyses delivery performance against Blinkit's 10-minute delivery promise using a synthetic four-week dataset.

The analysis identifies delivery bottlenecks, tests differences in delivery performance, builds a regression model, estimates operational improvements and presents an AI-assisted insight workflow.

**Important:** This is a synthetic educational dataset. Results do not represent verified Blinkit production performance.

## 2. Business Question

Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## 3. Project Structure

- `generate_data.py` — Generates the synthetic dataset.
- `code/part_a.py` — Data cleaning and KPI analysis.
- `code/part_b.py` — Bottleneck analysis and statistical testing.
- `code/part_c.py` — Regression analysis and estimated improvements.
- `outputs/` — Generated analysis results and tables.
- `docs/` — Data dictionary, KPI tree, findings, chart specification and executive memo.
- `agent/` — Agent specification, grounding pack, baseline run, grounded run and verification log.

The generated `data/` folder is intentionally excluded from the public repository.

## 4. Requirements

- Python 3.9 or later
- pandas
- numpy
- scipy

Install dependencies:

`pip install pandas numpy scipy`

## 5. How to Run

Run commands from the project root directory.

`python3 generate_data.py`
`python3 code/part_a.py`
`python3 code/part_b.py`
`python3 code/part_c.py`

Run the scripts in this order because later analysis stages depend on earlier outputs.

## 6. Data Cleaning Rules

- Removes exact duplicate rows while retaining the first occurrence.
- Excludes invalid delivery-time and distance values from the analysis.
- Identifies blank delivery times.
- Identifies impossible delivery-time and distance values.
- Standardises cluster and category spellings.
- Uses the median of valid observations to replace missing delivery times and distances.
- Retains a cleaned analysis dataset of 8,734 rows.

The median values are calculated from valid observations before replacement.

## 7. Dataset Fingerprint

The original synthetic dataset contains:

- Rows: 9,060
- Sum of items: 37,016
- Sum of store IDs: 59,229

These values provide a basic fingerprint to help verify that the generated input dataset is unchanged.

## 8. Key Findings

- Cleaned orders: 8,734.
- Inclusive on-time delivery rate (10 minutes or less): 77.90%.
- Strict on-time delivery rate: 65.09%.
- Andheri Evening on-time rate: 8.26%.
- Koramangala Evening on-time rate: 30.58%.
- Whitefield Lunch on-time rate: 51.50%.

The recommended operational priorities are evening-peak rider capacity, delivery-radius reduction and Fruits & Vegetables picking efficiency.

## 9. Statistical and Modelling Notes

The project uses Welch's t-test and a multiple linear regression model.

The final regression model has an R-squared of 0.6790.

Correlation and regression coefficients indicate associations, not proof of causation. Estimated operational savings are model-based estimates and require real-world validation.

## 10. AI Assistant Disclosure

An AI-assisted insight workflow was developed using a supplied agent specification and grounding pack.

The baseline and grounded responses were compared. Claims were checked against project output files, and defects were recorded in the verification log.

The assistant is designed as a Level 2 co-pilot. It provides evidence-based recommendations but does not independently approve or execute operational changes.

## 11. Limitations

- The dataset is synthetic and covers only four weeks.
- Results cannot be treated as actual Blinkit operational performance.
- Overall city-level on-time rates are not available.
- Estimated savings are not guaranteed.
- Human review is required before operational decisions.

## 12. Repository Data Policy

The generated `data/` folder is excluded from the public repository. Users can regenerate the synthetic dataset by running `generate_data.py`.


## Dataset Fingerprint

The generated raw dataset is checked using these values:

| Check | Expected value |
|---|---:|
| Raw row count | 9,060 |
| Sum of `items` | 37,016 |
| Sum of `store_id` | 59,229 |

These values help verify that the generated synthetic dataset matches the expected project dataset.
