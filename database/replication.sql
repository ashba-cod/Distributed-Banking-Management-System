CREATE TABLE IF NOT EXISTS replicated_customers (
    customer_id INTEGER,
    full_name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    branch_name VARCHAR(50),
    source_database VARCHAR(50),
    replicated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (source_database, customer_id)
);