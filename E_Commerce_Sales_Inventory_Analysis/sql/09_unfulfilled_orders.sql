SELECT o.order_id,
       o.order_date,
       o.region,
       p.product_name,
       o.quantity
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.fulfilled = 0
ORDER BY o.order_date
LIMIT 50;
