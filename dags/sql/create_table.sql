CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(50) PRIMARY KEY,
    customer_name VARCHAR NOT NULL,
    address VARCHAR NOT NULL,
    birth_date DATE NOT NULL
);