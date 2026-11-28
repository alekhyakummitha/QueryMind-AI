
import sqlite3
import time
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATABASE_NAME = BASE_DIR / "olist.db"


INDEXES = {
    "idx_customers_id":
        "customers(customer_id)",

    "idx_customers_city":
        "customers(customer_city)",

    "idx_orders_id":
        "orders(order_id)",

    "idx_orders_customer":
        "orders(customer_id)",

    "idx_orders_status":
        "orders(order_status)",

    "idx_orders_date":
        "orders(order_purchase_timestamp)",

    "idx_products_id":
        "products(product_id)",

    "idx_products_category":
        "products(product_category_name)",

    "idx_items_order":
        "order_items(order_id)",

    "idx_items_product":
        "order_items(product_id)",

    "idx_items_seller":
        "order_items(seller_id)",

    "idx_payments_order":
        "payments(order_id)",

    "idx_reviews_order":
        "reviews(order_id)",

    "idx_sellers_id":
        "sellers(seller_id)"
}


def benchmark(connection):

    query = """
        SELECT COUNT(*)
        FROM orders
        WHERE order_status = 'delivered'
    """

    start_time = time.perf_counter()

    cursor = connection.execute(query)

    result = cursor.fetchone()[0]

    elapsed_time = time.perf_counter() - start_time

    print(f"Delivered orders: {result:,}")
    print(f"Execution time: {elapsed_time:.6f} seconds")

    print("Query execution plan:")

    for row in connection.execute(
        "EXPLAIN QUERY PLAN " + query
    ):
        print(row[3])

    return elapsed_time


def optimize_database():

    connection = sqlite3.connect(
        DATABASE_NAME.as_uri() + "?mode=rw",
        uri=True
    )

    try:

        print("BEFORE OPTIMIZATION")

        before = benchmark(connection)

        print("\nCREATING INDEXES")

        for index_name, definition in INDEXES.items():

            connection.execute(
                f"CREATE INDEX IF NOT EXISTS "
                f"{index_name} ON {definition}"
            )

            print(f"Created or verified: {index_name}")

        connection.execute("ANALYZE")

        connection.commit()

        print("\nAFTER OPTIMIZATION")

        after = benchmark(connection)

        if before > 0:

            improvement = (
                (before - after) / before
            ) * 100

            print(
                f"\nExecution time reduction: "
                f"{improvement:.2f}%"
            )

        print("\nDatabase optimization completed!")

    finally:

        connection.close()


if __name__ == "__main__":

    optimize_database()
