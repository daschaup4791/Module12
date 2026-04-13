import sqlite3
# import os

# Connect to the SQLite database (or create a new one if it doesn't exist)
# if os.path.isfile('example.db'):
conn = sqlite3.connect('example.db')

# Create a cursor object to execute SQL commands
cursor = conn.cursor()

# Create a table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL,
        email TEXT NOT NULL
    )
''')

# Insert data into the table
insert_statement = "INSERT INTO users (username, email) VALUES (?, ?)"
# value= "'');DROP DATABASE;"
cursor.execute(insert_statement, ('john_doe', 'john@example.com'))
cursor.execute(insert_statement, ('jane_doe', 'jane@example.com'))

# Commit the changes
conn.commit()

# Query the data
print('Querying the data...')
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()
for user in users:
    print(user)

# Update data
cursor.execute("UPDATE users SET email = ? WHERE username = ?", ('new_email@example.com', 'john_doe'))
conn.commit()

# Query the updated data
print('Querying the updated data...')
cursor.execute("SELECT * FROM users")
updated_users = cursor.fetchall()
for user in updated_users:
    print(user)

# Delete data
cursor.execute("DELETE FROM users WHERE username = ?", ('jane_doe',))
conn.commit()

# Query the remaining data
print('Querying the remaining data...')
cursor.execute("SELECT * FROM users")
remaining_users = cursor.fetchall()
for user in remaining_users:
    print(user)

# Close the connection
conn.close()
