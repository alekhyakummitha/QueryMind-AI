
import sqlglot
from sqlglot import exp
from database_manager import get_allowed_tables


def validate_sql(sql_query, database="sample"):

    if not isinstance(sql_query, str):
        return False

    if not sql_query.strip():
        return False

    if len(sql_query) > 10000:
        return False

    allowed_tables = get_allowed_tables(database)

    try:

        statements = sqlglot.parse(
            sql_query,
            read="sqlite"
        )

        if len(statements) != 1:
            return False

        statement = statements[0]

        if not isinstance(statement, exp.Select):
            return False

        forbidden_types = (
            exp.Insert,
            exp.Update,
            exp.Delete,
            exp.Drop,
            exp.Create,
            exp.Alter,
            exp.Command
        )

        for node in statement.walk():

            if isinstance(node, forbidden_types):
                return False

        tables = list(statement.find_all(exp.Table))

        if not tables:
            return False

        for table in tables:

            if table.name.lower() not in allowed_tables:
                return False

            if table.db and table.db.lower() != "main":
                return False

            if table.catalog:
                return False

        return True

    except sqlglot.errors.ParseError:

        return False
