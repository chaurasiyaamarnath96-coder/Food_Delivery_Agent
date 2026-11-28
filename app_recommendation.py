from graph.recommendation_graph import graph


def main():

    print("\n=== FOOD RECOMMENDATION AGENT ===\n")

    try:
        print(
            graph.get_graph().draw_ascii()
        )
    except Exception:
        pass

    user_input = input(
        "\nWhat would you like to eat? "
    )

    result = graph.invoke(
        {
            "user_input": user_input
        }
    )

    print("\n=== RECOMMENDATION ===\n")

    print(
        result["recommendations"]
    )


if __name__ == "__main__":
    main()