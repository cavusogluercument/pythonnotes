"""SQLite with parameterized queries."""
import sqlite3
from contextlib import closing

if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as connection:
        with connection:
            connection.execute("CREATE TABLE students (name TEXT, score INTEGER)")
            connection.execute("INSERT INTO students VALUES (?, ?)", ("Ada", 90))
        print(connection.execute("SELECT * FROM students").fetchall())
