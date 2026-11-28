
import os

from dotenv import load_dotenv
from groq import Groq
from prompt import build_prompt


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_sql(question, database="sample"):

    prompt = build_prompt(question, database)

    response = client.chat.completions.create(

        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.1

    )

    sql_query = response.choices[0].message.content

    if not sql_query:
        raise ValueError("AI returned an empty response.")

    sql_query = sql_query.strip()

    if sql_query.startswith("```"):

        lines = sql_query.splitlines()

        if lines[-1].strip() == "```":
            sql_query = "\n".join(lines[1:-1]).strip()

    if sql_query.upper() == "UNSUPPORTED":

        raise ValueError(
            "This question cannot be answered "
            "using the selected dataset."
        )

    return sql_query


if __name__ == "__main__":

    question = input("Enter your question: ")

    sql = generate_sql(question, "olist")

    print("\nGenerated SQL:")

    print(sql)
