-- I added four customers; Diana has no transfers for Query C.
INSERT INTO customers (id, name, email) VALUES 
(1, 'Alice Moyo', 'alice@example.com'),
(2, 'Bob Nkomo', 'bob@example.com'),
(3, 'Charlie Banda', 'charlie@example.com'),
(4, 'Diana Prince', 'diana@example.com');

-- I linked each recipient to a customer.
INSERT INTO recipients (id, customer_id, name, account_number) VALUES 
(1, 1, 'David Smith', 'ACC-001'),
(2, 1, 'Eve Jones', 'ACC-002'),
(3, 2, 'Frank White', 'ACC-003'),
(4, 3, 'Grace Green', 'ACC-004');

-- I included different statuses and dates to cover Queries A and B.
-- I used NOW() - INTERVAL to create dates for the one-hour check.
INSERT INTO transfers (customer_id, recipient_id, amount, fee, total, status, created_at) VALUES 
(1, 1, 50.00, 2.00, 52.00, 'PAID', NOW() - INTERVAL '2 days'),
(1, 2, 100.00, 3.00, 103.00, 'PENDING', NOW() - INTERVAL '2 hours'),      -- I included this in Query A's results.
(2, 3, 10.00, 2.00, 12.00, 'FAILED', NOW() - INTERVAL '5 days'),
(2, 3, 500.00, 15.00, 515.00, 'PAID', NOW() - INTERVAL '10 days'),
(3, 4, 1000.00, 30.00, 1030.00, 'PENDING', NOW() - INTERVAL '30 minutes'), -- I kept this out of Query A's results.
(1, 1, 66.67, 2.00, 68.67, 'CANCELLED', NOW() - INTERVAL '1 hour 30 mins'),
(2, 3, 200.00, 6.00, 206.00, 'PENDING', NOW() - INTERVAL '3 hours'),       -- I included this in Query A's results.
(3, 4, 150.00, 4.50, 154.50, 'PAID', NOW() - INTERVAL '1 month'),
(1, 2, 25.00, 2.00, 27.00, 'PENDING', NOW() - INTERVAL '15 minutes'),
(2, 3, 75.00, 2.25, 77.25, 'FAILED', NOW() - INTERVAL '4 hours');