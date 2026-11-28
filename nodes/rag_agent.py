from llms.ollama_model import (
    llm
)
import time
def rag_answer(state):
    start = time.time()
    question = (
        state["messages"][-1].content
    )
    context = state["context"]

    prompt = f"""
You are helpful assistant.

Use ONLY the provided context.

Context:
{context}

Question:
{question}

"""
    response = (
        llm.invoke(
            prompt
        )
    )
    print(
        f"Generation Time: {time.time()-start:.2f}s"
    )
    return {
        "messages": response
    }