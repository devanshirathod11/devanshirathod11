"""Generate a fictional retail-loan portfolio for analytics practice."""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

def generate_loans(rows: int = 5000, seed: int = 42) -> pd.DataFrame:
    if rows < 100:
        raise ValueError("rows must be at least 100")
    rng = np.random.default_rng(seed)
    income = np.clip(rng.lognormal(12.5, 0.48, rows), 180_000, 5_000_000)
    amount = np.clip(income * rng.uniform(0.15, 2.2, rows), 30_000, 2_500_000)
    term = rng.choice([12, 24, 36, 48, 60], rows, p=[.08, .16, .34, .22, .20])
    score = np.clip(rng.normal(690, 65, rows), 400, 850).round().astype(int)
    dti = np.clip(rng.beta(2.2, 5.0, rows) * .85, .02, .85)
    utilisation = np.clip(rng.beta(2.0, 3.5, rows), .01, .99)
    months = rng.integers(1, 61, rows)
    # Synthetic risk relationship; no real-world calibration is implied.
    logit = (-3.1 + 2.8*dti + 1.7*utilisation - .008*(score-650)
             + .012*np.maximum(months-24, 0) + .35*(term >= 48))
    probability = 1 / (1 + np.exp(-logit))
    default = rng.binomial(1, probability)
    loan_amount = amount.round(2)
    balance = (loan_amount * rng.uniform(.15, .98, rows)).round(2)
    dpd = np.where(default == 1, rng.integers(30, 181, rows),
                   rng.choice([0, 0, 0, 0, 5, 12, 35], rows))
    return pd.DataFrame({
        "loan_id": [f"LN{i:07d}" for i in range(1, rows+1)],
        "origination_date": pd.Timestamp("2021-01-01") + pd.to_timedelta(rng.integers(0, 1800, rows), unit="D"),
        "loan_amount": loan_amount,
        "outstanding_balance": balance,
        "annual_income": income.round(2),
        "interest_rate": rng.uniform(7.5, 19.5, rows).round(2),
        "loan_term_months": term,
        "debt_to_income": dti.round(4),
        "credit_score": score,
        "months_on_book": months,
        "dpd_days": dpd.astype(int),
        "payment_utilization": utilisation.round(4),
        "default_flag": default.astype(int),
    })

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", default="data/loans.csv")
    args = parser.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    df = generate_loans(args.rows, args.seed)
    df.to_csv(output, index=False)
    print(f"Generated {len(df):,} synthetic loans -> {output}")

if __name__ == "__main__":
    main()
