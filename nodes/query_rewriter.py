from llms.ollama_model import llm

def rewrite_query(state):

    messages = state["messages"]

    prompt = f"""
Given the conversation,
rewrite the latest question to be fully self-contained and clear, so that it can be answered without any additional context.

Conversation:

{messages}

Return only the rewritten question.

"""

    response = llm.invoke(
        prompt
    )

    return {
        "rewritten_query": response.content
    }