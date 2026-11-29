
from agent import run_agent
from schema import get_database_schema
from database_manager import get_allowed_tables
from query import execute_query


def sql_query_tool(question, database):

    return run_agent(question, database)


def schema_inspection_tool(question, database):

    schema = get_database_schema(database)

    return {
        "success": True,
        "schema": schema
    }


def database_summary_tool(question, database):

    tables = sorted(
        get_allowed_tables(database)
    )

    summary = []

    for table in tables:

        safe_table = table.replace('"', '""')

        sql = f'SELECT COUNT(*) FROM "{safe_table}"'

        records = execute_query(
            sql,
            database=database
        )[0][0]

        summary.append({
            "table": table,
            "records": records
        })

    return {
        "success": True,
        "total_tables": len(tables),
        "summary": summary
    }


TOOLS = {
    "sql_query": sql_query_tool,
    "schema_inspection": schema_inspection_tool,
    "database_summary": database_summary_tool
}
