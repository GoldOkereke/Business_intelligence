import pandas as pd

FILE = "northstar_trend_analysis.xlsx"

monthly = pd.read_excel(FILE, sheet_name="Monthly_Revenue")
services = pd.read_excel(FILE, sheet_name="Revenue_By_Service")
win_rates = pd.read_excel(FILE, sheet_name="Win_Rate_By_Service")
sources = pd.read_excel(FILE, sheet_name="Performance_By_Lead_Source")

print("\n1. MONTHLY REVENUE")
print("=" * 50)
print(monthly.to_string(index=False))

print("\n2. REVENUE BY SERVICE")
print("=" * 50)
print(services.to_string(index=False))

print("\n3. WIN RATE BY SERVICE")
print("=" * 50)
print(win_rates.to_string(index=False))

print("\n4. PERFORMANCE BY LEAD SOURCE")
print("=" * 50)
print(sources.to_string(index=False))
