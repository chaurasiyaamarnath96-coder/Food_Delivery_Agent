from langgraph.checkpoint.sqlite import (
    SqliteSaver
)

memory = SqliteSaver.from_conn_string(
    "chat.db"
)

memory = memory.__enter__()