from llms.ollama_model import (
    llm
)

from langchain_core.messages import (
    AIMessage
)


def assistant(state):

    profile = (
        state["user_profile"]
    )

    question = (
        state["messages"][-1]
        .content
    )

    prompt = f"""
You are a helpful assistant.

User Profile:

{profile}

Question:

{question}

Use profile information
when helpful.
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