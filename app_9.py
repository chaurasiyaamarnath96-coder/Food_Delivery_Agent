from graph.day9_graph import (
    graph
)


def main():

    print(
        "\n=== DAY 9 AGENT ===\n"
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

    print()

    print(
        result["ai_response"]
    )


if __name__ == "__main__":
    main()