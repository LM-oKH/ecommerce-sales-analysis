SELECT strftime('%Y-%m', order_date) AS month,
       COUNT(*) AS orders,
       ROUND(SUM(revenue), 0) AS revenue
FROM orders
GROUP BY month
ORDER BY month;

SELECT category,
       COUNT(*) AS orders,
       ROUND(SUM(revenue), 0) AS revenue,
       ROUND(AVG(revenue), 2) AS avg_order_value,
       ROUND(100.0 * AVG(CASE WHEN returned IN (1, 'True') THEN 1 ELSE 0 END), 1) AS return_pct
FROM orders
GROUP BY category
ORDER BY revenue DESC;

SELECT region,
       COUNT(*) AS orders,
       ROUND(SUM(revenue), 0) AS revenue,
       ROUND(AVG(revenue), 2) AS avg_order_value
FROM orders
GROUP BY region
ORDER BY revenue DESC;

SELECT customer_id,
       COUNT(*) AS orders,
       ROUND(SUM(revenue), 0) AS total_spent
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 1
ORDER BY total_spent DESC
LIMIT 10;
