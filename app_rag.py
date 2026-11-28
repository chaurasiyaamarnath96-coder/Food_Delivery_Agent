from langchain_core.messages import (
    HumanMessage
)

from graph.rag_graph import (
    graph
)


def main():

    while True:

        question = input(
            "\nYou: "
        )

        if question.lower() == "exit":
            break

        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(
                        content=question
                    )
                ]
            }
        )

        print(
            "\nAI:",
            result["messages"][-1].content
        )


if __name__ == "__main__":
    main()