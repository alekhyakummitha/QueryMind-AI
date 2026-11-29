
from typing import Literal

from mcp.server.fastmcp import FastMCP

from schema import get_database_schema
from agent_tools import database_summary_tool
from validator import validate_sql
from query import execute_query
from retriever import retrieve_knowledge


mcp = FastMCP("QueryMind AI")


DatabaseName = Literal[
    "sample",
    "olist",
    "weather"
]


def check_database(database):

    allowed_databases = {
        "sample",
        "olist",
        "weather"
    }

    if database not in allowed_databases:

        raise ValueError(
            "Unsupported database."
        )


@mcp.tool()
def list_databases() -> list[str]:
    """List supported QueryMind databases."""

    return [
        "sample",
        "olist",
        "weather"
    ]


@mcp.tool()
def inspect_schema(
    database: DatabaseName = "sample"
) -> str:
    """Retrieve the selected database schema."""

    check_database(database)

    return get_database_schema(database)


@mcp.tool()
def summarize_database(
    database: DatabaseName = "sample"
) -> dict:
    """Return available tables and record counts."""

    check_database(database)

    return database_summary_tool(
        "",
        database
    )


@mcp.tool()
def run_read_only_query(
    sql: str,
    database: DatabaseName = "sample"
) -> dict:
    """Execute a validated read-only SQLite SELECT query."""

    check_database(database)

    if not validate_sql(sql, database):

        return {
            "success": False,
            "message": "Invalid or unsafe SQL query."
        }

    try:

        columns, results = execute_query(
            sql,
            include_columns=True,
            database=database
        )

        return {
            "success": True,
            "columns": columns,
            "results": [
                list(row)
                for row in results
            ],
            "record_count": len(results)
        }

    except Exception as error:

        return {
            "success": False,
            "message": str(error)
        }


@mcp.tool()
def search_business_knowledge(
    question: str,
    database: DatabaseName = "sample"
) -> list[dict]:
    """Retrieve relevant business rules and definitions."""

    check_database(database)

    return retrieve_knowledge(
        question,
        database,
        top_k=3
    )


if __name__ == "__main__":

    mcp.run(transport="stdio")
