
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

OUTPUT_DIR = "outputs"
IMAGE_DIR = "images"

os.makedirs(IMAGE_DIR, exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Category Performance
category = pd.read_csv(
    f"{OUTPUT_DIR}/category_performance.csv"
)

fig, ax = plt.subplots(figsize=(9, 5))
category.set_index("Category")[["Sales", "Profit"]].plot(
    kind="bar", ax=ax
)
ax.set_title("Sales and Profit by Category")
ax.set_ylabel("Amount")
ax.set_xlabel("Category")
ax.tick_params(axis="x", rotation=0)
fig.tight_layout()
fig.savefig(f"{IMAGE_DIR}/01_category_performance.png", dpi=300)
plt.close(fig)

# 2. Subcategory Profit
subcategory = pd.read_csv(
    f"{OUTPUT_DIR}/subcategory_performance.csv"
)

subcategory = subcategory.sort_values("Profit")

fig, ax = plt.subplots(figsize=(10, 8))
ax.barh(subcategory["Sub-Category"], subcategory["Profit"])
ax.set_title("Profit by Subcategory")
ax.set_xlabel("Total Profit")
fig.tight_layout()
fig.savefig(f"{IMAGE_DIR}/02_subcategory_profit.png", dpi=300)
plt.close(fig)

# 3. Market Performance
market = pd.read_csv(
    f"{OUTPUT_DIR}/market_performance.csv"
)

fig, ax = plt.subplots(figsize=(9, 5))
market.plot(
    x="Market", y=["Sales", "Profit"],
    kind="bar", ax=ax
)
ax.set_title("Sales and Profit by Market")
ax.set_ylabel("Amount")
ax.tick_params(axis="x", rotation=30)
fig.tight_layout()
fig.savefig(f"{IMAGE_DIR}/03_market_performance.png", dpi=300)
plt.close(fig)

# 4. Monthly Trends
monthly = pd.read_csv(
    f"{OUTPUT_DIR}/monthly_sales_profit.csv"
)

monthly["Order Date"] = pd.to_datetime(monthly["Order Date"])
monthly = monthly.sort_values("Order Date")

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(monthly["Order Date"], monthly["Sales"], label="Sales")
ax.plot(monthly["Order Date"], monthly["Profit"], label="Profit")
ax.set_title("Monthly Sales and Profit Trends")
ax.set_xlabel("Month")
ax.set_ylabel("Amount")
ax.legend()
fig.tight_layout()
fig.savefig(f"{IMAGE_DIR}/04_monthly_trends.png", dpi=300)
plt.close(fig)

# 5. Discount vs Profit
# Use the original dataset for transaction-level scatter points.
data = pd.read_excel("data/Global Superstore.xls")

fig, ax = plt.subplots(figsize=(9, 5))
sns.scatterplot(
    data=data,
    x="Discount",
    y="Profit",
    alpha=0.35,
    ax=ax
)
ax.set_title("Relationship Between Discount and Profit")
fig.tight_layout()
fig.savefig(f"{IMAGE_DIR}/05_discount_profit.png", dpi=300)
plt.close(fig)

print("All five visualizations were saved in the images folder.")
