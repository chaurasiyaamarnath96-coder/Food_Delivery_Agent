from tools.sql_tool import (
    query_database
)


def sql_executor(state):

    result = (
        query_database.invoke(
            {
                "sql_query":
                    state["sql_query"]
            }
        )
    )

    return {
        "sql_result":
            result
    }