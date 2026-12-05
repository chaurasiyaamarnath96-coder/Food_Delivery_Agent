from llms.ollama_model import llm


def email_writer(state):

    request = (
        state["messages"][-1].content
    )

    prompt = f"""
Write a professional email.

Request:
{request}

Return only the email.
"""

    response = llm.invoke(prompt)

    return {
        "draft": response.content}