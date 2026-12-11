-- Query (a): Find pending transfers older than an hour, with customer and recipient names.
-- I join the tables by their IDs and filter for pending transfers older than one hour.
SELECT t.id, c.name AS customer_name, r.name AS recipient_name, t.amount, t.created_at
FROM transfers t
JOIN customers c ON t.customer_id = c.id
JOIN recipients r ON t.recipient_id = r.id
WHERE t.status = 'PENDING' AND t.created_at < NOW() - INTERVAL '1 hour'
ORDER BY t.created_at ASC;

-- Query (b): Show each customer's total amount and fees for the current month, highest first.
-- I use DATE_TRUNC to find the start of the month, then group and sort the totals.
SELECT c.name, SUM(t.amount) AS total_amount, SUM(t.fee) AS total_fees
FROM transfers t
JOIN customers c ON t.customer_id = c.id
WHERE t.created_at >= DATE_TRUNC('month', CURRENT_DATE)
GROUP BY c.id, c.name
ORDER BY total_amount DESC;

-- Query (c): Find customers who haven't sent a transfer.
-- I use a LEFT JOIN to keep all customers, then select those without a matching transfer.
SELECT c.name
FROM customers c
LEFT JOIN transfers t ON c.id = t.customer_id
WHERE t.id IS NULL;