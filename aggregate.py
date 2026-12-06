"""
ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
Run from the project folder with: python3 aggregate.py
"""


# --- REFLECTION — Self-assessment ---

# 1. The four charts have descriptive titles, labeled axes, and
#    readable chart types. A viewer can identify the leading
#    region, peak month, order-revenue distribution, and leading
#    product category. The titles and labels make the findings
#    understandable without needing to inspect the code.
#
# 2. Findings with numerical context:
#    Q1: South generated $610,185.68, about 28.56% above the
#        average revenue across the four regions.
#    Q2: December generated $200,429.03, about 25.88% above the
#        average monthly revenue.
#    Q3: The median order was $145.00 and the mean was $412.76.
#        The right-skewed distribution shows that large orders
#        pull the mean above the typical order amount.
#
# 3. The most difficult part was combining grouping, date
#    handling, chart formatting, and saving files in the correct
#    folders. The monthly chart also required handling missing
#    dates and displaying all twelve months. Practicing this
#    workflow helps prepare for the longer capstone project.




import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set up file locations and load the Lab 14 cleaned dataset.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "clean_sales.csv")
CHART_DIR = os.path.join(BASE_DIR, "charts")
os.makedirs(CHART_DIR, exist_ok=True)

df = pd.read_csv(DATA_FILE)
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("Dataset loaded:", df.shape[0], "orders")
print()


# --- EXERCISE 1 — Q1: Revenue by region ---
# Business question: Which region generates the most revenue?

revenue_by_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(9, 6))
plt.bar(revenue_by_region["region"], revenue_by_region["revenue"],
        color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "q1_revenue_by_region.png"), dpi=300)
plt.close()

top_region = revenue_by_region.iloc[0]
average_region_revenue = revenue_by_region["revenue"].mean()
top_region_percent = (
    (top_region["revenue"] - average_region_revenue)
    / average_region_revenue * 100
)
print("Q1 finding: {} generated ${:,.2f} in revenue, {:.2f}% above the average region."
      .format(top_region["region"], top_region["revenue"], top_region_percent))
print()


# --- EXERCISE 2 — Q2: Monthly revenue trend ---
# Business question: Which month had the highest total revenue?

df["month"] = df["order_date"].dt.month
monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)
month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

plt.figure(figsize=(10, 6))
plt.plot(range(1, 13), monthly_revenue.values, marker="o",
         linewidth=2, color="darkorange")
plt.xticks(range(1, 13), month_names)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "q2_monthly_trend.png"), dpi=300)
plt.close()

average_monthly_revenue = monthly_revenue.mean()
peak_month_number = int(monthly_revenue.idxmax())
peak_month_revenue = monthly_revenue.max()
peak_month_percent = (
    (peak_month_revenue - average_monthly_revenue)
    / average_monthly_revenue * 100
)
print("Q2 finding: {} had the highest revenue at ${:,.2f}, which is {:.2f}% above the monthly average."
      .format(month_names[peak_month_number - 1], peak_month_revenue,
              peak_month_percent))
print()


# --- EXERCISE 3 — Q3: Order size distribution ---
# Business question: What does a typical order look like, and
# are unusually large orders pulling the average upward?

plt.figure(figsize=(9, 6))
plt.hist(df["revenue"].dropna(), bins=20, color="mediumpurple",
         edgecolor="white")
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "q3_order_distribution.png"), dpi=300)
plt.close()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
revenue_skew = df["revenue"].skew()
if revenue_skew > 0.5:
    skew_description = "right-skewed"
elif revenue_skew < -0.5:
    skew_description = "left-skewed"
else:
    skew_description = "approximately symmetric"

print("Q3 median order size: ${:,.2f}".format(median_order))
print("Q3 mean order size:   ${:,.2f}".format(mean_order))
print("Q3 finding: The distribution is {}. The median is more representative of a typical order when a small number of large orders pull the mean upward."
      .format(skew_description))
print()


# --- EXERCISE 4 — Q4: Revenue by product category ---
# Business question: Which product categories contribute the
# most revenue, and where should managers focus attention?
# A horizontal bar chart is appropriate because category names
# are longer and the sorted bars make comparisons easy.

revenue_by_category = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=True)
)

plt.figure(figsize=(10, 7))
plt.barh(revenue_by_category.index, revenue_by_category.values,
         color="seagreen")
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "q4_custom.png"), dpi=300)
plt.close()

top_category = revenue_by_category.idxmax()
top_category_revenue = revenue_by_category.max()
print("Q4 finding: {} was the highest-revenue product category at ${:,.2f}."
      .format(top_category, top_category_revenue))
print()


# --- EXERCISE 5 — Seaborn version of Q1 ---
# This Seaborn barplot replaces the Matplotlib Q1 chart above.
# Seaborn provides a cleaner default theme and uses the raw
# rows with estimator=sum to calculate each region's total.

sns.set_theme(style="whitegrid")
region_order = revenue_by_region["region"].tolist()

plt.figure(figsize=(9, 6))
sns.barplot(data=df, x="region", y="revenue", order=region_order,
            estimator="sum", errorbar=None, color="cornflowerblue")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "q1_revenue_by_region.png"), dpi=300)
plt.close()

# Difference observed: Seaborn applies a consistent visual theme
# and can aggregate raw rows with estimator="sum", so less manual
# plotting setup is needed. The Seaborn chart replaces the Q1 PNG.


# --- EXERCISE 6 — Multiple aggregations ---
# Business question: Which region has the most orders and the
# highest average order value?

region_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("order_id", "count")
    )
    .reset_index()
)
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("Q6 regional aggregation:")
print(region_summary.to_string(index=False, formatters={
    "total_revenue": "${:,.2f}".format,
    "average_order_value": "${:,.2f}".format
}))

most_orders_region = region_summary.loc[
    region_summary["order_count"].idxmax()
]
highest_aov_region = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]
# Answer: {} has the most orders ({}), while {} has the highest
# average order value (${:.2f}).
print("Q6 answer: {} has the most orders ({}), while {} has the highest average order value (${:.2f})."
      .format(most_orders_region["region"],
              int(most_orders_region["order_count"]),
              highest_aov_region["region"],
              highest_aov_region["average_order_value"]))
print()


# --- EXERCISE 7 — Notebook tidy-up equivalent for a Python script
# Each chart section above starts with a clear section comment
# and a one-sentence business question.




print("All four chart files have been saved in the charts folder.")
