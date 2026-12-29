# Banking Risk Analytics & Credit Risk Intelligence

An end-to-end financial-services analytics portfolio project demonstrating retail-loan portfolio monitoring, transparent risk segmentation, exposure analysis, and baseline credit-risk modelling.

> **Synthetic-data project.** All records are fictional. This is not a banking system, a regulated credit model, or a lending decision tool.

## Online dashboard: Credit Risk Compass

A companion dashboard is being developed in Lovable to present the portfolio analytics through an interactive web interface.

- **Lovable project:** [Credit Risk Compass](https://lovable.dev/projects/d4d663bd-8cfa-4fa4-8ca1-111855c62624)
- **Preview URL:** [Open preview](https://id-preview--d4d663bd-8cfa-4fa4-8ca1-111855c62624.lovable.app)
- **Build status:** Project scaffold created; interactive build is not yet confirmed complete.
- **Publication status:** Not publicly published.
- **Data status:** Planned demo dataset is synthetic and illustrative.

The online dashboard is intended to complement—not replace—the Python/Streamlit implementation in this repository. Its planned modules include executive overview, portfolio analytics, credit-risk segmentation, early-warning monitoring, collections prioritisation, expected-loss scenarios, customer-level exploration, and methodology.

## Business questions

- What is the portfolio's outstanding exposure and delinquency profile?
- How does current synthetic repayment status vary across transparent borrower risk tiers?
- Which origination vintages currently show higher delinquency?
- How sensitive is an expected-loss scenario to the LGD assumption?
- How can a baseline model support analysis without replacing human review?

## Implemented capabilities

- Reproducible synthetic retail-loan data generation.
- Data-quality checks and portfolio KPI calculations.
- Rule-based Low / Medium / High risk segmentation with explicit thresholds.
- Segment-level account, exposure, delinquency and synthetic-default summaries.
- Origination-quarter vintage summaries of the generated current status.
- Expected-loss scenario: heuristic PD proxy × user-selected LGD × outstanding balance.
- Baseline scikit-learn classifier and evaluation metrics.
- PostgreSQL-compatible schema and analysis queries.
- Streamlit dashboard, EDA notebook, pytest tests and GitHub Actions workflow.

## Technology

Python, pandas, NumPy, scikit-learn, SQL, PostgreSQL, pytest, Matplotlib, Streamlit, GitHub Actions. The companion web dashboard is being prototyped with Lovable.

## Project structure

```text
banking-risk-analytics/
├── app.py
├── data/
├── notebooks/01_portfolio_exploration.ipynb
├── reports/
├── sql/schema.sql
├── src/
│   ├── analytics.py
│   ├── data_quality.py
│   ├── eda.py
│   ├── generate_data.py
│   ├── metrics.py
│   └── train_model.py
└── tests/
```

## Run locally

Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.generate_data --rows 5000 --output data/loans.csv
python -m src.metrics --input data/loans.csv
pytest -q
python -m src.train_model --input data/loans.csv --output reports/model_metrics.json
python -m src.eda --input data/loans.csv --output-dir reports
streamlit run app.py
```

## KPI definitions

| KPI | Definition |
|---|---|
| Delinquency rate | Accounts with DPD > 0 / all accounts |
| 30+ DPD rate | Accounts with DPD ≥ 30 / all accounts |
| 90+ DPD rate | Accounts with DPD ≥ 90 / all accounts; educational proxy only |
| Outstanding exposure (EAD proxy) | Sum of outstanding balances |
| Synthetic default rate | Generated default outcomes / all accounts |
| Expected-loss proxy | Heuristic PD proxy × assumed LGD × outstanding balance |

## Risk segmentation

The dashboard assigns a transparent tier using illustrative thresholds:
- **High:** credit score < 600, or DTI ≥ 0.50, or payment utilisation ≥ 0.85.
- **Medium:** not High, and credit score < 680, or DTI ≥ 0.35, or utilisation ≥ 0.70.
- **Low:** none of the above conditions.

These are demonstration rules, not bank policy. The expected-loss scenario uses a deliberately heuristic PD proxy and a configurable fixed LGD assumption. Neither is trained, calibrated, validated, or suitable for pricing, provisioning, capital, collections, or approval decisions.

## Vintage interpretation

The vintage chart groups loans by origination quarter and compares their generated current DPD/default status. It is **not** a historical time series: the dataset does not contain monthly repayment snapshots, transition matrices, or roll-rate history.

## Modelling and governance limitations

The baseline classifier is trained on synthetic outcomes. Its metrics describe only this generated dataset. Production use would require representative and legally obtained data, feature and target governance, leakage review, independent validation, calibration, fairness testing, privacy and security controls, drift monitoring, and human oversight.

## Suggested portfolio walkthrough

1. Explain the business problem and the difference between portfolio monitoring and credit decisioning.
2. Show the data-quality and KPI pipeline.
3. Compare risk-segment exposure and delinquency.
4. Change the LGD slider and explain the expected-loss sensitivity.
5. Explain why vintage status is cross-sectional rather than historical.
6. Discuss model limitations and controls required before any real-world deployment.

## Author

**Devanshi Rathod**  
AI & Data Systems | Financial Analytics | Product Strategy
