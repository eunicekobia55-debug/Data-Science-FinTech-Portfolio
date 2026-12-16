# Bank Customer Churn Prediction

**Predicting which customers may leave a bank**

**Status:** Planned — not yet completed.

## 1. Problem statement

Customer attrition can affect long-term relationships and revenue; early analysis can help identify patterns associated with churn.

## 2. Project objectives

- Explore customer attributes and churn distribution.
- Identify variables associated with customer attrition.
- Train and compare classification models.
- Evaluate recall, precision, F1-score and ROC-AUC.
- Translate findings into cautious customer-retention insights.

## 3. Proposed methodology

EDA, feature engineering, Logistic Regression, Decision Tree or Random Forest, model evaluation and interpretation.

## 4. Repository structure

- `data/raw/`: original dataset (do not commit private or restricted data).
- `data/processed/`: cleaned data generated during the analysis.
- `notebooks/`: exploratory analysis, experiments and model development.
- `src/`: reusable Python code.
- `reports/figures/`: charts and visual outputs.
- `reports/`: final findings and limitations.

## 5. Expected deliverables

- [ ] Churn analysis notebook
- [ ] Model comparison
- [ ] Feature-importance analysis
- [ ] Retention insight report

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
