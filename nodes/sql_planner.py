from llms.ollama_model import (
    llm
)


def sql_planner(state):

    question = (
        state["messages"][-1]
        .content
    )

    prompt = f"""
You are a SQL expert.

Table:

customers(
id,
name,
city,
orders
)

Convert question into SQL.

Question:

{question}

Return ONLY raw SQL.

Do Not use:
```sql
"""

    response = llm.invoke(
        prompt
    )
    sql_query = (
    response.content
    .replace("```sql", "")
    .replace("```", "")
    .strip()
    )

    return {
        "sql_query":
            response.content
    }