-- PostgreSQL-compatible schema for fictional portfolio data.
CREATE TABLE IF NOT EXISTS loan_accounts (
    loan_id VARCHAR(20) PRIMARY KEY,
    origination_date DATE NOT NULL,
    loan_amount NUMERIC(14,2) NOT NULL CHECK (loan_amount >= 0),
    outstanding_balance NUMERIC(14,2) NOT NULL CHECK (outstanding_balance >= 0),
    annual_income NUMERIC(14,2) NOT NULL CHECK (annual_income > 0),
    interest_rate NUMERIC(5,2) NOT NULL CHECK (interest_rate >= 0),
    loan_term_months INTEGER NOT NULL CHECK (loan_term_months > 0),
    debt_to_income NUMERIC(6,4) NOT NULL CHECK (debt_to_income BETWEEN 0 AND 1),
    credit_score INTEGER NOT NULL CHECK (credit_score BETWEEN 300 AND 900),
    months_on_book INTEGER NOT NULL CHECK (months_on_book >= 0),
    dpd_days INTEGER NOT NULL CHECK (dpd_days >= 0),
    payment_utilization NUMERIC(6,4) NOT NULL CHECK (payment_utilization BETWEEN 0 AND 1),
    default_flag SMALLINT NOT NULL CHECK (default_flag IN (0, 1))
);

-- Portfolio-level delinquency snapshot.
SELECT
    COUNT(*) AS account_count,
    SUM(outstanding_balance) AS outstanding_exposure,
    AVG(CASE WHEN dpd_days > 0 THEN 1.0 ELSE 0.0 END) AS delinquency_rate,
    AVG(CASE WHEN dpd_days >= 30 THEN 1.0 ELSE 0.0 END) AS dpd_30_plus_rate,
    AVG(CASE WHEN dpd_days >= 90 THEN 1.0 ELSE 0.0 END) AS dpd_90_plus_rate_proxy,
    AVG(default_flag::numeric) AS synthetic_default_rate
FROM loan_accounts;

-- Risk segmentation by credit score band.
SELECT
    CASE
        WHEN credit_score < 600 THEN 'Below 600'
        WHEN credit_score < 700 THEN '600-699'
        WHEN credit_score < 750 THEN '700-749'
        ELSE '750+'
    END AS credit_score_band,
    COUNT(*) AS accounts,
    AVG(default_flag::numeric) AS synthetic_default_rate,
    SUM(outstanding_balance) AS outstanding_exposure
FROM loan_accounts
GROUP BY 1
ORDER BY 1;
