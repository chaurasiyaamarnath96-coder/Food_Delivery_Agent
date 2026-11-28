from langchain_core.messages import (
    HumanMessage
)

from graph.day12_graph import (
    graph
)

THREAD_ID = "amar"
def chat():
    while True:
        question = input(
            "\nYou: "
        )
        if question.lower() == "exit":
            break

        print("\nAI: ", end="")


        for msg, metadata in graph.stream(

            {
                "messages": [
                    HumanMessage(
                        content=question
                    )
                ]
            },

            config={
                "configurable": {
                    "thread_id":
                        THREAD_ID
                }
            },

            stream_mode="messages"
        ):
            content = msg.content
            if isinstance(content, list):
                for part in content:
                    if (
                        isinstance(part,dict)
                        and "text" in part
                    ):
                        print(
                            part["text"],
                            end="",
                            flush=True
                        )

            elif isinstance(content, str):
                print(
                    content,
                    end="",
                    flush=True
                )


if __name__ == "__main__":

    chat()                