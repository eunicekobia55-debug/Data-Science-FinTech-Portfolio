# Fraud Detection

**Identifying potentially suspicious financial transactions**

**Status:** Planned — not yet completed.

## 1. Problem statement

Transaction datasets may contain rare suspicious events that are difficult to identify through simple rules.

## 2. Project objectives

- Explore transaction distributions and class imbalance.
- Prepare features without data leakage.
- Build a baseline classification model.
- Evaluate precision, recall, F1-score and PR-AUC.
- Discuss false positives, false negatives and human review.

## 3. Proposed methodology

EDA, Logistic Regression, Random Forest, class weighting, precision-recall analysis, anomaly detection (optional).

## 4. Repository structure

- `data/raw/`: original dataset (do not commit private or restricted data).
- `data/processed/`: cleaned data generated during the analysis.
- `notebooks/`: exploratory analysis, experiments and model development.
- `src/`: reusable Python code.
- `reports/figures/`: charts and visual outputs.
- `reports/`: final findings and limitations.

## 5. Expected deliverables

- [ ] Data quality report
- [ ] Baseline fraud classifier
- [ ] Precision-recall evaluation
- [ ] Limitations and review recommendations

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
