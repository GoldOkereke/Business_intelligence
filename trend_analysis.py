"""Northstar trend and segmentation tables.

Population follows reporting standard v1: closed deals with a valid close_date,
excluding rows flagged as duplicate identifiers. Win rate counts every Won deal;
revenue uses only Won deals with a verified (non-negative) revenue value.
"""

import pandas as pd

FILE = "northstar_project4_cleaned_data.xlsx"
OUTPUT = "northstar_trend_analysis.xlsx"

sales = pd.read_excel(FILE, sheet_name="Clean_Sales")

sales["close_date"] = pd.to_datetime(sales["close_date"], errors="coerce")
sales = sales[~sales["duplicate_id_flag"].fillna(False)].copy()

closed = sales[
    sales["close_date"].notna()
    & sales["deal_status"].isin(["Won", "Lost"])
].copy()

won = closed[closed["deal_status"] == "Won"]
won_revenue = won[won["revenue_amount_usd"].notna() & (won["revenue_amount_usd"] >= 0)]

print("Closed deals:", len(closed))
print("Won deals:", len(won))
print("Won deals with usable revenue:", len(won_revenue))
print("Won deals excluded - missing revenue:", int(won["revenue_amount_usd"].isna().sum()))

# 1. Monthly won revenue
monthly = (
    won_revenue.assign(month=won_revenue["close_date"].dt.to_period("M").astype(str))
    .groupby("month")
    .agg(revenue_amount_usd=("revenue_amount_usd", "sum"),
         Won_Deals=("transaction_id", "count"))
    .reset_index()
)

# Months with no wins stay visible as zero instead of becoming gaps
span = pd.period_range(closed["close_date"].min(), closed["close_date"].max(), freq="M").astype(str)
monthly = (
    monthly.set_index("month")
    .reindex(span, fill_value=0)
    .rename_axis("month")
    .reset_index()
)

# 2. Revenue by service
services = (
    won_revenue.groupby("service_line")
    .agg(**{"Total Revenue": ("revenue_amount_usd", "sum"),
            "Won_Deals_With_Revenue": ("transaction_id", "count")})
    .reset_index()
    .rename(columns={"service_line": "Service"})
)
services["Share_of_Revenue_Pct"] = (
    services["Total Revenue"] / services["Total Revenue"].sum() * 100
).round(2)
services["Average_Won_Deal"] = (
    services["Total Revenue"] / services["Won_Deals_With_Revenue"]
).round(2)
services = services.sort_values("Total Revenue", ascending=False)

# 3. Win rate by service
win_rates = (
    closed.groupby("service_line")["deal_status"]
    .agg(Closed_Deals="count", Won_Deals=lambda s: (s == "Won").sum())
    .reset_index()
)
win_rates["Win_Rate_Percent"] = (
    win_rates["Won_Deals"] / win_rates["Closed_Deals"] * 100
).round(2)
win_rates["Won_Revenue"] = (
    win_rates["service_line"].map(won_revenue.groupby("service_line")["revenue_amount_usd"].sum()).round(2)
)
win_rates = win_rates.sort_values("Win_Rate_Percent", ascending=False)

# 4. Performance by lead source
sources = (
    closed.groupby("lead_source")["deal_status"]
    .agg(Closed_Deals="count", Won_Deals=lambda s: (s == "Won").sum())
    .reset_index()
)
sources["Win_Rate_Percent"] = (
    sources["Won_Deals"] / sources["Closed_Deals"] * 100
).round(2)
sources["Won_Revenue"] = (
    sources["lead_source"].map(won_revenue.groupby("lead_source")["revenue_amount_usd"].sum()).round(2)
)
sources["Won_Deals_With_Revenue"] = (
    sources["lead_source"].map(won_revenue.groupby("lead_source").size())
)
sources["Average_Won_Deal"] = (
    sources["Won_Revenue"] / sources["Won_Deals_With_Revenue"]
).round(2)
sources = sources.sort_values("Won_Revenue", ascending=False)

with pd.ExcelWriter(OUTPUT, engine="openpyxl") as writer:
    monthly.to_excel(writer, sheet_name="Monthly_Revenue", index=False)
    services.to_excel(writer, sheet_name="Revenue_By_Service", index=False)
    win_rates.to_excel(writer, sheet_name="Win_Rate_By_Service", index=False)
    sources.to_excel(writer, sheet_name="Performance_By_Lead_Source", index=False)

print(f"\nMonths covered: {span[0]} to {span[-1]} ({len(span)} months)")
print(f"Tables written to: {OUTPUT}")
