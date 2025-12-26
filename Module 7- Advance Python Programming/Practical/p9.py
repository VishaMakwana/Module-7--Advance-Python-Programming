import sqlite3

# Step 1: Connect to database
conn = sqlite3.connect("test.db")
cursor = conn.cursor()

# Step 2: Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER
)
""")

# Step 3: Insert data
cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Vishal", 21))
conn.commit()  # Save changes

# Step 4: Fetch data
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

print("Student Records:")
for row in rows:
    print(row)

# Close connection
conn.close()
