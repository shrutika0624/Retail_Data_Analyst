# Retail Business Intelligence Dashboard

An end-to-end retail analytics project that turns 1,000 sales transactions into business insights using SQL, Python, and an interactive Streamlit dashboard.

## Business Questions

- How much revenue and how many transactions are we generating?
- Which product categories and customers generate the most revenue?
- How does revenue change by month?
- How do age and gender affect customer purchasing behavior?
- Which sales are in the top 10% by revenue?

## Project Structure

```text
Retail_Data_Analyst/
|-- sales_clean.csv
|-- retail.db
|-- day1_data_understanding.ipynb
|-- dashboard/
|   `-- app.py
|-- sql_queries/
|   `-- retail_bi_queries.sql
|-- reports/
|   `-- retail_kpi_summary.csv
`-- requirements.txt
```

## Dashboard

The dashboard provides:

- Revenue, transactions, average order value, and average customer age KPIs
- Revenue by product category
- Monthly revenue trend
- Revenue by gender
- Age distribution
- Filters for category and gender
- A preview of filtered transactions

Run it locally:

```bash
pip install -r requirements.txt
streamlit run dashboard/app.py
```

## SQL Analysis

The SQL file contains reusable queries for the following measures:

- Revenue and transaction KPIs
- Revenue by product category
- Monthly revenue trend
- Top customers
- Average revenue by category
- High-value sales in the top 10% by revenue
- Revenue by gender

Open `retail.db` in SQLite or run the statements in `sql_queries/retail_bi_queries.sql`.

## Power BI or Tableau Setup

This repository provides a clean CSV that can be connected directly to Power BI or Tableau.

### Power BI

1. Open Power BI Desktop.
2. Choose **Get Data > Text/CSV** and select `sales_clean.csv`.
3. Create a date table or retain the `date`, `month`, and `year` fields for filtering.
4. Create measures:

```DAX
Total Revenue = SUM(sales_clean[revenue])
Transaction Count = DISTINCTCOUNT(sales_clean[transaction_id])
Average Order Value = DIVIDE([Total Revenue], [Transaction Count])
```

Recommended visuals:

- KPI cards for revenue, transactions, and average order value
- Clustered bar chart for revenue by `product_category`
- Line chart for revenue by `month`
- Donut or pie chart for revenue by `gender`
- Clustered bar chart for customer age or age groups
- Slicer for `product_category` and `gender`

### Tableau

1. Connect Tableau to `sales_clean.csv`.
2. Convert `date` to a Date field.
3. Create calculated fields for revenue and high-value sales if needed.
4. Use a dashboard layout with category bar chart, monthly line chart, KPI text boxes, and gender/category filters.

## Tools and Skills

- Python
- Pandas
- SQL and SQLite
- Streamlit
- Exploratory data analysis
- KPI and dashboard design
- BI data modeling and visualization

## Data

- Source file: `sales_clean.csv`
- Rows: 1,000
- SQLite table: `sales`
- Revenue is calculated as `quantity * price_per_unit`.
