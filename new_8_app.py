from graph.day8_graph import (
    graph
)


def main():

    print(
        "\n=== FOOD AI AGENT ===\n"
    )

    user_input = input(
        "Ask something: "
    )

    result = graph.invoke(
        {
            "user_input":
                user_input
        }
    )

    print("\nANSWER:\n")

    print(
        result["answer"]
    )


if __name__ == "__main__":
    main()