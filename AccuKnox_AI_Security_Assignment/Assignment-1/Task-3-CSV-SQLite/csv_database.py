import csv
import sqlite3

rows = [
    ["name", "email"],
    ["Karthik", "karthik@gmail.com"],
    ["Divya", "divya@gmail.com"],
    ["Suresh", "suresh@gmail.com"]
]

with open("users.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

connection = sqlite3.connect("users.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT
)
""")

with open("users.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["name"]
        email = row["email"]

        cursor.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (name, email)
        )

connection.commit()

cursor.execute("SELECT * FROM users")

users = cursor.fetchall()

print("User Details:")

for user in users:
    print(user)

connection.close()
