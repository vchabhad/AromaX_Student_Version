-- 01_basic_queries.sql
-- Goal: Understand the Customer and Product tables

-- 1. How many total customers do we have?
SELECT COUNT(*) AS total_customers FROM customers;

-- 2. What are the unique product categories?
SELECT DISTINCT category FROM products;

-- 3. What is the average selling price of our perfumes?
SELECT AVG(selling_price) AS avg_price FROM products;
