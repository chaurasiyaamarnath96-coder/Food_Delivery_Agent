from langgraph.graph import (
    MessagesState
)

class SQLAgentState(MessagesState):

    sql_query: str

    sql_result: str