"""Interactive dashboard for the synthetic Banking Risk Analytics project."""
from pathlib import Path
import pandas as pd
import streamlit as st
from src.metrics import portfolio_metrics
from src.generate_data import generate_loans
from src.analytics import assign_risk_segments, segment_summary, vintage_summary, expected_loss_proxy

st.set_page_config(page_title="Banking Risk Analytics", page_icon="📊", layout="wide")
st.title("Banking Risk Analytics & Credit Risk Intelligence")
st.caption("Synthetic retail-loan portfolio | Educational demonstration only")

uploaded = st.sidebar.file_uploader("Upload a synthetic loan CSV", type=["csv"])
loans = pd.read_csv(uploaded) if uploaded else (
    pd.read_csv("data/loans.csv") if Path("data/loans.csv").exists() else generate_loans(5000)
)
metrics = portfolio_metrics(loans)
loans = assign_risk_segments(loans)
k1, k2, k3, k4 = st.columns(4)
k1.metric("Loan accounts", f"{metrics['account_count']:,}")
k2.metric("Outstanding exposure", f"₹{metrics['outstanding_exposure']:,.0f}")
k3.metric("30+ DPD rate", f"{metrics['dpd_30_plus_rate']:.1%}")
k4.metric("Synthetic default rate", f"{metrics['synthetic_default_rate']:.1%}")

st.header("Portfolio risk segmentation")
seg = segment_summary(loans)
left, right = st.columns(2)
with left:
    st.bar_chart(seg.set_index("risk_segment")[["accounts"]])
    st.caption("Account distribution across transparent rule-based tiers.")
with right:
    st.bar_chart(seg.set_index("risk_segment")[["synthetic_default_rate", "dpd_30_plus_rate"]])
    st.caption("Observed synthetic outcomes by tier; not calibrated risk estimates.")
st.dataframe(seg, use_container_width=True, hide_index=True)

st.header("Exposure and expected-loss scenario")
lgd = st.sidebar.slider("Illustrative loss-given-default (LGD)", 0.10, 0.90, 0.45, 0.05)
loss = expected_loss_proxy(loans, lgd=lgd)
a, b, c = st.columns(3)
a.metric("Portfolio EAD", f"₹{loss['portfolio_ead']:,.0f}")
b.metric("Expected-loss proxy", f"₹{loss['expected_loss_proxy']:,.0f}")
c.metric("EAD-weighted PD proxy", f"{loss['weighted_average_pd_proxy']:.1%}")
st.caption(loss["methodology"])

st.header("Origination vintage view")
vintage = vintage_summary(loans)
st.line_chart(vintage.set_index("origination_quarter")[["dpd_30_plus_rate", "synthetic_default_rate"]])
st.dataframe(vintage, use_container_width=True, hide_index=True)
st.info("Vintage chart compares today's generated status across origination quarters. It is not a historical month-by-month roll-rate or cohort-performance series.")

st.header("Portfolio composition")
left, right = st.columns(2)
with left:
    st.bar_chart(loans["dpd_days"].clip(upper=180).value_counts().sort_index())
    st.caption("Account count by days past due (capped at 180).")
with right:
    score_band = pd.cut(loans["credit_score"], bins=[299, 599, 699, 749, 900],
                        labels=["Below 600", "600–699", "700–749", "750+"])
    rates = loans.assign(credit_score_band=score_band).groupby("credit_score_band", observed=False)["default_flag"].mean()
    st.bar_chart(rates)
    st.caption("Synthetic default rate by credit-score band.")

st.header("Loan-level review")
st.dataframe(loans.head(200), use_container_width=True, hide_index=True)
st.download_button("Download enriched portfolio CSV", loans.to_csv(index=False).encode("utf-8"),
                   file_name="synthetic_loan_portfolio_with_risk_segments.csv", mime="text/csv")
st.warning("All records are fictional. Risk tiers, PD and expected-loss figures are illustrative heuristics, not validated probabilities, regulatory classifications, lending recommendations, or production risk policy.")
