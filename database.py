import sqlite3
from datetime import datetime

DB_NAME = "finance_tracker.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kind TEXT NOT NULL,
            symbol TEXT NOT NULL,
            shares REAL NOT NULL,
            price REAL NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def add_transaction_to_db(kind, symbol, shares, price):
    conn = get_connection()
    cursor = conn.cursor()

    timestamp = datetime.now().isoformat(timespec="seconds")

    cursor.execute("""
        INSERT INTO transactions (kind, symbol, shares, price, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (kind, symbol, shares, price, timestamp))

    conn.commit()
    conn.close()

def load_transactions_from_db(Transaction):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT kind, symbol, shares, price, timestamp
        FROM transactions
        ORDER BY timestamp
        """)

    rows = cursor.fetchall()
    conn.close

    transactions = []

    for row in rows:
        kind, symbol, shares, price, timestamp = row
        transaction = Transaction(kind, symbol, shares, price, timestamp)
        transactions.append(transaction)

    return transactions

def transaction_already_exists(kind, symbol, shares, price, timestamp):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM transactions
        WHERE kind = ?
            AND symbol = ?
            AND shares = ?
            AND price = ?
            AND timestamp = ?
            """, (kind, symbol, shares, price, timestamp))

    count = cursor.fetchone()[0]

    conn.close()

    return count > 0

def add_existing_transaction_to_db(kind, symbol, shares, price, timestamp):
    if transaction_already_exists(kind, symbol, shares, price, timestamp):
        return

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions (kind, symbol, shares, price, timestamp)
        VALUES (?, ?, ?, ?, ?)
        """, (kind, symbol, shares, price, timestamp))

    conn.commit()
    conn.close()
