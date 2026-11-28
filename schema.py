
from database_manager import get_connection


def get_database_schema(database="sample"):

    connection = get_connection(database)

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT sql
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
            ORDER BY name
        """)

        tables = cursor.fetchall()

        schema = ""

        for table in tables:

            if table[0]:
                schema += table[0] + "\n\n"

        return schema

    finally:

        connection.close()


if __name__ == "__main__":

    print("SAMPLE DATABASE SCHEMA")

    print(get_database_schema("sample"))

    print("OLIST DATABASE SCHEMA")

    print(get_database_schema("olist"))
