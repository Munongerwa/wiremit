-- I use an ENUM to limit transfers to the supported statuses.
-- This prevents misspelled or otherwise invalid statuses from being stored.
CREATE TYPE transfer_status AS ENUM ('PENDING', 'PAID', 'FAILED', 'CANCELLED');

-- Customers table
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,               -- I use SERIAL for generated IDs and PRIMARY KEY for uniqueness.
    name VARCHAR(100) NOT NULL,          -- I limit names to 100 characters and require a value.
    email VARCHAR(100) UNIQUE NOT NULL   -- I require each customer to have a unique email.
);

-- Recipients table
CREATE TABLE recipients (
    id SERIAL PRIMARY KEY,
    -- I link each recipient to a customer and remove their recipients if that customer is deleted.
    customer_id INT NOT NULL REFERENCES customers(id) ON DELETE CASCADE, 
    name VARCHAR(100) NOT NULL,
    account_number VARCHAR(50) NOT NULL
);

-- Transfers table
CREATE TABLE transfers (
    id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES customers(id) ON DELETE CASCADE,
    recipient_id INT NOT NULL REFERENCES recipients(id) ON DELETE CASCADE,
    -- I store amounts with two decimal places and enforce the allowed range in the database.
    amount NUMERIC(10, 2) NOT NULL CHECK (amount >= 10.00 AND amount <= 1000.00),
    fee NUMERIC(10, 2) NOT NULL,
    total NUMERIC(10, 2) NOT NULL,
    -- I use the custom ENUM and default new transfers to PENDING.
    status transfer_status DEFAULT 'PENDING', 
    -- I let the database record when each row is created.
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
);