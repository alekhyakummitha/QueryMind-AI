
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_NAME = BASE_DIR / "olist.db"


def validate_data():

    connection = sqlite3.connect(
        DATABASE_NAME.as_uri() + "?mode=ro",
        uri=True
    )

    checks = {
        "Duplicate customer IDs": """
            SELECT COUNT(*) - COUNT(DISTINCT customer_id)
            FROM customers
        """,

        "Duplicate order IDs": """
            SELECT COUNT(*) - COUNT(DISTINCT order_id)
            FROM orders
        """,

        "Duplicate product IDs": """
            SELECT COUNT(*) - COUNT(DISTINCT product_id)
            FROM products
        """,

        "Orders without valid customers": """
            SELECT COUNT(*)
            FROM orders o
            LEFT JOIN customers c
            ON o.customer_id = c.customer_id
            WHERE c.customer_id IS NULL
        """,

        "Order items without valid products": """
            SELECT COUNT(*)
            FROM order_items oi
            LEFT JOIN products p
            ON oi.product_id = p.product_id
            WHERE p.product_id IS NULL
        """,

        "Order items without valid orders": """
            SELECT COUNT(*)
            FROM order_items oi
            LEFT JOIN orders o
            ON oi.order_id = o.order_id
            WHERE o.order_id IS NULL
        """,

        "Negative product prices": """
            SELECT COUNT(*)
            FROM order_items
            WHERE price < 0
        """,

        "Missing product categories": """
            SELECT COUNT(*)
            FROM products
            WHERE product_category_name IS NULL
        """
    }

    try:

        cursor = connection.cursor()

        print("DATA QUALITY REPORT")
        print("=" * 50)

        for check_name, sql_query in checks.items():

            cursor.execute(sql_query)

            result = cursor.fetchone()[0]

            status = "PASS" if result == 0 else "REVIEW"

            print(f"{check_name}: {result} [{status}]")

    finally:

        connection.close()


if __name__ == "__main__":

    validate_data()
