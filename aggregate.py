# Self-Assessment
# 1. The charts use clear titles and labels so people can
# understand what each chart is showing.
# 2. The findings with numbers and context are printed below.
# 3. The hardest part was grouping the data and choosing
# the right chart for each business question.

import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/clean_sales.csv',
                 parse_dates=['order_date'])

# Exercise 1
# Q1: Which region generates the most revenue?

region = df.groupby('region')['revenue'].sum().reset_index()
region = region.sort_values('revenue', ascending=False)

plt.figure(figsize=(9, 5))
sns.barplot(data=region, x='region', y='revenue', color='steelblue')
plt.title('Total Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_region.png')
plt.close()

top = region.iloc[0]
above = (top['revenue'] / region['revenue'].mean() - 1) * 100

print(f"{top['region']} generated ${top['revenue']:,.2f}, which is {above:.1f}% above the regional average.")

# Exercise 2
# Q2: Which month generates the most revenue?

df['month'] = df['order_date'].dt.month
monthly = df.groupby('month')['revenue'].sum()
monthly = monthly.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(9, 5))
plt.plot(monthly.index, monthly.values, marker='o', color='green')
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue ($)')
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig('charts/q2_monthly_trend.png')
plt.close()

peak = monthly.idxmax()
percent = (monthly.max() / monthly.mean() - 1) * 100

print(f"Month {peak} had the highest revenue at ${monthly.max():,.2f}, which was {percent:.1f}% above the monthly average.")

# Exercise 3
# Q3: What is the distribution of order revenue?

plt.figure(figsize=(9, 5))
plt.hist(df['revenue'], bins=20, color='orange', edgecolor='black')
plt.title('Order Revenue Distribution')
plt.xlabel('Order Revenue ($)')
plt.ylabel('Number of Orders')
plt.tight_layout()
plt.savefig('charts/q3_order_distribution.png')
plt.close()

mean = df['revenue'].mean()
median = df['revenue'].median()
skew = df['revenue'].skew()

print(f"Mean order size: ${mean:,.2f}")
print(f"Median order size: ${median:,.2f}")

if skew > 0.5:
    print("The distribution is right-skewed, so the median is better for showing a typical order.")
elif skew < -0.5:
    print("The distribution is left-skewed, so the median is better for showing a typical order.")
else:
    print("The distribution is approximately symmetric, so the mean is a reasonable measure.")

# Exercise 4
# Q4: Which product category makes the most revenue?
# A bar chart makes it easy to compare product categories.

category = df.groupby('product_category')['revenue'].sum()
category = category.sort_values(ascending=True)

plt.figure(figsize=(9, 5))
category.plot(kind='barh', color='purple')
plt.title('Revenue by Product Category')
plt.xlabel('Revenue ($)')
plt.ylabel('Product Category')
plt.tight_layout()
plt.savefig('charts/q4_custom.png')
plt.close()

# Exercise 5
# I used Seaborn for Q1 instead of matplotlib.
# Seaborn makes the bar chart with less code and
# gives it a cleaner default appearance.

# Exercise 6
summary = df.groupby('region').agg(
    total_revenue=('revenue', 'sum'),
    order_count=('revenue', 'count')
)

summary['average_order_value'] = (
    summary['total_revenue'] / summary['order_count']
)

print(summary)

print("Region with most orders:",
      summary['order_count'].idxmax())

print("Region with highest average order value:",
      summary['average_order_value'].idxmax())

# Exercise 7
# Q1: South generated $610,185.68 in revenue, which was
# 28.6% above the regional average.

# Q2: December had the highest revenue at $200,429.03,
# which was 25.9% above the monthly average.

# Q3: The distribution is right-skewed. The mean order
# was $412.76 and the median was $145.00. The median
# is better for showing a typical order.

# Q6: South had the most orders with 1,465.
# North had the highest average order value at $459.07.