"""Create exploratory portfolio charts from generated loan data."""
from pathlib import Path
import argparse
import matplotlib.pyplot as plt
import pandas as pd

def create_charts(df: pd.DataFrame, output_dir: str = "reports") -> list[str]:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    fig, ax = plt.subplots(figsize=(8, 5))
    df["dpd_bucket"] = pd.cut(df["dpd_days"], bins=[-1, 0, 29, 59, 89, float("inf")],
                              labels=["Current", "1–29", "30–59", "60–89", "90+"])
    df["dpd_bucket"].value_counts().reindex(["Current", "1–29", "30–59", "60–89", "90+"]).plot(kind="bar", ax=ax)
    ax.set(title="Loan accounts by days-past-due bucket", xlabel="DPD bucket", ylabel="Number of accounts")
    fig.tight_layout()
    p = out / "dpd_distribution.png"
    fig.savefig(p, dpi=150)
    plt.close(fig)
    paths.append(str(p))

    fig, ax = plt.subplots(figsize=(8, 5))
    bands = pd.cut(df["credit_score"], bins=[299, 599, 699, 749, 900],
                   labels=["Below 600", "600–699", "700–749", "750+"])
    (df.assign(score_band=bands).groupby("score_band", observed=False)["default_flag"].mean()
       .plot(kind="bar", ax=ax))
    ax.set(title="Synthetic default rate by credit-score band", xlabel="Credit-score band", ylabel="Synthetic default rate")
    fig.tight_layout()
    p = out / "default_rate_by_score.png"
    fig.savefig(p, dpi=150)
    plt.close(fig)
    paths.append(str(p))
    return paths

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/loans.csv")
    parser.add_argument("--output-dir", default="reports")
    args = parser.parse_args()
    print("\n".join(create_charts(pd.read_csv(args.input), args.output_dir)))

if __name__ == "__main__":
    main()
