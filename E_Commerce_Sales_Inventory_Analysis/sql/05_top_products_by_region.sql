SELECT o.region,
       p.category,
       ROUND(SUM(o.quantity * p.unit_price), 2) AS revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.fulfilled = 1
GROUP BY o.region, p.category
ORDER BY o.region, revenue DESC;
