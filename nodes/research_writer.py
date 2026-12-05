from llms.ollama_model import (
    llm
)

from langchain_core.messages import (
    AIMessage
)


def researcher_writer(state):

    question = (
        state["messages"][-1]
        .content
    )

    analysis = (
        state["analysis"]
    )

    prompt = f"""
Question:

{question}

Analysis:

{analysis}

Write a final research summary.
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