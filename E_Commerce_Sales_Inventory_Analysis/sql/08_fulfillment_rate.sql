SELECT region,
       COUNT(*) AS total_orders,
       SUM(fulfilled) AS fulfilled_orders,
       ROUND(100.0 * SUM(fulfilled) / COUNT(*), 2) AS fulfillment_percent
FROM orders
GROUP BY region
ORDER BY fulfillment_percent DESC;
