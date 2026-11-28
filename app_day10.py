from langchain_core.messages import (
    HumanMessage
)

from graph.day10_graph import (
    graph
)


def main():

    question = input(
        "Ask: "
    )

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content=question
                )
            ]
        }
    )

    print("\n")

    for msg in result[
        "messages"
    ]:
        print(msg)

        print()


if __name__ == "__main__":
    main()