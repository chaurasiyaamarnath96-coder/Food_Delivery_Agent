import sqlite3

from langchain_core.tools import (
    tool
)

@tool

def query_database(sql_query: str):
    """
    Execute a SQL query on business database.
    
    """

    conn = sqlite3.connect(
        "business.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        sql_query
    )

    results = cursor.fetchall()

    conn.close()

    return str(results)

