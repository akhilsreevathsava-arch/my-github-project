"""SQLite connection helper for the Git lab application."""
import sqlite3

def connect_database(path="tasks.db"):
    connection = sqlite3.connect(path)
    connection.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL)")
    connection.commit()
    return connection
