import pandas as pd
import streamlit as st
import plotly.express as px

FILE = "northstar_project4_cleaned_data.xlsx"

st.set_page_config(
    page_title="Northstar Business Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("Northstar Digital")
st.subheader("Business Intelligence & Performance Dashboard")

# Load data
sales = pd.read_excel(FILE, sheet_name="Clean_Sales")

sales["close_date"] = pd.to_datetime(
    sales["close_date"], errors="coerce"
)

sales["revenue_amount_usd"] = pd.to_numeric(
    sales["revenue_amount_usd"], errors="coerce"
)

# Exclude unresolved duplicate IDs
sales = sales[
    ~sales["duplicate_id_flag"].fillna(False)
].copy()

# Keep valid closed deals
sales = sales[
    sales["deal_status"].isin(["Won", "Lost"])
    & sales["close_date"].notna()
].copy()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

min_date = sales["close_date"].min().date()
max_date = sales["close_date"].max().date()

date_range = st.sidebar.date_input(
    "Reporting period",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

services = sorted(sales["service_line"].dropna().unique())

selected_services = st.sidebar.multiselect(
    "Service lines",
    services,
    default=services
)

# Apply filters
if len(date_range) == 2:
    start_date, end_date = date_range

    filtered = sales[
        sales["close_date"].dt.date.between(
            start_date, end_date
        )
        & sales["service_line"].isin(selected_services)
    ].copy()
else:
    filtered = sales[
        sales["service_line"].isin(selected_services)
    ].copy()

# Calculate KPIs
won = filtered[filtered["deal_status"] == "Won"]
closed_count = len(filtered)
won_count = len(won)

valid_revenue = won[
    won["revenue_amount_usd"].notna()
    & (won["revenue_amount_usd"] >= 0)
]

total_revenue = valid_revenue["revenue_amount_usd"].sum()

win_rate = (
    won_count / closed_count * 100
    if closed_count else 0
)

average_deal = (
    valid_revenue["revenue_amount_usd"].mean()
    if len(valid_revenue) else 0
)

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Won Revenue",
    f"${total_revenue:,.2f}"
)

col2.metric(
    "Win Rate",
    f"{win_rate:.2f}%"
)

col3.metric(
    "Won Deals",
    won_count
)

col4.metric(
    "Average Won Deal",
    f"${average_deal:,.2f}"
)

st.divider()

# Monthly revenue
st.subheader("Monthly Revenue Trend")

monthly = valid_revenue.copy()

monthly["Month"] = (
    monthly["close_date"].dt.to_period("M").astype(str)
)

monthly_summary = (
    monthly.groupby("Month")["revenue_amount_usd"]
    .sum()
    .reset_index()
)

if not monthly_summary.empty:
    fig = px.line(
        monthly_summary,
        x="Month",
        y="revenue_amount_usd",
        markers=True,
        title="Monthly Won Revenue"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No revenue records for this filter.")

# Service analysis
st.subheader("Service-Line Performance")

service_summary = (
    filtered.groupby("service_line")
    .agg(
        Closed_Deals=("deal_status", "count"),
        Won_Deals=("deal_status", lambda x: (x == "Won").sum())
    )
    .reset_index()
)

service_summary["Win_Rate"] = (
    service_summary["Won_Deals"].astype(float)
    / service_summary["Closed_Deals"].astype(float) * 100
) if not service_summary.empty else pd.Series(dtype=float)

if service_summary.empty:
    st.info("No closed deals for the selected filters.")

service_revenue = (
    valid_revenue.groupby("service_line")[
        "revenue_amount_usd"
    ].sum().reset_index()
)

service_summary = service_summary.merge(
    service_revenue,
    on="service_line",
    how="left"
)

service_summary["revenue_amount_usd"] = (
    service_summary["revenue_amount_usd"].fillna(0)
)

left, right = st.columns(2)

with left:
    fig = px.bar(
        service_summary,
        x="service_line",
        y="revenue_amount_usd",
        title="Revenue by Service"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.bar(
        service_summary,
        x="service_line",
        y="Win_Rate",
        title="Win Rate by Service"
    )
    st.plotly_chart(fig, use_container_width=True)

# Detailed table
st.subheader("Service Performance Details")
st.dataframe(service_summary, use_container_width=True)

st.caption(
    "Synthetic portfolio data. Unresolved duplicate IDs are excluded. "
    "Missing revenue is excluded from revenue calculations but does "
    "not remove a Won deal from win-rate calculations."
)
