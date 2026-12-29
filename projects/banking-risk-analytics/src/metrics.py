"""Portfolio monitoring metrics for the synthetic loan dataset."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import pandas as pd

REQUIRED = {"loan_id", "outstanding_balance", "dpd_days", "default_flag"}

def portfolio_metrics(df: pd.DataFrame) -> dict:
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df.empty:
        raise ValueError("Loan portfolio is empty")
    if df["loan_id"].duplicated().any():
        raise ValueError("loan_id must be unique")
    if (df["outstanding_balance"] < 0).any() or (df["dpd_days"] < 0).any():
        raise ValueError("Balances and DPD cannot be negative")
    n = len(df)
    defaulted = df["default_flag"].astype(int).eq(1)
    return {
        "account_count": int(n),
        "outstanding_exposure": round(float(df["outstanding_balance"].sum()), 2),
        "delinquency_rate": float(df["dpd_days"].gt(0).sum() / n),
        "dpd_30_plus_rate": float(df["dpd_days"].ge(30).sum() / n),
        "dpd_90_plus_rate_npl_proxy": float(df["dpd_days"].ge(90).sum() / n),
        "synthetic_default_rate": float(defaulted.sum() / n),
        "defaulted_exposure": round(float(df.loc[defaulted, "outstanding_balance"].sum()), 2),
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/loans.csv")
    args = parser.parse_args()
    result = portfolio_metrics(pd.read_csv(args.input))
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
