
import sqlite3

from llm import generate_sql
from validator import validate_sql
from query import execute_query


def ask_database(question):

    sql_query = generate_sql(question)

    print("\nGenerated SQL:")
    print(sql_query)

    if not validate_sql(sql_query):
        print("\nQuery rejected: Invalid or unsafe SQL.")
        return

    try:
        results = execute_query(sql_query)

        print("\nQuery Results:")

        if not results:
            print("No records found.")
        else:
            for row in results:
                print(row)

    except sqlite3.Error as error:
        print("Database error:", error)


if __name__ == "__main__":

    print("Welcome to QueryMind AI!")

    while True:

        question = input("\nAsk your database: ")

        if question.strip().lower() == "exit":
            print("Thank you for using QueryMind AI!")
            break

        if not question.strip():
            print("Please enter a question.")
            continue

        try:
            ask_database(question)

        except Exception as error:
            print("Application error:", error)
