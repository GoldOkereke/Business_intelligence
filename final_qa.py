from pathlib import Path
import pandas as pd

BASE = Path(".")

required_files = [
    "northstar_project4_raw_business_data.xlsx",
    "northstar_project4_cleaned_data.xlsx",
    "northstar_kpi_dictionary.csv",
    "northstar_kpi_results.csv",
    "northstar_trend_analysis.xlsx",
    "monthly_revenue.png",
    "revenue_by_service.png",
    "win_rate_by_service.png",
    "app.py",
    "trend_analysis.py",
    "clean_data.py",
    "generate_insight_tables.py",
]

print("\nNORTHSTAR PROJECT 4 — FINAL QA")
print("=" * 50)

# 1. Check required files
missing = []

for filename in required_files:
    exists = (BASE / filename).exists()
    print(f"{'PASS' if exists else 'FAIL'}: {filename}")
    if not exists:
        missing.append(filename)

# 2. Load cleaned sales data
clean_file = BASE / "northstar_project4_cleaned_data.xlsx"
trend_file = BASE / "northstar_trend_analysis.xlsx"

sales = pd.read_excel(clean_file, sheet_name="Clean_Sales")

sales["close_date"] = pd.to_datetime(
    sales["close_date"], errors="coerce"
)

sales["revenue_amount_usd"] = pd.to_numeric(
    sales["revenue_amount_usd"], errors="coerce"
)

# Apply the reporting standard
sales = sales[
    ~sales["duplicate_id_flag"].fillna(False)
].copy()

sales = sales[
    sales["close_date"].notna()
    & sales["deal_status"].isin(["Won", "Lost"])
].copy()

won = sales[sales["deal_status"] == "Won"]

valid_revenue = won[
    won["revenue_amount_usd"].notna()
    & (won["revenue_amount_usd"] >= 0)
]

expected_revenue = valid_revenue[
    "revenue_amount_usd"
].sum()

expected_wins = len(won)
expected_revenue_wins = len(valid_revenue)
expected_closed = len(sales)

# 3. Load trend tables
sheets = pd.read_excel(trend_file, sheet_name=None)

required_sheets = [
    "Monthly_Revenue",
    "Revenue_By_Service",
    "Win_Rate_By_Service",
    "Performance_By_Lead_Source",
]

print("\nTREND WORKBOOK SHEETS")
for sheet in required_sheets:
    exists = sheet in sheets
    print(f"{'PASS' if exists else 'FAIL'}: {sheet}")

# 4. Reconcile revenue across analysis tables
if all(sheet in sheets for sheet in required_sheets):

    monthly = sheets["Monthly_Revenue"]
    service = sheets["Revenue_By_Service"]
    lead = sheets["Performance_By_Lead_Source"]
    win_rates = sheets["Win_Rate_By_Service"]

    revenue_checks = {
        "Source data": expected_revenue,
        "Monthly trend": monthly["revenue_amount_usd"].sum(),
        "Service analysis": service["Total Revenue"].sum(),
        "Lead source analysis": lead["Won_Revenue"].sum(),
    }

    print("\nREVENUE RECONCILIATION")
    for name, value in revenue_checks.items():
        print(f"{name}: ${value:,.2f}")

    for name, value in revenue_checks.items():
        assert abs(value - expected_revenue) < 0.02, (
            f"Revenue mismatch: {name}"
        )

    print("PASS: Revenue totals reconcile.")

    # 5. Check deal counts
    assert win_rates["Won_Deals"].sum() == expected_wins
    assert lead["Won_Deals"].sum() == expected_wins

    assert (
        service["Won_Deals_With_Revenue"].sum()
        == expected_revenue_wins
    )

    print("\nDEAL COUNT RECONCILIATION")
    print(f"Closed deals: {expected_closed}")
    print(f"Won deals: {expected_wins}")
    print(f"Wins with valid revenue: {expected_revenue_wins}")
    print("PASS: Deal counts reconcile.")

# 6. KPI dictionary-to-results reconciliation

dictionary = pd.read_csv("northstar_kpi_dictionary.csv")
results = pd.read_csv("northstar_kpi_results.csv")

print("\nKPI DICTIONARY RECONCILIATION")

assert dictionary["KPI_Code"].is_unique
assert results["KPI_Code"].is_unique

merged = dictionary.merge(
    results,
    on="KPI_Code",
    how="outer",
    suffixes=("_dict", "_result"),
    indicator=True
)

assert len(merged) == len(dictionary)
assert len(merged) == len(results)
assert (merged["_merge"] == "both").all()

assert (
    merged["KPI_dict"] == merged["KPI_result"]
).all()

assert (
    merged["Unit_dict"] == merged["Unit_result"]
).all()

assert merged["Value"].notna().all()

print(f"PASS: {len(merged)} KPI codes matched.")
print("PASS: KPI names match.")
print("PASS: KPI units match.")
print("PASS: All KPI values are populated.")

# Independent check of key sales KPIs
expected_values = {
    "TOTAL_WON_REVENUE": expected_revenue,
    "WON_DEALS": expected_wins,
    "CLOSED_DEALS": expected_closed,
    "WIN_RATE": (
        expected_wins / expected_closed * 100
        if expected_closed else 0
    ),
    "AVERAGE_WON_DEAL_VALUE": (
        valid_revenue["revenue_amount_usd"].mean()
        if len(valid_revenue) else 0
    )
}

reported = results.set_index("KPI_Code")["Value"]

for code, expected_value in expected_values.items():
    actual_value = reported.loc[code]
    assert abs(actual_value - expected_value) < 0.02, (
        f"KPI mismatch: {code}"
    )

print("PASS: Key sales KPIs independently verified.")

# 7. Final result
print("\nFINAL RESULT")
print("=" * 50)

if missing:
    print("Some required files are missing.")
    print(missing)
else:
    print("All required files are present.")

print("QA script completed.")
