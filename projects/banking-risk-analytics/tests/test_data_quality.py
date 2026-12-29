import pandas as pd
from src.data_quality import validate_loans
from src.generate_data import generate_loans

def test_generated_dataset_passes_quality_checks():
    assert validate_loans(generate_loans(250, seed=7)) == []

def test_quality_check_flags_duplicate_ids():
    df = generate_loans(150)
    df.loc[1, "loan_id"] = df.loc[0, "loan_id"]
    assert any("unique" in issue for issue in validate_loans(df))

def test_quality_check_flags_invalid_default_target():
    df = generate_loans(150)
    df.loc[0, "default_flag"] = 2
    assert any("0 or 1" in issue for issue in validate_loans(df))
