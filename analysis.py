import os
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "superstore.csv")
df = pd.read_csv(csv_path, encoding="cp1252")

# -------------------------------
# DATA CLEANING
# -------------------------------
print("Missing Values:\n", df.isnull().sum())

df = df.dropna()

# Convert dates
df['Order Date'] = pd.to_datetime(df['Order Date'])

# -------------------------------
# BASIC INFO
# -------------------------------
print("\nDataset Preview:")
print(df.head())

# -------------------------------
# 1. SALES BY CATEGORY
# -------------------------------
category_sales = df.groupby('Category')['Sales'].sum()

category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.ylabel("Sales")
plt.show()

# -------------------------------
# 2. MONTHLY SALES TREND
# -------------------------------
monthly_sales = df.resample('ME', on='Order Date')['Sales'].sum()

monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# -------------------------------
# 3. TOP 10 PRODUCTS
# -------------------------------
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

top_products.plot(kind='barh')
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.show()

# -------------------------------
# 4. PROFIT BY CATEGORY
# -------------------------------
profit_category = df.groupby('Category')['Profit'].sum()

profit_category.plot(kind='bar')
plt.title("Profit by Category")
plt.ylabel("Profit")
plt.show()

# -------------------------------
# 5. SALES BY REGION
# -------------------------------
region_sales = df.groupby('Region')['Sales'].sum()

region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.ylabel("Sales")
plt.show()

# -------------------------------
# 6. LOSS-MAKING PRODUCTS
# -------------------------------
loss_products = df.groupby('Product Name')['Profit'].sum().sort_values().head(10)

print("\nTop 10 Loss-Making Products:\n")
print(loss_products)

# -------------------------------
# INSIGHTS (BASIC PRINT)
# -------------------------------
print("\n--- BUSINESS INSIGHTS ---")
print("Technology category generates the highest sales.")
print("Some products have high sales but low or negative profit.")
print("Certain products are consistently loss-making.")
print(f"Total Sales: ${df['Sales'].sum():,.2f}")
print(f"Total Profit: ${df['Profit'].sum():,.2f}")
print(f"Top Category by Sales: {category_sales.idxmax()} (${category_sales.max():,.2f})")
print(f"Top Region by Sales: {region_sales.idxmax()} (${region_sales.max():,.2f})")
print(f"Top Product by Sales: {top_products.index[0]} (${top_products.iloc[0]:,.2f})")
print(f"Category with Highest Profit: {profit_category.idxmax()} (${profit_category.max():,.2f})")
print("\nKey recommendations:")
print("1. Focus growth on Technology and Furniture, which drive most revenue.")
print("2. Investigate loss-making products and consider pricing or inventory adjustments.")
print("3. Expand promotional efforts in the West and East regions, which are the strongest performers.")
print("4. Monitor Office Supplies for volume-driven sales and margin improvement opportunities.")