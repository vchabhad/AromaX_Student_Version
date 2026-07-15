-- 03_aggregations.sql
-- Goal: Deep aggregation on sales data

-- 1. Total revenue per month
SELECT 
    strftime('%Y-%m', order_date) as month,
    SUM(quantity * selling_price * (1 - discount_applied)) as revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY strftime('%Y-%m', order_date);
