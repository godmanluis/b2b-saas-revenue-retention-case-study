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
3. Connect Power BI Desktop to the tables, configure the model below, and add the DAX from `powerbi/dax_measures.dax` to the indicated tables.
4. Run `python -m http.server 8000`, then open `http://localhost:8000/dashboard.html` to explore the interactive executive dashboard.

## 📊 Power BI Executive Dashboard Setup

<div align="center">
  <a href="assets/dashboard-preview.png">
    <img src="assets/dashboard-preview.png" alt="B2B SaaS Revenue & Net Dollar Retention Power BI Dashboard" width="100%">
  </a>
  <p><em>Executive Power BI Dashboard: MRR Growth, Regional Unit Economics, and Cohort Retention Heatmap</em></p>
</div>

This repository includes both the **semantic layer (`powerbi/dax_measures.dax`)** and a **custom JSON theme (`powerbi/saas-executive-theme.json`)** so you can recreate the `16:9` (`1280 × 720 px`) executive dashboard in Power BI Desktop in minutes.

### 1. Apply the Custom Executive Theme

1. Open **Power BI Desktop** and load `data/dim_customers.csv` and `data/fact_subscriptions.csv`.
2. Go to **View → Themes (dropdown) → Browse for themes**.
3. Select **`powerbi/saas-executive-theme.json`** to automatically configure the corporate color palette (`#1E3A8A` Navy, `#3B82F6` Royal Blue, `#10B981` Emerald, `#EF4444` Coral Red), `Segoe UI` typography, and `8px` rounded card borders.

### 2. Configure the Star Schema

Create a calendar table (`dim_calendar = CALENDAR(DATE(2025,1,1), DATE(2026,12,31))`), mark it as the official Date Table, and configure two active **1-to-Many** relationships:

- `'dim_calendar'[Date]` ➔ `'fact_subscriptions'[billing_month]`
- `'dim_customers'[customer_id]` ➔ `'fact_subscriptions'[customer_id]`

### 3. Dashboard Layout & DAX Measure Mapping

Add the calculated columns (`Signup Cohort Month`, `Signup Cohort Date`, `Months Since Signup`) to their respective tables and paste the measures from **`powerbi/dax_measures.dax`** into a dedicated `_Measures` table:

| Dashboard Zone | Visual Type | Key Fields & DAX Measures | Business Purpose |
| :--- | :--- | :--- | :--- |
| **Top Header** | Horizontal Slicers | `'dim_customers'[region]`, `'fact_subscriptions'[plan_tier]`, `'dim_calendar'[Year]` | Interactive slice-and-dice filtering across segments and time periods. |
| **KPI Row (5 Cards)** | New Card Visual | `[Total MRR]`, `[ARR]`, `[Active Customers]`, `[Net Dollar Retention (NDR) %]`, `[Logo Churn Rate %]` | Instant executive health check with `[MoM MRR Growth %]` callouts. |
| **Middle Left (60%)** | Line & Stacked Column | X: `Month-Year` \| Columns: `[Total MRR]` by `plan_tier` \| Line: `[MoM MRR Growth %]` | Tracks recurring revenue expansion and Starter-to-Enterprise mix shift. |
| **Middle Right (40%)** | Clustered Bar Chart | Y: `'dim_customers'[region]` \| X: `[Total MRR]` \| Tooltips: `[NDR %]`, `[Logo Churn Rate %]` | Compares regional revenue contribution alongside unit economics. |
| **Bottom Left (65%)** | Matrix (Heatmap) | Rows: `Signup Cohort Month` \| Columns: `Months Since Signup` \| Values: `[Cohort Retention %]` | Visualizes customer survival decay across acquisition cohorts (`0–12+` months). |
| **Bottom Right (35%)** | Table Visual | `account_name`, `region`, `plan_tier`, `[Prior Month MRR]`, `status` | Drills down into individual `"Churned"` or `"Upgraded"` accounts. |

> 💡 **Preview image:** `assets/dashboard-preview.png` shows the browser dashboard. The Power BI setup above documents how to recreate the report in Power BI Desktop; no `.pbix` file is included.

## Executive Dashboard

The browser dashboard is designed on a 1280 × 720 canvas. Its slicers filter the KPI cards, monthly revenue trend, regional comparison, cohort retention matrix, and account movement table. The dashboard data JSON is regenerated alongside the CSV outputs.

**Live browser dashboard:** [Open the dashboard on Vercel](https://b2b-saas-revenue-retention-case-stu.vercel.app/). Vercel serves the static HTML and generated JSON data; the Power BI Desktop report is a separate, optional recreation using the included DAX and theme files.

## Power BI Model & Report Setup

1. Create `dim_calendar` and mark it as the model's date table:

   ```dax
   dim_calendar =
   ADDCOLUMNS(
       CALENDAR(DATE(2025, 1, 1), DATE(2026, 12, 31)),
       "Year", YEAR([Date]),
       "Month-Year", FORMAT([Date], "MMM YYYY"),
       "YearMonthKey", YEAR([Date]) * 100 + MONTH([Date])
   )
   ```

   Sort `Month-Year` by `YearMonthKey`.
2. Create active, single-direction, one-to-many relationships from `dim_calendar[Date]` to `fact_subscriptions[billing_month]` and from `dim_customers[customer_id]` to `fact_subscriptions[customer_id]`.
3. Create a blank `_Measures` table. Add the calculated cohort columns from `powerbi/dax_measures.dax` to `dim_customers` and `fact_subscriptions`; add its measures to `_Measures`.
4. Import `powerbi/saas-executive-theme.json` from **View → Themes → Browse for themes**.
5. Arrange the report page at 16:9 (1280 × 720): region, plan, and year slicers at the top; five KPI cards; an MRR stacked-column and growth-line combo chart beside a regional MRR bar chart; then the cohort-retention matrix beside the churn/upgrade movement table.

Use the cohort matrix with `dim_customers[Signup Cohort Month]` on rows, `fact_subscriptions[Months Since Signup]` on columns (limit to 0–12), and `[Cohort Retention %]` as values. Apply a three-color background gradient with 40% `#EF4444`, 70% `#FACC15`, and 100% `#10B981`. The provided `dashboard.html` is a runnable browser implementation of the same executive layout; it does not require Power BI Desktop.
