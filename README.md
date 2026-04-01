# Sales Data Analysis (SQL + Python)

This project analyzes sales data using SQL and Python to extract business insights and visualize key performance metrics.

## Objectives

* Analyze sales performance across product lines
* Identify top-performing countries
* Use SQL queries for data aggregation
* Visualize results for decision-making

## Tools & Technologies

* Python
* Pandas
* SQLite (SQL)
* Matplotlib

## Dataset

Sample sales dataset containing information about products, customers, countries, and revenue.

## Process

1. Loaded raw CSV data using pandas
2. Stored data in a SQLite database
3. Executed SQL queries to aggregate sales data
4. Visualized results using bar charts

## SQL Queries

### Top Product Lines

```sql
SELECT PRODUCTLINE, SUM(SALES) as total_sales
FROM sales
GROUP BY PRODUCTLINE
ORDER BY total_sales DESC;
```

### Sales by Country

```sql
SELECT COUNTRY, SUM(SALES) as total_sales
FROM sales
GROUP BY COUNTRY
ORDER BY total_sales DESC;
```

## Results

* Certain product lines generate significantly higher revenue
* Sales are concentrated in a few key countries
* The business shows dependency on specific markets

## Visualizations

### Sales by Product Line

![Top Products](top_products.png)

### Sales by Country

![Sales by Country](sales_by_country.png)

## Author

Yaren Daniela Rosero
