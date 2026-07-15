-- 05_kpis.sql
-- Goal: Calculate final KPIs

-- 1. Gross Margin Percentage
SELECT 
    p.category,
    (SUM(o.quantity * p.selling_price * (1 - o.discount_applied)) - SUM(o.quantity * p.cost_price)) 
    / SUM(o.quantity * p.selling_price * (1 - o.discount_applied)) * 100 as margin_percent
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.category;
