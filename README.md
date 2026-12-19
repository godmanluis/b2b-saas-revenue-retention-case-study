# B2B SaaS Revenue & Net Dollar Retention (NDR) Case Study

An end-to-end Analytics Engineering & Business Intelligence case study modeling **Monthly Recurring Revenue (MRR)**, **Expansion MRR**, **Logo Churn**, and **Net Dollar Retention (NDR)** for a B2B SaaS company.

## Business Problem

Executive leadership needed visibility into whether revenue growth was driven by sustainable customer expansion or masked by high logo churn—a critical distinction for SaaS valuation and unit economics.

## Architecture & Tech Stack

- **Data Generation (`Python`):** Reproducible star-schema dataset (`dim_customers` + `fact_subscriptions`) simulating 200 accounts across 24 months with realistic upgrade and churn probabilities.
- **Transformation & Cohort Modeling (`SQL`):** Window functions (`LAG`, `DATE_TRUNC`) to decompose MRR into New, Expansion, and Churned components without expensive self-joins.
- **BI Semantic Layer (`Power BI / DAX`):** Time-intelligence measures (`DATEADD`, `CALCULATE`, `SUMX`) powering executive KPI cards, cohort retention heatmaps, and regional breakdown visuals.

## Quickstart

1. Run `python generate_saas_data.py` to generate CSV tables in `/data`.
2. Load `/data` into PostgreSQL, Snowflake, or BigQuery and execute `sql/revenue_retention.sql`.
3. Connect Power BI Desktop to the tables and paste `powerbi/dax_measures.dax` into your measures table.
