import sqlite3
import pandas as pd

# Connect to the SQLite database (or create a new one if it doesn't exist)
conn = sqlite3.connect('example.db')

# Create a table
create_table_query = '''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL,
        email TEXT NOT NULL
    )
'''
conn.execute(create_table_query)

# Insert data into the table
insert_data_query = "INSERT INTO users (username, email) VALUES (?, ?)"
data_to_insert = [('john_doe', 'john@example.com'), ('jane_doe', 'jane@example.com')]
conn.executemany(insert_data_query, data_to_insert)

# Commit the changes
conn.commit()

# Query the data using Pandas
query = "SELECT * FROM users"
df = pd.read_sql_query(query, conn)#, index_col='id')
print("Data from SQLite Database:")
print(df)

# if_exists='replace' will delete the table if it already exists and replace if with the dataframe
df.to_sql('users', conn, if_exists='replace', index=False)

# if_exists='append' will append the dataframe to the table leaving all existing data in place
df.to_sql('users', conn, if_exists='append', index=False)

# Close the connection
conn.close()
