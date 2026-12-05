from llms.ollama_model import (
    llm
)

from langchain_core.messages import (
    AIMessage
)


def writer(state):

    plan = state["plan"]

    critique = (
        state["critique"]
    )

    prompt = f"""
Create the best possible answer.

Original Plan:

{plan}

Critique:

{critique}

Produce improved version.
"""

    response = llm.invoke(
        prompt
    )

    return {

        "final_answer":
            response.content,

        "messages": [
            AIMessage(
                content=response.content
            )
        ]
    }