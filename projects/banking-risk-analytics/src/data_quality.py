"""Data quality checks for synthetic loan portfolio records."""
import pandas as pd

REQUIRED_COLUMNS = [
    "loan_id", "origination_date", "loan_amount", "outstanding_balance",
    "annual_income", "interest_rate", "loan_term_months", "debt_to_income",
    "credit_score", "months_on_book", "dpd_days", "payment_utilization", "default_flag"
]

def validate_loans(df: pd.DataFrame) -> list[str]:
    errors = []
    missing = sorted(set(REQUIRED_COLUMNS) - set(df.columns))
    if missing:
        return [f"Missing required columns: {missing}"]
    if df.empty:
        errors.append("Dataset is empty")
    if df["loan_id"].isna().any() or df["loan_id"].duplicated().any():
        errors.append("loan_id must be populated and unique")
    for col in ["loan_amount", "outstanding_balance", "annual_income", "interest_rate"]:
        if df[col].isna().any() or (df[col] < 0).any():
            errors.append(f"{col} must be non-null and non-negative")
    if (df["annual_income"] <= 0).any():
        errors.append("annual_income must be greater than zero")
    if not df["debt_to_income"].between(0, 1).all():
        errors.append("debt_to_income must be between 0 and 1")
    if not df["payment_utilization"].between(0, 1).all():
        errors.append("payment_utilization must be between 0 and 1")
    if not df["credit_score"].between(300, 900).all():
        errors.append("credit_score must be between 300 and 900")
    if (df["dpd_days"] < 0).any():
        errors.append("dpd_days cannot be negative")
    if not df["default_flag"].isin([0, 1]).all():
        errors.append("default_flag must contain only 0 or 1")
    return errors
