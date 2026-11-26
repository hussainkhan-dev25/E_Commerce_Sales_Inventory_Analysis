SELECT p.category,
       ROUND(SUM(o.quantity * p.unit_price), 2) AS revenue,
       SUM(o.quantity) AS units_sold
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.fulfilled = 1
GROUP BY p.category
ORDER BY revenue DESC;
