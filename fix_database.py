import sqlite3

# Fix the database schema
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Drop the old table
cursor.execute("DROP TABLE IF EXISTS users")

# Create new table with correct schema
cursor.execute('''
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        domain TEXT NOT NULL,
        password TEXT NOT NULL
    )
''')

conn.commit()
conn.close()

print("✅ Database fixed successfully! Table recreated with 'name' column.")
