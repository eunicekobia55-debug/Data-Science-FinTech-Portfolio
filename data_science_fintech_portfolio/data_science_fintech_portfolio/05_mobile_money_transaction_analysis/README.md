# Mobile Money Transaction Analysis

**Exploring transaction activity and usage patterns**

**Status:** Planned — not yet completed.

## 1. Problem statement

Mobile money providers need to understand transaction activity, service usage and unusual patterns.

## 2. Project objectives

- Analyze transaction amounts, types and timestamps.
- Measure transaction frequency and value by period.
- Compare usage across transaction types and customer groups where data permits.
- Identify unusual patterns for further investigation.
- Build a concise dashboard of key indicators.

## 3. Proposed methodology

Python, Pandas, SQL, time-series aggregation, descriptive statistics, Power BI or Matplotlib.

## 4. Repository structure

- `data/raw/`: original dataset (do not commit private or restricted data).
- `data/processed/`: cleaned data generated during the analysis.
- `notebooks/`: exploratory analysis, experiments and model development.
- `src/`: reusable Python code.
- `reports/figures/`: charts and visual outputs.
- `reports/`: final findings and limitations.

## 5. Expected deliverables

- [ ] Transaction KPI analysis
- [ ] SQL queries
- [ ] Usage trend charts
- [ ] Dashboard

## 6. Dataset

Dataset: **To be selected**.

Before using a dataset, record its name, source URL, license, date accessed and any known limitations. Prefer public, appropriately licensed or synthetic data. Do not use real personal banking information.

## 7. How to run

From this project folder, install the portfolio requirements:

```bash
pip install -r ../requirements.txt
python src/main.py
```

## 8. Responsible use and limitations

This project is educational. A predictive model is not a substitute for human review or institutional policy. Check data quality, bias, leakage, privacy and model limitations before drawing conclusions.

## 9. Results

No results are reported yet. Add verified metrics, charts and conclusions only after completing the analysis.
