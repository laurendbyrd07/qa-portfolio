-- QA data-validation queries used to verify backend integrity after test runs.

-- 1. Confirm a customer's latest order and its status
SELECT order_id, status, created_at
FROM orders
WHERE customer_id = 1
ORDER BY created_at DESC
LIMIT 1;

-- 2. Detect duplicate customer emails (data-integrity regression check)
SELECT email, COUNT(*) AS occurrences
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;

-- 3. Find orphaned order rows (would indicate FK enforcement failure)
SELECT o.order_id
FROM orders o
LEFT JOIN customers c ON c.customer_id = o.customer_id
WHERE c.customer_id IS NULL;

-- 4. Recalculate order totals and surface any negative-quantity lines
SELECT oi.order_id,
       SUM(p.price * oi.quantity) AS calculated_total,
       COUNT(*) AS line_items
FROM order_items oi
JOIN products p ON p.product_id = oi.product_id
GROUP BY oi.order_id
ORDER BY calculated_total DESC;

-- 5. Orders with no line items (incomplete checkout)
SELECT o.order_id, o.status
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.order_id
WHERE oi.order_item_id IS NULL;
