from llms.ollama_model import llm

from langchain_core.messages import (
    AIMessage
)


def email_improver(state):

    draft = state["draft"]

    review = state["review"]

    prompt = f"""
Improve this email.

Original Email:

{draft}

Review Notes:

{review}

Generate final email.
"""

    response = llm.invoke(
        prompt
    )

    return {

        "final_email":
            response.content,

        "messages": [
            AIMessage(
                content=response.content
            )
        ]
    }