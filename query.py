
import sqlite3


def execute_query(sql_query):
    connection = sqlite3.connect(
        "file:querymind.db?mode=ro",
        uri=True
    )

    try:
        cursor = connection.cursor()
        cursor.execute(sql_query)
        results = cursor.fetchall()
        return results

    finally:
        connection.close()


if __name__ == "__main__":
    results = execute_query("SELECT * FROM customers")

    for row in results:
        print(row)
