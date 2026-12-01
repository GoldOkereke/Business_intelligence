import pandas as pd

FILE = "northstar_project4_raw_business_data.xlsx"

checks = {
    "Sales": {
        "sheet": "Raw_Sales",
        "dates": ["close_date"],
        "numbers": [
            "revenue_amount_usd",
            "proposed_value_usd",
            "sales_cycle_days"
        ]
    },
    "Delivery": {
        "sheet": "Raw_Delivery",
        "dates": [
            "planned_start_date",
            "actual_completion_date"
        ],
        "numbers": ["team_size"]
    },
    "Expenses": {
        "sheet": "Raw_Expenses",
        "dates": ["expense_date"],
        "numbers": ["expense_amount_usd"]
    }
}

for name, config in checks.items():

    df = pd.read_excel(FILE, sheet_name=config["sheet"])

    print(f"\n{'=' * 40}")
    print(f"{name.upper()} VALIDATION")
    print(f"{'=' * 40}")

    # Check date fields
    for column in config["dates"]:
        converted = pd.to_datetime(df[column], errors="coerce")

        invalid = df[column].notna() & converted.isna()

        print(f"\n{column}")
        print("Invalid dates:", invalid.sum())
        print("Missing dates:", df[column].isna().sum())

    # Check numeric fields
    for column in config["numbers"]:
        converted = pd.to_numeric(df[column], errors="coerce")

        invalid = df[column].notna() & converted.isna()

        print(f"\n{column}")
        print("Invalid numeric values:", invalid.sum())
        print("Missing values:", df[column].isna().sum())
        print("Negative values:", (converted < 0).sum())
        print("Zero values:", (converted == 0).sum())
