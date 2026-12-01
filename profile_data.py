import pandas as pd

FILE = "northstar_project4_raw_business_data.xlsx"

datasets = {
    "Sales": {
        "sheet": "Raw_Sales",
        "id": "transaction_id",
        "categories": ["service_line", "region", "lead_source", "deal_status"]
    },
    "Delivery": {
        "sheet": "Raw_Delivery",
        "id": "project_id",
        "categories": ["service_line", "delivery_status", "project_size"]
    },
    "Expenses": {
        "sheet": "Raw_Expenses",
        "id": "expense_id",
        "categories": ["expense_category", "region", "payment_status"]
    }
}

for name, config in datasets.items():

    df = pd.read_excel(FILE, sheet_name=config["sheet"])

    print(f"\n{'=' * 45}")
    print(f"{name.upper()} QUALITY INVESTIGATION")
    print(f"{'=' * 45}")

    # 1. Duplicate identifiers
    print("\nDUPLICATE IDENTIFIERS")
    duplicates = df[df.duplicated(
        subset=[config["id"]], keep=False
    )]

    print(duplicates.sort_values(config["id"]))

    # 2. Category inconsistencies
    print("\nCATEGORY VALUES")

    for column in config["categories"]:
        print(f"\n{column}:")
        print(df[column].value_counts(dropna=False))

    # 3. Numeric columns
    print("\nNUMERIC SUMMARY")
    numeric = df.select_dtypes(include="number")
    if numeric.empty:
        print("(no numeric columns - every amount field is stored as text)")
    else:
        print(numeric.describe())
