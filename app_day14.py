from langchain_core.messages import (
    HumanMessage
)

from graph.day14_graph import (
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
    print()
    print(
        result["messages"][-1]
    )
if __name__ == "__main__":
    main()