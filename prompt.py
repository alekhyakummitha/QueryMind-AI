
from schema import get_database_schema


def build_prompt(question):

    schema = get_database_schema()

    prompt = f"""
You are an expert SQLite query generator.

Database schema:
{schema}

Instructions:
1. Generate a valid SQLite SELECT query.
2. Use only the provided tables and columns.
3. Never generate INSERT, UPDATE, DELETE,
   DROP or ALTER statements.
4. Return only the SQL query.
5. Do not include explanations or markdown.

User question:
{question}
"""

    return prompt


if __name__ == "__main__":
    question = input("Enter your question: ")
    print(build_prompt(question))
