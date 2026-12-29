import pandas as pd
import pytest
from src.analytics import assign_risk_segments, segment_summary, vintage_summary, expected_loss_proxy


def sample():
    return pd.DataFrame({
        "loan_id": ["A", "B", "C"],
        "credit_score": [750, 650, 550],
        "debt_to_income": [0.2, 0.4, 0.6],
        "payment_utilization": [0.3, 0.75, 0.9],
        "outstanding_balance": [1000.0, 2000.0, 3000.0],
        "dpd_days": [0, 35, 95],
        "default_flag": [0, 0, 1],
        "origination_date": ["2024-01-10", "2024-05-01", "2024-05-15"],
    })


def test_risk_segments_are_transparent_and_ordered():
    result = assign_risk_segments(sample())
    assert result["risk_segment"].tolist() == ["Low", "Medium", "High"]


def test_segment_summary_has_expected_exposure():
    result = segment_summary(assign_risk_segments(sample())).set_index("risk_segment")
    assert result.loc["High", "exposure"] == 3000
    assert result.loc["Medium", "dpd_30_plus_rate"] == 1


def test_vintage_summary_groups_by_quarter():
    result = vintage_summary(sample())
    assert result["accounts"].sum() == 3
    assert len(result) == 2


def test_expected_loss_proxy_respects_lgd():
    result = expected_loss_proxy(sample(), lgd=0.5)
    assert result["portfolio_ead"] == 6000
    assert result["expected_loss_proxy"] > 0


def test_expected_loss_rejects_invalid_lgd():
    with pytest.raises(ValueError):
        expected_loss_proxy(sample(), lgd=1.2)
