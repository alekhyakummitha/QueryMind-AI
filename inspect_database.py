
import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATABASE_NAME = BASE_DIR / "olist.db"


def inspect_database():

    connection = sqlite3.connect(
        DATABASE_NAME.as_uri() + "?mode=ro",
        uri=True
    )

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            ORDER BY name
        """)

        tables = cursor.fetchall()

        total_records = 0

        print("OLIST DATABASE INSPECTION")
        print("=" * 50)

        for table in tables:

            table_name = table[0]

            cursor.execute(
                f'SELECT COUNT(*) FROM "{table_name}"'
            )

            record_count = cursor.fetchone()[0]

            total_records += record_count

            print(f"\nTable: {table_name}")
            print(f"Records: {record_count:,}")

            cursor.execute(
                f'PRAGMA table_info("{table_name}")'
            )

            columns = cursor.fetchall()

            print("Columns:")

            for column in columns:

                print(
                    f"  {column[1]} - {column[2]}"
                )

        print("\n" + "=" * 50)

        print(f"Total tables: {len(tables)}")

        print(f"Total records: {total_records:,}")

    finally:

        connection.close()


if __name__ == "__main__":

    inspect_database()
