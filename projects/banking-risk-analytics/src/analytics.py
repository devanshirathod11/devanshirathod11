"""Transparent portfolio segmentation and exposure analytics.

All thresholds and loss assumptions are illustrative, not calibrated banking policy.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def assign_risk_segments(df: pd.DataFrame) -> pd.DataFrame:
    required = {"credit_score", "debt_to_income", "payment_utilization"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    out = df.copy()
    # Transparent rule-based tiers; thresholds are illustrative.
    high = (out["credit_score"] < 600) | (out["debt_to_income"] >= 0.50) | (out["payment_utilization"] >= 0.85)
    medium = (out["credit_score"] < 680) | (out["debt_to_income"] >= 0.35) | (out["payment_utilization"] >= 0.70)
    out["risk_segment"] = np.select([high, medium], ["High", "Medium"], default="Low")
    return out


def segment_summary(df: pd.DataFrame) -> pd.DataFrame:
    required = {"risk_segment", "outstanding_balance", "dpd_days", "default_flag"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    summary = df.groupby("risk_segment", observed=True).agg(
        accounts=("loan_id", "count"),
        exposure=("outstanding_balance", "sum"),
        delinquent_accounts=("dpd_days", lambda s: int(s.gt(0).sum())),
        dpd_30_plus_accounts=("dpd_days", lambda s: int(s.ge(30).sum())),
        synthetic_defaults=("default_flag", "sum"),
    ).reset_index()
    summary["synthetic_default_rate"] = summary["synthetic_defaults"] / summary["accounts"]
    summary["dpd_30_plus_rate"] = summary["dpd_30_plus_accounts"] / summary["accounts"]
    return summary


def vintage_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Summarise current observed status by origination quarter (not historical snapshots)."""
    required = {"origination_date", "loan_id", "outstanding_balance", "dpd_days", "default_flag"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    out = df.copy()
    out["origination_quarter"] = pd.to_datetime(out["origination_date"]).dt.to_period("Q").astype(str)
    result = out.groupby("origination_quarter").agg(
        accounts=("loan_id", "count"),
        outstanding_exposure=("outstanding_balance", "sum"),
        dpd_30_plus_rate=("dpd_days", lambda s: float(s.ge(30).mean())),
        synthetic_default_rate=("default_flag", "mean"),
    ).reset_index()
    return result


def expected_loss_proxy(df: pd.DataFrame, lgd: float = 0.45) -> dict:
    """Compute an assumption-based EL proxy using transparent rule PD scores and EAD."""
    if not 0 <= lgd <= 1:
        raise ValueError("lgd must be between 0 and 1")
    required = {"credit_score", "debt_to_income", "payment_utilization", "outstanding_balance"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    # Heuristic PD proxy, deliberately not a trained or calibrated probability.
    raw = (0.08 + 0.22 * (df["debt_to_income"] >= 0.50)
           + 0.18 * (df["payment_utilization"] >= 0.85)
           + 0.20 * (df["credit_score"] < 600))
    pd_proxy = raw.clip(0.01, 0.85)
    ead = df["outstanding_balance"].astype(float)
    expected_loss = pd_proxy * lgd * ead
    return {
        "lgd_assumption": float(lgd),
        "portfolio_ead": round(float(ead.sum()), 2),
        "expected_loss_proxy": round(float(expected_loss.sum()), 2),
        "weighted_average_pd_proxy": float(np.average(pd_proxy, weights=ead)) if ead.sum() else 0.0,
        "methodology": "Heuristic PD proxy × fixed LGD assumption × outstanding balance; not calibrated.",
    }
