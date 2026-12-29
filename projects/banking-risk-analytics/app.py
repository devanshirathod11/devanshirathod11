"""Interactive dashboard for the synthetic Banking Risk Analytics project."""
from pathlib import Path
import pandas as pd
import streamlit as st
from src.metrics import portfolio_metrics
from src.generate_data import generate_loans

st.set_page_config(page_title="Banking Risk Analytics", page_icon="📊", layout="wide")
st.title("Banking Risk Analytics")
st.caption("Synthetic retail-loan portfolio monitoring | Educational demonstration only")

uploaded = st.sidebar.file_uploader("Upload a synthetic loan CSV", type=["csv"])
if uploaded:
    loans = pd.read_csv(uploaded)
else:
    local = Path("data/loans.csv")
    loans = pd.read_csv(local) if local.exists() else generate_loans(5000)

metrics = portfolio_metrics(loans)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Loan accounts", f"{metrics['account_count']:,}")
c2.metric("Outstanding exposure", f"₹{metrics['outstanding_exposure']:,.0f}")
c3.metric("30+ DPD rate", f"{metrics['dpd_30_plus_rate']:.1%}")
c4.metric("Synthetic default rate", f"{metrics['synthetic_default_rate']:.1%}")

st.subheader("Portfolio composition")
left, right = st.columns(2)
with left:
    st.bar_chart(loans["dpd_days"].clip(upper=180).value_counts().sort_index(), use_container_width=True)
    st.caption("Account count by days past due (capped at 180 for display).")
with right:
    score_band = pd.cut(loans["credit_score"], bins=[299,599,699,749,900],
                        labels=["Below 600","600–699","700–749","750+"])
    summary = loans.assign(credit_score_band=score_band).groupby("credit_score_band", observed=False)["default_flag"].mean()
    st.bar_chart(summary, use_container_width=True)
    st.caption("Synthetic default rate by credit-score band.")

st.subheader("Portfolio snapshot")
st.dataframe(loans.head(100), use_container_width=True, hide_index=True)
st.download_button("Download portfolio CSV", loans.to_csv(index=False).encode("utf-8"),
                   file_name="synthetic_loan_portfolio.csv", mime="text/csv")
st.warning("All records are fictional. Metrics and model outputs are not regulatory classifications, calibrated PD estimates, or lending recommendations.")
