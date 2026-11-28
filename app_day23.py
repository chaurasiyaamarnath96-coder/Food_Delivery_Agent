from langchain_core.messages import (
    HumanMessage
)

from graph.day23_graph import (
    graph
)


def main():

    while True:

        question = input(
            "\nGoal: "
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
            "\nPLAN:\n"
        )

        print(
            result["plan"]
        )

        print(
            "\nRESULT:\n"
        )

        print(
            result["result"]
        )


if __name__ == "__main__":
    main()