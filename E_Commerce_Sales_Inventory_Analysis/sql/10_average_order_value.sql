SELECT p.category,
       ROUND(AVG(o.quantity * p.unit_price), 2) AS average_order_value
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.fulfilled = 1
GROUP BY p.category
ORDER BY average_order_value DESC;
