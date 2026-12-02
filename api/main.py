from fastapi import FastAPI
from pydantic import BaseModel
from graph.day27_graph import (
    graph
)
from langchain_core.messages import (
    HumanMessage
)
app = FastAPI()

@app.get("/")

def home():

    return {
        "messages":
        "Food Delivery Agent Running"
    }

class ChatRequest(
    BaseModel
):
    message: str


@app.post("/chat")

def chat(
    request: ChatRequest
):
    result = graph.invoke(
        {
        "messages": [
            HumanMessage(
            content = request.message
        )]
        }
    )
    return {
        "response": result["messages"][-1].content
    }