"""Northstar KPI report - reporting standard v1.

Population: closed deals (Won/Lost) with a valid close_date, excluding rows
flagged as duplicate identifiers. Win rate counts every Won deal; revenue KPIs
use only Won deals with a verified (non-negative) revenue value.
"""

import pandas as pd

FILE = "northstar_project4_cleaned_data.xlsx"

# Load cleaned datasets
sales = pd.read_excel(FILE, sheet_name="Clean_Sales")
delivery = pd.read_excel(FILE, sheet_name="Clean_Delivery")
expenses = pd.read_excel(FILE, sheet_name="Clean_Expenses")

# Reporting standard: unresolved duplicate IDs and undated closes are out of population
sales["close_date"] = pd.to_datetime(sales["close_date"], errors="coerce")
sales = sales[~sales["duplicate_id_flag"].fillna(False)].copy()
sales = sales[
    sales["close_date"].notna()
    & sales["deal_status"].isin(["Won", "Lost"])
].copy()

# -----------------------------
# 1. SALES KPIs
# -----------------------------

# Recognised closed-deal outcomes
valid_sales = sales[
    sales["deal_status"].isin(["Won", "Lost"])
].copy()

# Count wins independently of revenue completeness
won_deals = valid_sales[
    valid_sales["deal_status"] == "Won"
]
won_count = len(won_deals)
closed_count = len(valid_sales)

# Revenue calculations require valid revenue values
valid_revenue = won_deals[
    won_deals["revenue_amount_usd"].notna()
    & (won_deals["revenue_amount_usd"] >= 0)
]
total_revenue = valid_revenue["revenue_amount_usd"].sum()

win_rate = (
    won_count / closed_count * 100
    if closed_count else 0
)
average_deal_value = (
    valid_revenue["revenue_amount_usd"].mean()
    if len(valid_revenue) else 0
)

# Track incomplete won deals
missing_won_revenue = won_deals[
    won_deals["revenue_amount_usd"].isna()
]
print("Won deals:", won_count)
print("Closed deals:", closed_count)
print("Win rate:", round(win_rate, 2), "%")
print("Won deals with missing revenue:", len(missing_won_revenue))

sales_cycles = pd.to_numeric(
    valid_sales["sales_cycle_days"],
    errors="coerce"
)

sales_cycles = sales_cycles[sales_cycles > 0]

average_sales_cycle = (
    sales_cycles.mean()
    if len(sales_cycles) else 0
)

# -----------------------------
# 2. DELIVERY KPIs
# -----------------------------

valid_delivery = delivery[
    delivery["delivery_status"].isin(
        ["Completed", "In Progress", "On Hold"]
    )
]

completed = valid_delivery[
    valid_delivery["delivery_status"] == "Completed"
]

completion_rate = (
    len(completed) / len(valid_delivery) * 100
    if len(valid_delivery) else 0
)

team_sizes = pd.to_numeric(
    delivery["team_size"],
    errors="coerce"
)

team_sizes = team_sizes[team_sizes > 0]

average_team_size = (
    team_sizes.mean()
    if len(team_sizes) else 0
)

# -----------------------------
# 3. EXPENSE KPIs
# -----------------------------

expense_values = pd.to_numeric(
    expenses["expense_amount_usd"],
    errors="coerce"
)

valid_expenses = expense_values[
    expense_values >= 0
]

total_recorded_expenses = valid_expenses.sum()

# -----------------------------
# 4. KPI SUMMARY
# -----------------------------

# KPI_Code / KPI / Unit must match northstar_kpi_dictionary.csv
kpis = [
    ("TOTAL_WON_REVENUE", "Total Won Revenue", "USD", total_revenue),
    ("WON_DEALS", "Won Deals", "Deals", won_count),
    ("CLOSED_DEALS", "Closed Deals", "Deals", closed_count),
    ("WIN_RATE", "Win Rate", "%", win_rate),
    ("AVERAGE_WON_DEAL_VALUE", "Average Won Deal Value", "USD", average_deal_value),
    ("AVERAGE_SALES_CYCLE", "Average Sales Cycle", "Days", average_sales_cycle),
    ("TOTAL_RECORDED_EXPENSES", "Total Recorded Expenses", "USD", total_recorded_expenses),
    ("PROJECT_COMPLETION_RATE", "Project Completion Rate", "%", completion_rate),
    ("AVERAGE_TEAM_SIZE", "Average Team Size", "People", average_team_size),
]

results = pd.DataFrame(
    kpis,
    columns=["KPI_Code", "KPI", "Unit", "Value"]
)

results["Value"] = results["Value"].round(2)

print("\nNORTHSTAR DIGITAL — KPI REPORT")
print("=" * 45)
print(results.to_string(index=False))

results.to_csv("northstar_kpi_results.csv", index=False)

print("\nKPI results exported successfully.")
