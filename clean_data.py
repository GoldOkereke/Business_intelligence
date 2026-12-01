import pandas as pd

FILE = "northstar_project4_raw_business_data.xlsx"
OUTPUT = "northstar_project4_cleaned_data.xlsx"

# Explicit category mappings
mappings = {
    "service_line": {
        "web development": "Web Development",
        "crm setup": "CRM Setup",
        "ai automation": "AI Automation",
        "operations support": "Operations Support"
    },
    "region": {
        "nigeria": "Nigeria",
        "ghana": "Ghana",
        "kenya": "Kenya",
        "south africa": "South Africa",
        "uk": "United Kingdom",
        "united kingdom": "United Kingdom"
    },
    "lead_source": {
        "social": "Social Media",
        "social media": "Social Media"
    },
    "deal_status": {
        "won": "Won",
        "lost": "Lost"
    },
    "delivery_status": {
        "complete": "Completed",
        "completed": "Completed",
        "in progress": "In Progress",
        "on hold": "On Hold"
    },
    "expense_category": {
        "software": "Software",
        "travel": "Travel"
    },
    "payment_status": {
        "paid": "Paid",
        "pending": "Pending",
        "reimbursed": "Reimbursed"
    }
}

date_columns = {
    "Raw_Sales": ["close_date"],
    "Raw_Delivery": [
        "planned_start_date",
        "actual_completion_date"
    ],
    "Raw_Expenses": ["expense_date"]
}

numeric_columns = {
    "Raw_Sales": [
        "revenue_amount_usd",
        "proposed_value_usd",
        "sales_cycle_days"
    ],
    "Raw_Delivery": ["team_size"],
    "Raw_Expenses": ["expense_amount_usd"]
}

sheets = ["Raw_Sales", "Raw_Delivery", "Raw_Expenses"]

with pd.ExcelWriter(OUTPUT, engine="openpyxl") as writer:

    for sheet in sheets:

        df = pd.read_excel(FILE, sheet_name=sheet)

        # Standardise text formatting
        for column in df.select_dtypes(include="object"):
            df[column] = df[column].apply(
                lambda value: value.strip()
                if isinstance(value, str) else value
            )

        # Standardise known category variations
        for column, mapping in mappings.items():
            if column in df.columns:
                df[column] = df[column].apply(
                    lambda value: mapping.get(
                        value.casefold(), value
                    ) if isinstance(value, str) else value
                )

        # Convert date fields
        for column in date_columns[sheet]:
            df[column] = pd.to_datetime(
                df[column], errors="coerce"
            )

        # Convert numeric fields
        for column in numeric_columns[sheet]:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

        # Flag duplicate identifiers
        id_column = {
            "Raw_Sales": "transaction_id",
            "Raw_Delivery": "project_id",
            "Raw_Expenses": "expense_id"
        }[sheet]

        df["duplicate_id_flag"] = df[id_column].duplicated(
            keep=False
        )

        # Flag invalid financial or operational values
        if "revenue_amount_usd" in df.columns:
            df["negative_revenue_flag"] = (
                df["revenue_amount_usd"] < 0
            )

        if "proposed_value_usd" in df.columns:
            df["negative_proposed_value_flag"] = (
                df["proposed_value_usd"] < 0
            )

        if "expense_amount_usd" in df.columns:
            df["negative_expense_flag"] = (
                df["expense_amount_usd"] < 0
            )

        if "team_size" in df.columns:
            df["invalid_team_size_flag"] = (
                df["team_size"] <= 0
            )

        # Preserve missing-value information
        df["missing_field_count"] = df.isna().sum(axis=1)

        # Write cleaned dataset
        df.to_excel(writer, sheet_name=sheet.replace("Raw_", "Clean_"),
                    index=False)

print("Cleaning pipeline completed.")
print(f"Output saved to: {OUTPUT}")
