"""
database.py
-----------
Creates and manages the SQLite database for storing search history.
"""

import sqlite3
from datetime import datetime


DB_FILE = "shopping_history.db"


def init_db():
    """Create the search_history table if it does not already exist."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS search_history (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            budget    TEXT    NOT NULL,
            products  TEXT    NOT NULL,
            recommendation TEXT NOT NULL,
            timestamp TEXT    NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_search(budget: str, products: str, recommendation: str):
    """Save a completed search to the database."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO search_history (budget, products, recommendation, timestamp)
        VALUES (?, ?, ?, ?)
    """, (budget, products, recommendation, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()


def get_history(limit: int = 10):
    """Retrieve the most recent searches (newest first)."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, budget, products, recommendation, timestamp
        FROM search_history
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows


def clear_history():
    """Delete all rows from search_history."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM search_history")
    conn.commit()
    conn.close()
