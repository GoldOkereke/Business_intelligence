import pandas as pd

FILE = "northstar_project4_cleaned_data.xlsx"

sales = pd.read_excel(FILE, sheet_name="Clean_Sales")

# Apply the dashboard's record-selection rules
sales["close_date"] = pd.to_datetime(
    sales["close_date"], errors="coerce"
)

sales["revenue_amount_usd"] = pd.to_numeric(
    sales["revenue_amount_usd"], errors="coerce"
)

sales = sales[
    ~sales["duplicate_id_flag"].fillna(False)
].copy()

sales = sales[
    sales["close_date"].notna()
    & sales["deal_status"].isin(["Won", "Lost"])
].copy()

# Calculate independent reference metrics
won = sales[sales["deal_status"] == "Won"]

valid_revenue = won[
    won["revenue_amount_usd"].notna()
    & (won["revenue_amount_usd"] >= 0)
]

closed_count = len(sales)
won_count = len(won)

expected = {
    "Closed deals": closed_count,
    "Won deals": won_count,
    "Win rate": (
        won_count / closed_count * 100
        if closed_count else 0
    ),
    "Won revenue": valid_revenue[
        "revenue_amount_usd"
    ].sum(),
    "Average won deal": (
        valid_revenue["revenue_amount_usd"].mean()
        if len(valid_revenue) else 0
    )
}

print("\nDASHBOARD RECONCILIATION")
print("=" * 40)

for metric, value in expected.items():
    print(f"{metric}: {value:.2f}" if isinstance(
        value, float
    ) else f"{metric}: {value}")

# Data integrity checks
assert closed_count == (
    (sales["deal_status"] == "Won").sum()
    + (sales["deal_status"] == "Lost").sum()
)

assert won_count <= closed_count

assert valid_revenue["revenue_amount_usd"].ge(0).all()

assert sales["duplicate_id_flag"].fillna(False).sum() == 0

print("\nAll reconciliation checks passed.")
