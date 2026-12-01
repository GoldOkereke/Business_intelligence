import pandas as pd

FILE = "northstar_project4_cleaned_data.xlsx"

tests = {
    "Clean_Sales": {
        "id": "transaction_id",
        "categories": {
            "service_line": [
                "Operations Support",
                "CRM Setup",
                "Web Development",
                "AI Automation"
            ],
            "deal_status": ["Won", "Lost"]
        }
    },
    "Clean_Delivery": {
        "id": "project_id",
        "categories": {
            "delivery_status": [
                "Completed",
                "In Progress",
                "On Hold"
            ]
        }
    },
    "Clean_Expenses": {
        "id": "expense_id",
        "categories": {
            "payment_status": [
                "Paid",
                "Pending",
                "Reimbursed"
            ]
        }
    }
}

for sheet, rules in tests.items():

    df = pd.read_excel(FILE, sheet_name=sheet)

    print(f"\n--- {sheet} ---")

    # Test 1: Record count
    print("Record count:", len(df))

    # Test 2: Duplicate identifiers
    duplicates = df[rules["id"]].duplicated(keep=False).sum()
    print("Duplicate ID records:", duplicates)

    # Test 3: Category validation
    for column, allowed_values in rules["categories"].items():

        unexpected = df[
            df[column].notna()
            & ~df[column].isin(allowed_values)
        ]

        print(
            f"{column} unexpected values:",
            len(unexpected)
        )

    # Test 4: Missing values
    print("Missing values:")
    print(df.isna().sum())

    # Test 5: Flagged records
    flags = [
        column for column in df.columns
        if column.endswith("_flag")
    ]

    for column in flags:
        print(column, ":", df[column].sum())

print("\nValidation completed.")
