SELECT p.supplier,
       COUNT(DISTINCT p.product_id) AS products_supplied,
       ROUND(AVG(p.lead_time_days), 1) AS average_lead_time,
       SUM(i.stock_on_hand) AS total_stock
FROM products p
JOIN inventory i ON p.product_id = i.product_id
GROUP BY p.supplier
ORDER BY total_stock DESC;
