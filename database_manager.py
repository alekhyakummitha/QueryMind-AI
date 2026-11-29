
import sqlite3
import streamlit as st

from pathlib import Path
from upload_database import UPLOAD_ROOT


BASE_DIR = Path(__file__).resolve().parent


DATABASES = {
    "sample": BASE_DIR / "querymind.db",
    "olist": BASE_DIR / "olist.db",
    "weather": BASE_DIR / "weather.db"
}


def get_database_path(database="sample"):

    if database == "uploaded":

        uploaded_path = st.session_state.get(
            "uploaded_database_path"
        )

        if not uploaded_path:
            raise ValueError(
                "Please upload a dataset first."
            )

        database_path = Path(uploaded_path).resolve()

        if (
            database_path.name != "uploaded.db"
            or database_path.parent.parent
            != UPLOAD_ROOT.resolve()
        ):

            raise ValueError(
                "Invalid uploaded database path."
            )

    elif database in DATABASES:

        database_path = DATABASES[database]

    else:

        raise ValueError("Unsupported database.")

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
