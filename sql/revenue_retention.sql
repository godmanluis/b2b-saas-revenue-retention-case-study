-- ============================================================================
-- B2B SaaS Revenue & Net Dollar Retention (NDR) Analysis
-- Compatible with PostgreSQL, Snowflake, and BigQuery
-- ============================================================================

-- 1. Monthly Recurring Revenue (MRR), Expansion, Contraction & Churn Movement
WITH monthly_account_mrr AS (
    SELECT
        customer_id,
        DATE_TRUNC('month', billing_month)::DATE AS month_start,
        SUM(mrr_usd) AS current_mrr,
        LAG(SUM(mrr_usd)) OVER (
            PARTITION BY customer_id
            ORDER BY DATE_TRUNC('month', billing_month)
        ) AS previous_mrr
    FROM fact_subscriptions
    GROUP BY customer_id, DATE_TRUNC('month', billing_month)
)
SELECT
    month_start,
    SUM(current_mrr) AS total_mrr,
    SUM(CASE WHEN previous_mrr IS NULL THEN current_mrr ELSE 0 END) AS new_mrr,
    SUM(CASE WHEN current_mrr > previous_mrr THEN current_mrr - previous_mrr ELSE 0 END) AS expansion_mrr,
    SUM(CASE WHEN current_mrr = 0 AND previous_mrr > 0 THEN previous_mrr ELSE 0 END) AS churned_mrr,
    ROUND(
        100.0 * SUM(CASE WHEN previous_mrr > 0 THEN current_mrr ELSE 0 END)
        / NULLIF(SUM(previous_mrr), 0),
        2
    ) AS net_dollar_retention_pct
FROM monthly_account_mrr
GROUP BY month_start
ORDER BY month_start;

-- 2. Customer Logo Retention by Acquisition Cohort
WITH cohorts AS (
    SELECT
        customer_id,
        DATE_TRUNC('month', signup_date)::DATE AS cohort_month
    FROM dim_customers
),
activity AS (
    SELECT
        s.customer_id,
        c.cohort_month,
        DATE_TRUNC('month', s.billing_month)::DATE AS activity_month,
        (EXTRACT(YEAR FROM s.billing_month) - EXTRACT(YEAR FROM c.cohort_month)) * 12
        + (EXTRACT(MONTH FROM s.billing_month) - EXTRACT(MONTH FROM c.cohort_month)) AS months_since_signup
    FROM fact_subscriptions s
    JOIN cohorts c ON s.customer_id = c.customer_id
    WHERE s.mrr_usd > 0
)
SELECT
    cohort_month,
    months_since_signup,
    COUNT(DISTINCT customer_id) AS active_accounts
FROM activity
GROUP BY cohort_month, months_since_signup
ORDER BY cohort_month, months_since_signup;
