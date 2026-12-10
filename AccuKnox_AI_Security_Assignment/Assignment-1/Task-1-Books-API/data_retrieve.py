
import requests
import sqlite3

url = "https://openlibrary.org/search.json?q=test"
response = requests.get(url)
data = response.json()

connection = sqlite3.connect("books.db")
cursor = connection.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS books("title" TEXT, "author" TEXT, publication_year INTEGER)""")

for book in data["docs"][:40]:
    title = book.get("title","Unknown")
    authors = book.get("author_name",["Unknown"])
    all_authors = ", ".join(authors) if authors else "Unknown"
    years = book.get("first_publish_year")
    year = years if years else None

    cursor.execute("INSERT INTO books VALUES (?,?,?)", (title, all_authors, year))
connection.commit()

cursor.execute("SELECT title, author, publication_year FROM books")
books = cursor.fetchall()

for book in books:
    print("Title:", book[0])
    print("Authors:", book[1])
    print("Publication_Year:", book[2])
    print("-------------------------------------------------")
connection.close()