# Credit Risk Prediction

**Predicting the likelihood of loan default**

**Status:** Planned — not yet completed.

## 1. Problem statement

Lenders need to assess repayment risk consistently while avoiding decisions based on unsupported assumptions.

## 2. Project objectives

- Explore borrower and loan characteristics.
- Clean and prepare a tabular credit dataset.
- Build and compare baseline classification models.
- Evaluate precision, recall, F1-score, ROC-AUC and the confusion matrix.
- Explain model limitations and the importance of fairness.

## 3. Proposed methodology

Exploratory Data Analysis, missing-value handling, categorical encoding, train/test split, Logistic Regression, Decision Tree or Random Forest.

## 4. Repository structure

- `data/raw/`: original dataset (do not commit private or restricted data).
- `data/processed/`: cleaned data generated during the analysis.
- `notebooks/`: exploratory analysis, experiments and model development.
- `src/`: reusable Python code.
- `reports/figures/`: charts and visual outputs.
- `reports/`: final findings and limitations.

## 5. Expected deliverables

- [ ] Exploratory analysis notebook
- [ ] Model comparison
- [ ] Evaluation plots
- [ ] Short risk-analysis report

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
