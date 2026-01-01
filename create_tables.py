# database table for user in our database bank.db
import sqlite3

# Connect to the SQLite database (creates a new database if it doesn't exist)
connection = sqlite3.connect('bank.db')

# Create a cursor object to execute SQL queries
cursor = connection.cursor()

try:
    create_table_query = '''
                        CREATE TABLE IF NOT EXISTS Historyy (
                            s_no INTEGER PRIMARY KEY AUTOINCREMENT,
                            Paid_to INTEGER NOT NULL,
                            amountt INTEGER  NOT NULL,
                            Received_from INTEGER NOT NULL,
                            amount INTEGER  NOT NULL,
                            date DATE  NOT NULL,
                            accountN INTEGER NOT NULL
                        )
                        '''


    cursor.execute(create_table_query)

    # Commit the changes
    connection.commit()

    print("Table created successfully")
except Exception as e:
    print(f"Error: {e}")
finally:
    # Close the cursor and connection
    cursor.close()
    connection.close()
