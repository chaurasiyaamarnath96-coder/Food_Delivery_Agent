import sqlite3

conn = sqlite3.connect('business.db')

cursor = conn.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY,
        name TEXT,
        city TEXT,
        orders INTEGER
    )
    """
)

cursor.execute(
    """
    INSERT INTO customers (name, city, orders) VALUES
        ('Alice', 'New York', 5),
        ('Bob', 'Los Angeles', 3),
        ('Charlie', 'Chicago', 8)
    """
)

conn.commit()

conn.close()

print("Database setup complete and sample data inserted.")  
