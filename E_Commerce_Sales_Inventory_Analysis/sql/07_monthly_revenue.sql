SELECT SUBSTR(o.order_date, 1, 7) AS order_month,
       COUNT(*) AS orders_placed,
       ROUND(SUM(o.quantity * p.unit_price), 2) AS revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.fulfilled = 1
GROUP BY SUBSTR(o.order_date, 1, 7)
ORDER BY order_month;
