
import sqlite3
import time

from database_manager import (
    get_connection,
    get_allowed_tables
)


MAX_ROWS = 1000
TIME_LIMIT = 5


ALLOWED_FUNCTIONS = {
    "count", "sum", "avg", "min", "max",
    "round", "abs", "coalesce", "ifnull",
    "lower", "upper", "length", "substr",
    "trim", "date", "strftime", "total",
    "group_concat", "like", "julianday",
    "datetime", "replace", "nullif",
    "cast"
}


def create_authorizer(allowed_tables):

    def authorize(action, arg1, arg2, database, source):

        if action == sqlite3.SQLITE_SELECT:
            return sqlite3.SQLITE_OK

        if action == sqlite3.SQLITE_READ:

            if arg1 in allowed_tables:

                if database == "main":
                    return sqlite3.SQLITE_OK

                if database is None and arg2 == "":
                    return sqlite3.SQLITE_OK

        if action == sqlite3.SQLITE_FUNCTION:

            if (arg2 or "").lower() in ALLOWED_FUNCTIONS:
                return sqlite3.SQLITE_OK

        return sqlite3.SQLITE_DENY

    return authorize


def execute_query(
    sql_query,
    include_columns=False,
    database="sample"
):

    allowed_tables = get_allowed_tables(database)

    connection = get_connection(database)

    try:

        connection.execute("PRAGMA query_only = ON")

        connection.set_authorizer(
            create_authorizer(allowed_tables)
        )

        start_time = time.monotonic()

        def check_timeout():

            elapsed = time.monotonic() - start_time

            if elapsed > TIME_LIMIT:
                return 1

            return 0

        connection.set_progress_handler(
            check_timeout,
            1000
        )

        cursor = connection.cursor()

        cursor.execute(sql_query)

        columns = [
            column[0]
            for column in cursor.description
        ]

        results = cursor.fetchmany(MAX_ROWS + 1)

        if len(results) > MAX_ROWS:

            raise ValueError(
                "Result exceeds 1000 records. "
                "Please narrow your question."
            )

        if include_columns:
            return columns, results

        return results

    finally:

        connection.close()


if __name__ == "__main__":

    print("Sample database:")

    print(
        execute_query(
            "SELECT COUNT(*) FROM customers",
            database="sample"
        )
    )

    print("Olist database:")

    print(
        execute_query(
            "SELECT COUNT(*) FROM customers",
            database="olist"
        )
    )
