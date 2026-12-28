# Blinkit 10-Minute Delivery SLA Diagnostic

**A delivery performance analysis of Mumbai and Bengaluru**

## Project Overview

This project evaluates delivery performance against Blinkit's 10-minute delivery promise using a synthetic four-week dataset.

It combines data cleaning, operational KPI analysis, statistical hypothesis testing, regression modelling and an AI-assisted insight workflow to identify delivery bottlenecks and prioritise potential improvements.

> **Data disclaimer:** This is a synthetic educational project. The findings and estimates do not represent verified Blinkit production data or actual operational performance.

## Business Question

> Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Executive Summary

The analysis identifies evening delivery performance as the most significant weakness in the synthetic dataset.

| Performance indicator | Result |
|:--|--:|
| Original dataset | 9,060 rows |
| Cleaned analysis dataset | 8,734 rows |
| Inclusive on-time rate (10 minutes or less) | 77.90% |
| Strict on-time rate (under 10 minutes) | 65.09% |
| Andheri – Evening (472 orders) | 8.26% |
| Koramangala – Evening (484 orders) | 30.58% |
| Whitefield – Lunch (367 orders) | 51.50% |
| Final regression model R-squared | 0.6790 |

### Estimated Improvement Potential

The model estimates the following potential delivery-time savings across the four-week dataset:

| Priority improvement | Estimated minutes saved |
|:--|--:|
| Reduce delivery radius | 9,028.50 |
| Improve evening-peak rider capacity | 7,017.75 |
| Improve Fruits & Vegetables picking efficiency | 2,960.51 |

These are model-based estimates, not guaranteed savings. The recommended implementation sequence is: (1) improve evening-peak rider capacity, (2) reduce delivery radius and (3) improve Fruits & Vegetables picking efficiency. Evening capacity comes first because of the severity of evening SLA failures.

## Analytical Workflow

| Component | Description |
|:--|:--|
| Part A – Data and KPIs | Data quality checks, cleaning and KPI calculations |
| Part B – Bottleneck analysis | Performance segmentation and Welch's t-tests |
| Part C – Predictive analysis | Multiple linear regression, improvement estimates and residual analysis |
| Part D – AI-assisted insights | Agent specification, grounding, response verification, chart specification and executive memo |

## Project Structure

```text
Blinkit_Delivery_SLA_Project/
├── agent/          # Agent specification, grounding and verification
├── code/           # Part A, B and C analysis scripts
├── data/           # Generated dataset (excluded from Git)
├── docs/           # Data dictionary, KPI tree, findings and reports
├── notebooks/      # Project notebooks
├── outputs/        # Analysis results and generated tables
├── reports/        # Supporting project reports
├── generate_data.py
├── helpers.py
├── README.md
└── .gitignore
```

## Requirements

- Python 3.9 or later
- pandas
- NumPy
- SciPy

Install the required libraries:

```bash
pip install pandas numpy scipy
```

## Reproducing the Analysis

Run these commands from the project root directory, in the order shown:

```bash
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The data-generation script creates the synthetic input dataset. Parts A, B and C then perform the analysis sequentially and generate their respective outputs.

The generated `data/` directory is excluded from Git. Regenerate it locally before running the analysis.

## Data Quality and Cleaning

The cleaning workflow includes:

- Removing exact duplicate records while retaining the first occurrence.
- Identifying blank and impossible delivery-time values.
- Identifying impossible delivery-distance values.
- Standardising inconsistent cluster and product-category spellings.
- Calculating median replacement values from valid observations before replacing missing or invalid values.
- Producing a cleaned analysis dataset of 8,734 rows.

The cleaning process removes duplicate records and handles invalid or missing values according to the project's analysis rules.

## Dataset Fingerprint

The original generated dataset has the following fingerprint:

| Check | Value |
|:--|--:|
| Original rows | 9,060 |
| Sum of items | 37,016 |
| Sum of store IDs | 59,229 |

These values provide a basic reproducibility check for the generated input dataset.

## Statistical and Modelling Approach

- **KPI analysis:** Measures delivery performance across locations, time bands and product categories.
- **Welch's t-test:** Tests selected differences in mean delivery times without assuming equal group variances.
- **Multiple linear regression:** Examines associations between delivery time and selected operational predictors.
- **Residual analysis:** Highlights clusters where actual delivery times differ from model predictions.
- **Improvement sizing:** Estimates potential minutes saved using the final model's coefficients.

The final regression model has an R-squared of **0.6790**. Correlations and regression coefficients indicate associations, not proof of causation.

## AI-Assisted Insight Workflow

Part D develops a grounded delivery SLA insight assistant using an agent specification and a project-specific grounding pack.

The workflow includes:

- A baseline response without project grounding.
- A grounded response using approved project findings.
- Verification of factual claims against output files.
- Documentation of response defects and limitations.
- A three-chart dashboard specification and an executive memo.

The assistant follows a **Level 2 – Co-pilot** autonomy model. It supports human decision-making but does not independently approve or execute operational changes. No external tools are used by the specified assistant.

## Limitations

- The dataset is synthetic and covers only four weeks.
- Findings cannot be interpreted as actual Blinkit performance.
- Segment-level results may not represent broader operational conditions.
- Model-based improvement estimates require validation using real operational data.
- Human review is required before implementing operational changes.

## Repository Data Policy

The generated `data/` directory is excluded from the public Git repository to avoid committing generated input data. Run `generate_data.py` to recreate the dataset locally.

All reported findings, analysis outputs and project documentation are intended for educational and analytical demonstration.
