import pandas as pd

kpis = [
    {
        "KPI_Code": "TOTAL_WON_REVENUE",
        "KPI": "Total Won Revenue",
        "Unit": "USD",
        "Definition": "Total verified revenue from won deals.",
        "Formula": "Sum of valid revenue_amount_usd for Won deals.",
        "Source": "Clean_Sales",
        "Inclusion_Rules": "Exclude duplicate IDs and invalid close dates. Include Won deals with non-negative revenue.",
        "Exclusions": "Missing or negative revenue; duplicate IDs; invalid close dates."
    },
    {
        "KPI_Code": "WON_DEALS",
        "KPI": "Won Deals",
        "Unit": "Deals",
        "Definition": "Number of valid closed deals recorded as Won.",
        "Formula": "Count of valid Won deals.",
        "Source": "Clean_Sales",
        "Inclusion_Rules": "Exclude duplicate IDs and invalid close dates.",
        "Exclusions": "Duplicate IDs; invalid close dates; invalid deal outcomes."
    },
    {
        "KPI_Code": "CLOSED_DEALS",
        "KPI": "Closed Deals",
        "Unit": "Deals",
        "Definition": "Number of valid deals with a Won or Lost outcome.",
        "Formula": "Count of valid Won and Lost deals.",
        "Source": "Clean_Sales",
        "Inclusion_Rules": "Exclude duplicate IDs and invalid close dates.",
        "Exclusions": "Duplicate IDs; invalid close dates; invalid deal outcomes."
    },
    {
        "KPI_Code": "WIN_RATE",
        "KPI": "Win Rate",
        "Unit": "%",
        "Definition": "Percentage of valid closed deals that were won.",
        "Formula": "(Won deals / Closed deals) * 100.",
        "Source": "Clean_Sales",
        "Inclusion_Rules": "Use the same valid closed-deal population for numerator and denominator.",
        "Exclusions": "Duplicate IDs; invalid close dates; invalid deal outcomes."
    },
    {
        "KPI_Code": "AVERAGE_WON_DEAL_VALUE",
        "KPI": "Average Won Deal Value",
        "Unit": "USD",
        "Definition": "Average verified revenue per revenue-bearing won deal.",
        "Formula": "Valid won revenue / number of wins with valid revenue.",
        "Source": "Clean_Sales",
        "Inclusion_Rules": "Include Won deals with non-negative revenue; exclude duplicate IDs and invalid close dates.",
        "Exclusions": "Missing or negative revenue; duplicate IDs; invalid close dates."
    },
    {
        "KPI_Code": "AVERAGE_SALES_CYCLE",
        "KPI": "Average Sales Cycle",
        "Unit": "Days",
        "Definition": "Average sales-cycle duration across valid closed deals.",
        "Formula": "Mean of positive sales_cycle_days for valid Won and Lost deals.",
        "Source": "Clean_Sales",
        "Inclusion_Rules": "Use valid closed deals with positive sales-cycle values; exclude duplicate IDs and invalid close dates.",
        "Exclusions": "Missing, zero, or invalid sales-cycle values; duplicate IDs; invalid close dates."
    },
    {
        "KPI_Code": "TOTAL_RECORDED_EXPENSES",
        "KPI": "Total Recorded Expenses",
        "Unit": "USD",
        "Definition": "Total recorded non-negative expenses.",
        "Formula": "Sum of valid expense_amount_usd.",
        "Source": "Clean_Expenses",
        "Inclusion_Rules": "Include valid non-negative expense amounts. Duplicate-flagged rows remain included under the current implementation.",
        "Exclusions": "Missing or negative expense amounts."
    },
    {
        "KPI_Code": "PROJECT_COMPLETION_RATE",
        "KPI": "Project Completion Rate",
        "Unit": "%",
        "Definition": "Percentage of valid delivery records marked Completed.",
        "Formula": "(Completed records / valid delivery records) * 100.",
        "Source": "Clean_Delivery",
        "Inclusion_Rules": "Include records with valid delivery status. Duplicate-flagged rows remain included under the current implementation.",
        "Exclusions": "Missing or invalid delivery status."
    },
    {
        "KPI_Code": "AVERAGE_TEAM_SIZE",
        "KPI": "Average Team Size",
        "Unit": "People",
        "Definition": "Average recorded team size across valid delivery records.",
        "Formula": "Mean of positive valid team_size values.",
        "Source": "Clean_Delivery",
        "Inclusion_Rules": "Include positive valid team sizes. Duplicate-flagged rows remain included under the current implementation.",
        "Exclusions": "Missing, zero, or invalid team-size values."
    }
]

df = pd.DataFrame(kpis)
df.to_csv("northstar_kpi_dictionary.csv", index=False)

print("KPI dictionary regenerated.")
print(f"Total documented KPIs: {len(df)}")
print(df[["KPI_Code", "KPI", "Unit", "Source"]].to_string(index=False))
