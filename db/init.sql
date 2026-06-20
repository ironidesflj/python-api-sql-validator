-- Schema definition
CREATE TABLE IF NOT EXISTS customers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    status VARCHAR(20) DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS orders (
    id SERIAL PRIMARY KEY,
    customer_id INT REFERENCES customers(id),
    amount DECIMAL(10, 2) NOT NULL,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Seed data for SQL Dossier tests
INSERT INTO customers (name, email, status) VALUES
('Alice Smith', 'alice@example.com', 'ACTIVE'),
('Bob Jones', 'bob@example.com', 'INACTIVE'),
('Charlie Brown', 'charlie@example.com', 'ACTIVE');

-- Alice has an order, Bob does not (useful for JOIN tests)
INSERT INTO orders (customer_id, amount) VALUES
(1, 150.00),
(1, 50.00);
