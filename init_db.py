import sqlite3

connection = sqlite3.connect("escape.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS room (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    genre TEXT NOT NULL,
    horror INTEGER,
    live_actor INTEGER
)
""")

cursor.execute("DELETE FROM room")

rooms = [
    ("Da Vinci", "Adventure", 0, 0),
    ("School of Magic", "Fantasy", 0, 1),
    ("Mission Belvedere", "Action", 0, 0),
    ("The Nun", "Supernatural", 1, 1),
    ("The Unknown", "Thriller", 1, 1)
]

cursor.executemany("""
INSERT INTO room (name, genre, horror, live_actor)
VALUES (?, ?, ?, ?)
""", rooms)

connection.commit()
connection.close()

print("Datenbank wurde erstellt und befüllt.")
