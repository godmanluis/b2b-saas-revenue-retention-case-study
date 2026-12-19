# B2B SaaS Revenue & Net Dollar Retention (NDR) Case Study

An end-to-end Analytics Engineering & Business Intelligence case study modeling **Monthly Recurring Revenue (MRR)**, **Expansion MRR**, **Logo Churn**, and **Net Dollar Retention (NDR)** for a B2B SaaS company.

## Business Problem

Executive leadership needed visibility into whether revenue growth was driven by sustainable customer expansion or masked by high logo churn—a critical distinction for SaaS valuation and unit economics.

## Architecture & Tech Stack

- **Data Generation (`Python`):** Reproducible star-schema dataset (`dim_customers` + `fact_subscriptions`) simulating 200 accounts across 24 months with realistic upgrade and churn probabilities.
- **Transformation & Cohort Modeling (`SQL`):** Window functions (`LAG`, `DATE_TRUNC`) to decompose MRR into New, Expansion, and Churned components without expensive self-joins.
- **BI Semantic Layer (`Power BI / DAX`):** Time-intelligence measures (`DATEADD`, `CALCULATE`, `SUMX`) powering executive KPI cards, cohort retention heatmaps, and regional breakdown visuals.
- **Executive Dashboard (`HTML / JavaScript`):** Interactive 16:9 dashboard with region, plan, and year filters, MRR and retention KPIs, revenue mix, and a cohort heatmap.

## Quickstart

1. Run `python generate_saas_data.py` to generate the CSV tables and `data/dashboard_data.json`.
2. Load `/data` into PostgreSQL, Snowflake, or BigQuery and execute `sql/revenue_retention.sql`.
3. Connect Power BI Desktop to the tables and paste `powerbi/dax_measures.dax` into your measures table.
4. Run `python -m http.server 8000`, then open `http://localhost:8000/dashboard.html` to explore the interactive executive dashboard.

## Executive Dashboard

The browser dashboard is designed on a 1280 × 720 canvas. Its slicers filter the KPI cards, monthly revenue trend, regional comparison, cohort retention matrix, and account movement table. The dashboard data JSON is regenerated alongside the CSV outputs.
