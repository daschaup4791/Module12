import sqlite3

with sqlite3.connect('example.db') as conn:
  cursor = conn.cursor()

  # Insert data
  cursor.execute("INSERT INTO users (username, email) VALUES (?, ?)", ('Jane Doe', 'jd@example.com'))

  # Query data before commit
  cursor.execute("SELECT * FROM users")
  before_commit = cursor.fetchall()
  print("Before commit:", before_commit)

  # Commit the changes
  # conn.commit()  # Uncomment this line to commit the changes
  # conn.rollback()  # Uncomment this line to rollback the changes

  # Query data after commit
  cursor.execute("SELECT * FROM users")
  after_commit = cursor.fetchall()
  print("After commit:", after_commit)
