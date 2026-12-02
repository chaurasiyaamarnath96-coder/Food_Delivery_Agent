from llms.ollama_model import (
    llm
)


def extract_preferences(
    message
):

    prompt = f"""
Extract user preferences.

Message:

{message}

Return ONLY JSON.

Example:

{{
    "food_preference":"spicy"
}}

If no preference exists:

{{
}}
"""

    response = llm.invoke(
        prompt
    )

    return response.content
