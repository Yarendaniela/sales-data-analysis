import pandas as pd
import sqlite3

# Load CSV
df = pd.read_csv("data/sales_data_sample.csv", encoding="latin1")

# Create database
conn = sqlite3.connect("database.db")

# Save data into SQL table
df.to_sql("sales", conn, if_exists="replace", index=False)

# Query 1: Top product lines
query1 = """
SELECT PRODUCTLINE, SUM(SALES) as total_sales
FROM sales
GROUP BY PRODUCTLINE
ORDER BY total_sales DESC
"""

top_products = pd.read_sql(query1, conn)
print("Top Products:\n", top_products)

# Query 2: Sales by country
query2 = """
SELECT COUNTRY, SUM(SALES) as total_sales
FROM sales
GROUP BY COUNTRY
ORDER BY total_sales DESC
"""

sales_country = pd.read_sql(query2, conn)
print("\nSales by Country:\n", sales_country)

import matplotlib.pyplot as plt

# Plot Top Products
plt.figure()
plt.bar(top_products["PRODUCTLINE"], top_products["total_sales"])
plt.title("Total Sales by Product Line")
plt.xlabel("Product Line")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()

# Plot Sales by Country
plt.figure()
plt.bar(sales_country["COUNTRY"], sales_country["total_sales"])
plt.title("Total Sales by Country")
plt.xlabel("Country")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_by_country.png")
plt.show()

conn.close()