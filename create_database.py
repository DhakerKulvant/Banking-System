import sqlite3

# Connect to SQLite database (this will create the database if it doesn't exist)
conn = sqlite3.connect('bank.db')

# Create a cursor object to execute SQL statements
cursor = conn.cursor()

# Create a table
# cursor.execute('''
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         username TEXT NOT NULL,
#         email TEXT NOT NULL
#     )
# ''')

# Commit the changes and close the connection
conn.commit()
conn.close()
