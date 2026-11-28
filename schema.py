
import sqlite3


def get_database_schema():
    connection = sqlite3.connect(
        "file:querymind.db?mode=ro",
        uri=True
    )

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT sql
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
        """)

        tables = cursor.fetchall()

        schema = ""

        for table in tables:
            schema += table[0] + "\n\n"

        return schema

    finally:
        connection.close()


if __name__ == "__main__":
    print(get_database_schema())
