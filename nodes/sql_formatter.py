from llms.ollama_model import (
    llm
)

from langchain_core.messages import (
    AIMessage
)


def sql_formatter(state):

    prompt = f"""
You are a business assistant.

Question:

{state["messages"][-1].content}

Database Result:

{state["sql_result"]}

Format the data nicely.

Use bullet points.

Do not explain how databases work.

Return only the answer.
"""

    response = llm.invoke(
        prompt
    )

    return {
        "messages": [
            AIMessage(
                content=response.content
            )
        ]
    }