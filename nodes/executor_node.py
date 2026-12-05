from llms.ollama_model import llm
from langchain_core.messages import (
    AIMessage
)


def executor(state):

    question = (
        state["messages"][-1].content
    )

    profile = (
        state["user_profile"]
    )

    context = (
        state["context"]
    )

    plan = (
        state["plan"]
    )

    prompt = f"""
Execute the task.

User Profile:

{profile}

Retrieved Context:

{context}

Plan:

{plan}

User Request:

{question}

Generate final answer.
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