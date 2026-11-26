SELECT p.product_id,
       p.product_name,
       p.category,
       i.stock_on_hand,
       i.reorder_level,
       sales.units_sold
FROM inventory i
JOIN products p ON i.product_id = p.product_id
LEFT JOIN (
    SELECT product_id, SUM(quantity) AS units_sold
    FROM orders
    WHERE fulfilled = 1
    GROUP BY product_id
) sales ON sales.product_id = i.product_id
ORDER BY p.product_id;
