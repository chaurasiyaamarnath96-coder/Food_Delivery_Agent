from llms.ollama_model import (
    llm

)
from langchain_core.messages import (
    AIMessage
)
from utils.logger import log_state

def executor(state):
    log_state("executer",state)
    plan = state["plan"]

    prompt = f"""
Execute this plan.

Plan:
{plan}

Provide final answer.


"""
    response = llm.invoke(prompt)

    return {
        "result": response.content,
        "messages": [AIMessage(
            content=response.content
        )]
        
    }