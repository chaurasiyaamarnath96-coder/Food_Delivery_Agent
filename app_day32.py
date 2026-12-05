from langchain_core.messages import (
    HumanMessage
)

from graph.day32_graph import (
    graph
)

while True:

    q = input(
        "\nEmail Request: "
    )

    if q == "exit":
        break

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content=q
                )
            ]
        }
    )

    print(
        "\nDRAFT:\n"
    )

    print(
        result["draft"]
    )

    print(
        "\nREVIEW:\n"
    )

    print(
        result["review"]
    )

    print(
        "\nFINAL EMAIL:\n"
    )

    print(
        result["final_email"]
    )