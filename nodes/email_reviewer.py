from llms.ollama_model import llm


def email_reviewer(state):

    draft = state["draft"]

    prompt = f"""
Review this email.

Email:

{draft}

Find:

1. Grammar issues
2. Clarity issues
3. Professional tone issues
"""

    response = llm.invoke(
        prompt
    )

    return {
        "review":
            response.content
    }