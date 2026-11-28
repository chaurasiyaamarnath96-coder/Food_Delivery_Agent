from langchain_core.messages import (
    HumanMessage
)

from graph.day17_graph import (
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

        print()

        print(
            "AI:",
            result["messages"][-1].content
        )


if __name__ == "__main__":
    main()