
import sqlite3
import time

from llm import generate_sql
from validator import validate_sql
from query import execute_query


MAX_ATTEMPTS = 3


def run_agent(question, database="sample"):

    if not isinstance(question, str) or not question.strip():

        raise ValueError("Please enter a valid question.")

    start_time = time.perf_counter()

    attempts = []

    feedback = ""

    for attempt in range(1, MAX_ATTEMPTS + 1):

        print(f"Agent attempt {attempt}")

        if feedback:

            agent_question = f"""
Original question:
{question}

Previous attempt failed.

Feedback:
{feedback}

Generate a corrected, safe SELECT query
using the available database schema.
"""

        else:

            agent_question = question

        sql_query = generate_sql(
            agent_question,
            database
        )

        # Security validation

        if not validate_sql(sql_query, database):

            feedback = (
                "The generated SQL failed security "
                "or syntax validation."
            )

            attempts.append({
                "attempt": attempt,
                "sql": sql_query,
                "status": "validation_failed",
                "feedback": feedback
            })

            continue

        # Query execution

        try:

            columns, results = execute_query(
                sql_query,
                include_columns=True,
                database=database
            )

            attempts.append({
                "attempt": attempt,
                "sql": sql_query,
                "status": "success"
            })

            return {
                "success": True,
                "sql": sql_query,
                "columns": columns,
                "results": results,
                "attempts": attempts,
                "execution_time": (
                    time.perf_counter() - start_time
                )
            }

        except (sqlite3.Error, ValueError) as error:

            feedback = str(error)

            attempts.append({
                "attempt": attempt,
                "sql": sql_query,
                "status": "execution_failed",
                "feedback": feedback
            })

    return {
        "success": False,
        "message": (
            "The agent could not generate "
            "a valid query within three attempts."
        ),
        "attempts": attempts,
        "execution_time": (
            time.perf_counter() - start_time
        )
    }


if __name__ == "__main__":

    question = input("Ask QueryMind Agent: ")

    try:

        response = run_agent(
            question,
            database="sample"
        )

        print("\nAgent response:")

        print(response)

    except Exception as error:

        print(f"Agent error: {error}")
