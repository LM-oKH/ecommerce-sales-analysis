# E-commerce Sales Analysis

Analysis of 9,000 online orders from 2025, looking at revenue trends, category and region performance, returns and repeat customers.

The data is synthetic. I generated it with `generate_data.py` (seed 7), it is not data from a real shop.

## Data

`data/orders.csv` — one row per order: date, customer, region, category, product, quantity, unit price, discount, revenue and returned flag.

## Tools

Python, pandas, matplotlib, SQL (SQLite queries in `queries.sql`).

## Main findings

- Electronics brings most of the money: 65.0% of total revenue from 2146 orders, with an average order value of 667. Clothing has the most orders (2703) but a much lower average order value (89).
- Clothing also has the highest return rate at 23.2%, against 14.3% overall. After returns, net revenue is 1928472 compared with 2205096 gross, so returns cost about 276624 in lost sales.
- Sales grow through the year and peak in November (266498), about 1.9 times February (143408). Repeat customers are 53.0% of all customers but bring 77.4% of revenue, so keeping existing customers matters more than the customer count suggests.

## How to run

```
pip install -r requirements.txt
jupyter notebook ecommerce_sales_analysis.ipynb
```

Run all cells. To regenerate the data: `python generate_data.py`
