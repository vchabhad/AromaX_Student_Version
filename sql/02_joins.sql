-- 02_joins.sql
-- Goal: Join orders with products and customers

-- 1. Which customer channel produces the most orders?
SELECT c.acquisition_channel, COUNT(o.order_id) as total_orders
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.acquisition_channel;
