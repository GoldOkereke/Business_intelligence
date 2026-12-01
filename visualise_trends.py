import pandas as pd
import matplotlib.pyplot as plt

FILE = "northstar_trend_analysis.xlsx"

# Load analytical tables
monthly = pd.read_excel(FILE, sheet_name="Monthly_Revenue")
services = pd.read_excel(FILE, sheet_name="Revenue_By_Service")
win_rates = pd.read_excel(FILE, sheet_name="Win_Rate_By_Service")

# 1. Monthly revenue trend
monthly = monthly.sort_values("month")

plt.figure(figsize=(11, 5))
plt.plot(
    monthly["month"],
    monthly["revenue_amount_usd"],
    marker="o"
)
plt.title("Northstar Digital - Monthly Won Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (USD)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_revenue.png")
plt.close()

# 2. Revenue by service
services = services.sort_values(
    "Total Revenue", ascending=False
)

plt.figure(figsize=(9, 5))
plt.bar(
    services["Service"],
    services["Total Revenue"]
)
plt.title("Won Revenue by Service")
plt.xlabel("Service Line")
plt.ylabel("Revenue (USD)")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig("revenue_by_service.png")
plt.close()

# 3. Win rate by service
plt.figure(figsize=(9, 5))
plt.bar(
    win_rates["service_line"],
    win_rates["Win_Rate_Percent"]
)
plt.title("Win Rate by Service")
plt.xlabel("Service Line")
plt.ylabel("Win Rate (%)")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig("win_rate_by_service.png")
plt.close()

print("Three charts generated successfully.")
