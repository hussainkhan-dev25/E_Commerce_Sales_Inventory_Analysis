SELECT p.product_id,
       p.product_name,
       i.stock_on_hand,
       ROUND(sales.units_sold / 6.0, 1) AS average_monthly_units,
       ROUND(i.stock_on_hand / (sales.units_sold / 6.0), 1) AS months_of_stock
FROM inventory i
JOIN products p ON i.product_id = p.product_id
JOIN (
    SELECT product_id, SUM(quantity) AS units_sold
    FROM orders
    WHERE fulfilled = 1
    GROUP BY product_id
) sales ON sales.product_id = i.product_id
WHERE i.stock_on_hand > 3 * (sales.units_sold / 6.0)
ORDER BY months_of_stock DESC;
