
import sqlite3
import time


MAX_ROWS = 1000
TIME_LIMIT = 3

ALLOWED_TABLES = {
    "customers",
    "products",
    "orders"
}

ALLOWED_FUNCTIONS = {
    "count", "sum", "avg", "min", "max",
    "round", "abs", "coalesce", "ifnull",
    "lower", "upper", "length", "substr",
    "trim", "date", "strftime", "total",
    "group_concat", "like"
}


def authorize(action, arg1, arg2, database, source):

    if action == sqlite3.SQLITE_SELECT:
        return sqlite3.SQLITE_OK

    if action == sqlite3.SQLITE_READ:

      if arg1 in ALLOWED_TABLES:

        if database == "main":
            return sqlite3.SQLITE_OK

        if database is None and arg2 == "":
            return sqlite3.SQLITE_OK

    if action == sqlite3.SQLITE_FUNCTION:

        if (arg2 or "").lower() in ALLOWED_FUNCTIONS:
            return sqlite3.SQLITE_OK

    return sqlite3.SQLITE_DENY


def execute_query(sql_query, include_columns=False):

    connection = sqlite3.connect(
        "file:querymind.db?mode=ro",
        uri=True
    )

    try:

        connection.execute("PRAGMA query_only = ON")

        connection.set_authorizer(authorize)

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
                "Result exceeds the maximum "
                "of 1000 records. "
                "Please narrow your question."
            )

        if include_columns:
            return columns, results

        return results

    finally:
        connection.close()


if __name__ == "__main__":

    results = execute_query(
        "SELECT * FROM customers"
    )

    for row in results:
        print(row)
