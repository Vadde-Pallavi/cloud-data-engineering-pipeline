
-- 1. View all sales records
SELECT *
FROM sales;

-- 2. Calculate total revenue
SELECT SUM(quantity * price) AS total_revenue
FROM sales;

-- 3. Revenue by product
SELECT
    product,
    SUM(quantity * price) AS product_revenue
FROM sales
GROUP BY product
ORDER BY product_revenue DESC;

-- 4. Revenue by category
SELECT
    category,
    SUM(quantity * price) AS category_revenue
FROM sales
GROUP BY category
ORDER BY category_revenue DESC;

-- 5. Total quantity sold
SELECT SUM(quantity) AS total_quantity_sold
FROM sales;

-- 6. Daily sales summary
SELECT
    order_date,
    SUM(quantity * price) AS daily_revenue
FROM sales
GROUP BY order_date
ORDER BY order_date;
