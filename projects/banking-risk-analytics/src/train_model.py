"""Train an illustrative, leakage-aware default classifier."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (roc_auc_score, average_precision_score,
    precision_score, recall_score, f1_score, confusion_matrix)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["loan_amount", "annual_income", "interest_rate",
    "loan_term_months", "debt_to_income", "credit_score",
    "months_on_book", "payment_utilization"]
TARGET = "default_flag"

def train_and_evaluate(df: pd.DataFrame) -> dict:
    required = set(FEATURES + [TARGET])
    if required - set(df.columns):
        raise ValueError(f"Missing columns: {sorted(required-set(df.columns))}")
    if df[TARGET].nunique() < 2:
        raise ValueError("Target must contain both classes")
    x_train, x_test, y_train, y_test = train_test_split(
        df[FEATURES], df[TARGET].astype(int), test_size=.25,
        random_state=42, stratify=df[TARGET])
    pipeline = Pipeline([
        ("impute", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
        ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))
    ])
    pipeline.fit(x_train, y_train)
    probabilities = pipeline.predict_proba(x_test)[:, 1]
    predictions = (probabilities >= .5).astype(int)
    return {
        "model": "class_weighted_logistic_regression",
        "test_rows": int(len(y_test)),
        "threshold": .5,
        "roc_auc": float(roc_auc_score(y_test, probabilities)),
        "pr_auc": float(average_precision_score(y_test, probabilities)),
        "precision": float(precision_score(y_test, predictions, zero_division=0)),
        "recall": float(recall_score(y_test, predictions, zero_division=0)),
        "f1": float(f1_score(y_test, predictions, zero_division=0)),
        "confusion_matrix_tn_fp_fn_tp": confusion_matrix(y_test, predictions, labels=[0,1]).ravel().tolist(),
        "disclaimer": "Synthetic educational benchmark only; not a calibrated PD or lending decision model."
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/loans.csv")
    parser.add_argument("--output", default="reports/model_metrics.json")
    args = parser.parse_args()
    result = train_and_evaluate(pd.read_csv(args.input))
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
