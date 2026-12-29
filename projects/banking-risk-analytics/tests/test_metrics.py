import pandas as pd
import pytest
from src.metrics import portfolio_metrics

def sample():
    return pd.DataFrame({
        "loan_id": ["A", "B", "C", "D"],
        "outstanding_balance": [100.0, 200.0, 300.0, 400.0],
        "dpd_days": [0, 10, 35, 95],
        "default_flag": [0, 0, 1, 1],
    })

def test_portfolio_metrics_calculates_expected_rates():
    result = portfolio_metrics(sample())
    assert result["account_count"] == 4
    assert result["outstanding_exposure"] == 1000.0
    assert result["delinquency_rate"] == .75
    assert result["dpd_30_plus_rate"] == .5
    assert result["dpd_90_plus_rate_npl_proxy"] == .25
    assert result["synthetic_default_rate"] == .5
    assert result["defaulted_exposure"] == 700.0

def test_duplicate_loan_ids_are_rejected():
    df = sample()
    df.loc[1, "loan_id"] = "A"
    with pytest.raises(ValueError, match="unique"):
        portfolio_metrics(df)

def test_negative_balance_is_rejected():
    df = sample()
    df.loc[0, "outstanding_balance"] = -1
    with pytest.raises(ValueError, match="negative"):
        portfolio_metrics(df)
