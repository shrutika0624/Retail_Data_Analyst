-- Overall retail performance
SELECT
    COUNT(DISTINCT transaction_id) AS transaction_count,
    SUM(revenue) AS total_revenue,
    ROUND(AVG(revenue), 2) AS average_order_value
FROM sales;

-- Revenue by product category
SELECT
    product_category,
    COUNT(DISTINCT transaction_id) AS transaction_count,
    SUM(revenue) AS total_revenue,
    ROUND(AVG(revenue), 2) AS average_order_value
FROM sales
GROUP BY product_category
ORDER BY total_revenue DESC;

-- Monthly revenue trend
SELECT
    year,
    month,
    SUM(revenue) AS monthly_revenue
FROM sales
GROUP BY year, month
ORDER BY year, month;

-- Top 10 customers
SELECT
    customer_id,
    COUNT(DISTINCT transaction_id) AS transaction_count,
    SUM(revenue) AS total_spent
FROM sales
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;

-- Average transaction revenue by category
SELECT
    product_category,
    ROUND(AVG(revenue), 2) AS average_order_value
FROM sales
GROUP BY product_category
ORDER BY average_order_value DESC;

-- Top 10% of sales by transaction revenue
WITH ranked_sales AS (
    SELECT
        *,
        NTILE(10) OVER (ORDER BY revenue DESC) AS revenue_decile
    FROM sales
)
SELECT
    transaction_id,
    date,
    customer_id,
    product_category,
    revenue
FROM ranked_sales
WHERE revenue_decile = 1
ORDER BY revenue DESC;

-- Revenue by gender
SELECT
    gender,
    COUNT(DISTINCT transaction_id) AS transaction_count,
    SUM(revenue) AS total_revenue,
    ROUND(AVG(revenue), 2) AS average_order_value
FROM sales
GROUP BY gender
ORDER BY total_revenue DESC;

-- Revenue by age band
SELECT
    CASE
        WHEN age < 25 THEN '18-24'
        WHEN age < 35 THEN '25-34'
        WHEN age < 45 THEN '35-44'
        WHEN age < 55 THEN '45-54'
        ELSE '55+'
    END AS age_band,
    SUM(revenue) AS total_revenue,
    COUNT(DISTINCT customer_id) AS customer_count
FROM sales
GROUP BY age_band
ORDER BY age_band;
