-- Example SQL queries demonstrating different concepts

-- 1) Simple select
SELECT * FROM customers LIMIT 5;

-- 2) Join customers with orders
SELECT c.customer_id, c.first_name || ' ' || c.last_name AS name,
       o.order_id, o.product, o.quantity, o.price, o.status
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
ORDER BY o.order_date;

-- 3) Aggregation: total spent per customer
SELECT c.customer_id, c.first_name || ' ' || c.last_name AS name,
       SUM(o.quantity * o.price) AS total_spent,
       COUNT(o.order_id) AS orders_count
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id
ORDER BY total_spent DESC;

-- 4) Window functions: running total per customer
SELECT o.order_id, o.customer_id, o.order_date, o.product, o.quantity, o.price,
       SUM(o.quantity * o.price) OVER (PARTITION BY o.customer_id ORDER BY o.order_date
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM orders o
ORDER BY o.customer_id, o.order_date;

-- 5) CTE for recent orders and join
WITH recent AS (
  SELECT * FROM orders WHERE order_date >= '2022-03-05'
)
SELECT r.order_id, r.order_date, c.first_name || ' ' || c.last_name AS name, r.product
FROM recent r
JOIN customers c ON r.customer_id = c.customer_id;

-- 6) Transaction example (conceptual): begin/rollback
-- BEGIN TRANSACTION;
-- UPDATE customers SET country = 'US' WHERE customer_id = 3;
-- ROLLBACK; -- undo the change

-- 7) Create an index to speed up join/filter
-- CREATE INDEX idx_orders_customer_id ON orders(customer_id);
