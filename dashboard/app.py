from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "sales_clean.csv"


@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["date"] = pd.to_datetime(df["date"])
    df["month_name"] = df["date"].dt.strftime("%b")
    df["month_number"] = df["date"].dt.month
    df["age_band"] = pd.cut(
        df["age"],
        bins=[17, 24, 34, 44, 54, 100],
        labels=["18-24", "25-34", "35-44", "45-54", "55+"],
    )
    return df


df = load_data()

st.set_page_config(
    page_title="Retail BI Dashboard",
    page_icon="R",
    layout="wide",
)

st.title("Retail Sales Business Intelligence Dashboard")
st.caption("Interactive overview of revenue, customers, products, and sales trends")

category_options = ["All"] + sorted(df["product_category"].dropna().unique().tolist())
gender_options = ["All"] + sorted(df["gender"].dropna().unique().tolist())

left, right = st.columns(2)
with left:
    selected_category = st.selectbox("Product category", category_options)
with right:
    selected_gender = st.selectbox("Gender", gender_options)

filtered = df.copy()
if selected_category != "All":
    filtered = filtered[filtered["product_category"] == selected_category]
if selected_gender != "All":
    filtered = filtered[filtered["gender"] == selected_gender]

total_revenue = filtered["revenue"].sum()
transaction_count = filtered["transaction_id"].nunique()
average_order_value = filtered["revenue"].mean() if transaction_count else 0
average_customer_age = filtered["age"].mean() if len(filtered) else 0

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Total Revenue", f"${total_revenue:,.0f}")
kpi2.metric("Transactions", f"{transaction_count:,}")
kpi3.metric("Average Order Value", f"${average_order_value:,.2f}")
kpi4.metric("Average Customer Age", f"{average_customer_age:.1f}")

st.divider()

category_revenue = (
    filtered.groupby("product_category", as_index=True)["revenue"]
    .sum()
    .sort_values(ascending=False)
)
monthly_revenue = (
    filtered.groupby(["month_number", "month_name"], as_index=False)["revenue"]
    .sum()
    .sort_values("month_number")
)
gender_revenue = filtered.groupby("gender", as_index=True)["revenue"].sum()
age_revenue = filtered.groupby("age_band", observed=True)["revenue"].sum()

chart1, chart2 = st.columns(2)
with chart1:
    st.subheader("Revenue by Product Category")
    st.bar_chart(category_revenue)

with chart2:
    st.subheader("Monthly Revenue Trend")
    st.line_chart(
        monthly_revenue.set_index("month_name")[["revenue"]],
    )

chart3, chart4 = st.columns(2)
with chart3:
    st.subheader("Revenue by Gender")
    st.bar_chart(gender_revenue)

with chart4:
    st.subheader("Revenue by Age Band")
    st.bar_chart(age_revenue)

st.subheader("Filtered Transactions")
st.dataframe(
    filtered[
        [
            "transaction_id",
            "date",
            "customer_id",
            "gender",
            "age",
            "product_category",
            "quantity",
            "price_per_unit",
            "revenue",
        ]
    ].sort_values("date", ascending=False),
    use_container_width=True,
)
