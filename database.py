
import sqlite3

# Connect to the database
connection = sqlite3.connect("querymind.db")

# Create a cursor
cursor = connection.cursor()

# Enable foreign key enforcement
cursor.execute("PRAGMA foreign_keys = ON")

# Create customers table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        city TEXT,
        email TEXT UNIQUE
    )
""")

# Create products table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT NOT NULL,
        price REAL NOT NULL CHECK(price >= 0)
    )
""")

# Create orders table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
        product_id INTEGER NOT NULL REFERENCES products(product_id),
        quantity INTEGER NOT NULL CHECK(quantity > 0),
        order_date TEXT NOT NULL
    )
""")

print("All three tables created successfully!")

# Customer data
customers = [
    (1, "Alice", "Jersey City", "alice@example.com"),
    (2, "Bob", "New York", "bob@example.com"),
    (3, "Charlie", "Boston", "charlie@example.com")
]

cursor.executemany("""
    INSERT OR IGNORE INTO customers
    (customer_id, name, city, email)
    VALUES (?, ?, ?, ?)
""", customers)

# Product data
products = [
    (101, "Laptop", "Electronics", 900.00),
    (102, "Headphones", "Accessories", 80.00),
    (103, "Monitor", "Electronics", 250.00)
]

cursor.executemany("""
    INSERT OR IGNORE INTO products
    (product_id, product_name, category, price)
    VALUES (?, ?, ?, ?)
""", products)

# Order data
orders = [
    (1, 1, 101, 2, "2026-11-01"),
    (2, 2, 102, 3, "2026-11-05"),
    (3, 1, 103, 1, "2026-11-10")
]

cursor.executemany("""
    INSERT OR IGNORE INTO orders
    (order_id, customer_id, product_id, quantity, order_date)
    VALUES (?, ?, ?, ?, ?)
""", orders)

# Save changes
connection.commit()

print("Sample data insertion completed!")

# Verify customer records
cursor.execute("SELECT COUNT(*) FROM customers")
print("Total customers:", cursor.fetchone()[0])

# Verify product records
cursor.execute("SELECT COUNT(*) FROM products")
print("Total products:", cursor.fetchone()[0])

# Verify order records
cursor.execute("SELECT COUNT(*) FROM orders")
print("Total orders:", cursor.fetchone()[0])

# Close database connection
connection.close()

print("Database connection closed successfully!")
