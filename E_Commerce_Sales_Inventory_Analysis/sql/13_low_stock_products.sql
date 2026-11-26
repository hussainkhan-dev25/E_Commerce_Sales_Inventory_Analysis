SELECT p.product_id,
       p.product_name,
       p.supplier,
       p.lead_time_days,
       i.stock_on_hand,
       i.reorder_level
FROM inventory i
JOIN products p ON i.product_id = p.product_id
WHERE i.stock_on_hand <= i.reorder_level
ORDER BY i.stock_on_hand;
