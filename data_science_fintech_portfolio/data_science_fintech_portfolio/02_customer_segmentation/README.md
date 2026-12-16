# Customer Segmentation

**Discovering customer groups from financial behaviour**

**Status:** Planned — not yet completed.

## 1. Problem statement

Financial institutions need to understand different customer profiles to design relevant services.

## 2. Project objectives

- Explore customer demographics and financial behaviour.
- Scale numerical variables and prepare features.
- Apply K-Means clustering.
- Use the elbow method and silhouette score to assess clustering.
- Describe each segment without making unsupported claims.

## 3. Proposed methodology

EDA, feature scaling, K-Means, elbow method, silhouette score, PCA for visualization.

## 4. Repository structure

- `data/raw/`: original dataset (do not commit private or restricted data).
- `data/processed/`: cleaned data generated during the analysis.
- `notebooks/`: exploratory analysis, experiments and model development.
- `src/`: reusable Python code.
- `reports/figures/`: charts and visual outputs.
- `reports/`: final findings and limitations.

## 5. Expected deliverables

- [ ] Customer profile analysis
- [ ] Cluster visualizations
- [ ] Segment descriptions
- [ ] Business recommendations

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
