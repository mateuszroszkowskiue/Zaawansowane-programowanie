import sqlite3

DB_FILE = "queue.db"


def connect():
    return sqlite3.connect(DB_FILE)
