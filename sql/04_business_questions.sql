-- 04_business_questions.sql
-- Goal: Solve the CEO's challenge regarding dropping profitability

-- 1. Calculate the total revenue vs total cost per product category
SELECT 
    p.category,
    SUM(o.quantity * p.selling_price * (1 - o.discount_applied)) AS actual_revenue,
    SUM(o.quantity * p.cost_price) AS total_cost
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.category;

-- 2. Calculate the Gross Margin percentage per category
-- The students should realize here that Luxury items have terrible margins due to discounting.
