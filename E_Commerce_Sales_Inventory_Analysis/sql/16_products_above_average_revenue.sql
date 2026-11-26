SELECT p.product_id,
       p.product_name,
       ROUND(SUM(o.quantity * p.unit_price), 2) AS revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.fulfilled = 1
GROUP BY p.product_id, p.product_name
HAVING SUM(o.quantity * p.unit_price) > (
    SELECT AVG(product_revenue) FROM (
        SELECT SUM(o2.quantity * p2.unit_price) AS product_revenue
        FROM orders o2
        JOIN products p2 ON o2.product_id = p2.product_id
        WHERE o2.fulfilled = 1
        GROUP BY p2.product_id
    )
)
ORDER BY revenue DESC;
