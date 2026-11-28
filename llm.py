
import os
from dotenv import load_dotenv
from groq import Groq
from prompt import build_prompt


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_sql(question):

    prompt = build_prompt(question)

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

    return sql_query.strip()


if __name__ == "__main__":
    question = input("Enter your question: ")

    sql = generate_sql(question)

    print("\nGenerated SQL:")
    print(sql)
