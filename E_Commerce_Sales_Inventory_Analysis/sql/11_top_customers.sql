SELECT o.customer_id,
       COUNT(*) AS orders_placed,
       ROUND(SUM(o.quantity * p.unit_price), 2) AS total_spent
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.fulfilled = 1
GROUP BY o.customer_id
HAVING COUNT(*) >= 8
ORDER BY total_spent DESC
LIMIT 20;
