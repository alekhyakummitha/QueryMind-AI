
import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


DATABASES = {
    "sample": BASE_DIR / "querymind.db",
    "olist": BASE_DIR / "olist.db"
}


def get_database_path(database="sample"):

    if database not in DATABASES:
        raise ValueError("Unsupported database.")

    database_path = DATABASES[database]

    if not database_path.is_file():
        raise FileNotFoundError(
            f"Database not found: {database_path.name}"
        )

    return database_path


def get_connection(database="sample"):

    database_path = get_database_path(database)

    connection = sqlite3.connect(
        database_path.as_uri() + "?mode=ro",
        uri=True
    )

    return connection


def get_allowed_tables(database="sample"):

    connection = get_connection(database)

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
            ORDER BY name
        """)

        tables = cursor.fetchall()

        return {table[0] for table in tables}

    finally:

        connection.close()


if __name__ == "__main__":

    for database in DATABASES:

        print(f"\nDatabase: {database}")

        print("Available tables:")

        for table in sorted(
            get_allowed_tables(database)
        ):
            print(table)
