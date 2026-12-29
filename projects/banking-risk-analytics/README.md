# Banking Risk Analytics & Credit Risk Intelligence

An end-to-end financial-services analytics project demonstrating retail loan portfolio monitoring, credit-risk segmentation, early-warning indicators, and explainable baseline modelling.

> **Synthetic-data portfolio project.** All records are fictional and generated for learning. This is not a banking system, regulated credit model, or lending decision tool.

## Business context

A bank's risk and portfolio teams need more than a model score. They need to understand portfolio composition, monitor repayment behaviour, identify deteriorating segments, and communicate potential exposure in a transparent way.

This project builds an analytical workflow to answer:
1. What does the loan portfolio look like by product, geography, income band, and risk segment?
2. What proportion of accounts are delinquent or have reached 30+ / 90+ days past due?
3. Which borrower and loan attributes are associated with the synthetic default outcome?
4. How well does a baseline model identify higher-risk accounts?
5. What should be escalated for human review?

## Scope and deliverables

- Reproducible synthetic retail-loan data generation.
- Data-quality validation and a documented data dictionary.
- SQL schema and portfolio analysis queries.
- Exploratory analysis of portfolio composition and repayment outcomes.
- Baseline credit-risk classification with leakage-aware evaluation.
- Explainable risk segmentation and transparent reason codes.
- Dashboard-ready portfolio KPIs and model evaluation outputs.

## Technology

Python · pandas · NumPy · scikit-learn · SQL · PostgreSQL · pytest · Matplotlib · Streamlit · GitHub Actions

## Repository layout

```text
banking-risk-analytics/
├── README.md
├── requirements.txt
├── data/
│   └── README.md
├── notebooks/
│   └── 01_portfolio_exploration.ipynb
├── src/
│   ├── __init__.py
│   ├── generate_data.py
│   ├── metrics.py
│   └── train_model.py
├── sql/
│   └── schema.sql
├── tests/
│   └── test_metrics.py
└── reports/
    └── README.md
```

## Getting started

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python -m src.generate_data --rows 5000 --output data/loans.csv
python -m src.metrics --input data/loans.csv
pytest -q
python -m src.train_model --input data/loans.csv --output reports/model_metrics.json
```

## Portfolio KPIs

| KPI | Project definition |
|---|---|
| Delinquency rate | Accounts with positive days-past-due / all accounts |
| 30+ DPD rate | Accounts at least 30 days past due / all accounts |
| 90+ DPD rate | Accounts at least 90 days past due / all accounts; used as an NPL proxy only |
| Synthetic default rate | Accounts with generated default outcome / all accounts |
| Outstanding exposure | Sum of outstanding loan balances |
| Defaulted exposure | Outstanding balance of accounts with synthetic default outcome |
| Expected-loss proxy | PD × LGD × EAD under documented synthetic assumptions |
| ROC-AUC / PR-AUC | Baseline model discrimination metrics |
| Recall / precision | Default identification performance at a documented threshold |

Every reported rate should include its numerator, denominator, and observation window. The 90+ DPD metric is an educational proxy and must not be presented as a regulatory NPA/NPL classification.

## Data design

The generated records include fictional fields such as:
- Account identifiers and origination date
- Loan amount, outstanding balance, interest rate, and loan term
- Annual income and debt-to-income ratio
- Credit score and payment utilisation
- Months on book and days past due
- A synthetic default target

The data generator documents assumptions and distributions in code. No real customer or financial institution data is used.

## Modelling approach

The baseline uses a stratified train/test split and a scikit-learn classification pipeline. Preprocessing is fitted only on training data. Post-outcome information is excluded from model features.

Evaluation will include:
- Class distribution and baseline comparison
- Confusion matrix
- ROC-AUC and PR-AUC
- Precision, recall, and F1
- Threshold analysis
- Segment-level performance review

Scores are illustrative and are not validated probabilities of default. A production system would require representative data, governance, independent validation, privacy and security controls, fairness assessment, monitoring, and human oversight.

## Roadmap

- [x] Define financial-services use case and synthetic-data boundary
- [x] Establish project structure and KPI definitions
- [ ] Implement synthetic loan generation
- [ ] Add data-quality checks and portfolio metrics
- [ ] Add SQL schema and analysis queries
- [ ] Train and evaluate baseline model
- [ ] Add charts and dashboard-ready outputs
- [ ] Add automated CI checks

## Author

**Devanshi Rathod**  
AI & Data Systems | Financial Analytics | Product Strategy
