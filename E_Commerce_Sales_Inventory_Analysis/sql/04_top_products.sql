SELECT p.product_id,
       p.product_name,
       p.category,
       SUM(o.quantity) AS units_sold,
       ROUND(SUM(o.quantity * p.unit_price), 2) AS revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.fulfilled = 1
GROUP BY p.product_id, p.product_name, p.category
ORDER BY revenue DESC
LIMIT 10;
