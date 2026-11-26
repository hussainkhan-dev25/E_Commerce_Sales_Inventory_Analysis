SELECT ROUND(SUM(o.quantity * p.unit_price), 2) AS total_revenue,
       COUNT(*) AS total_orders,
       SUM(o.quantity) AS total_units
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.fulfilled = 1;
