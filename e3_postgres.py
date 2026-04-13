import psycopg2

# Replace these values with your PostgreSQL database connection details
dbname = "your_database_name"
user = "your_username"
password = "your_password"
host = "your_host"
port = "your_port"

# Connect to the PostgreSQL database
conn = psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port)

# Create a cursor object to execute SQL commands
cursor = conn.cursor()

# Create a table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR NOT NULL,
        email VARCHAR NOT NULL
    )
''')

# Insert data into the table
cursor.execute("INSERT INTO users (username, email) VALUES (%s, %s)", ('john_doe', 'john@example.com'))
cursor.execute("INSERT INTO users (username, email) VALUES (%s, %s)", ('jane_doe', 'jane@example.com'))

# Commit the changes
conn.commit()

# Query the data
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()
for user in users:
    print(user)

# Close the connection
conn.close()
