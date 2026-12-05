def approval_node(state):

    print("\nPLAN:")
    print(state["plan"])

    choice = input(
        "\nApprove? (yes/no): "
    ).strip().lower()

    return {
        "approved":
            choice == "yes"
    }