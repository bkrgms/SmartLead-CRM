import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(os.environ.get("CRM_DB_PATH", Path(__file__).with_name("crm.db")))


@contextmanager
def connect():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    try:
        with db:  # Commit on success, rollback on exception.
            yield db
    finally:
        db.close()


def init_db():
    with connect() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            channel TEXT NOT NULL CHECK(channel IN ('instagram', 'whatsapp')),
            external_id TEXT NOT NULL,
            UNIQUE(channel, external_id)
        );
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL REFERENCES customers(id),
            external_id TEXT NOT NULL,
            channel TEXT NOT NULL CHECK(channel IN ('instagram', 'whatsapp')),
            text TEXT NOT NULL,
            category TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'new'
                CHECK(status IN ('new', 'in_progress', 'resolved')),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(channel, external_id)
        );
        """)


def save_message(event, category):
    with connect() as db:
        db.execute("""
            INSERT INTO customers(channel, external_id) VALUES (?, ?)
            ON CONFLICT(channel, external_id) DO NOTHING
        """, (event.channel, event.sender_id))
        customer = db.execute("""
            SELECT id FROM customers WHERE channel = ? AND external_id = ?
        """, (event.channel, event.sender_id)).fetchone()
        result = db.execute("""
            INSERT INTO messages(customer_id, external_id, channel, text, category)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(channel, external_id) DO NOTHING
        """, (customer['id'], event.message_id, event.channel, event.text, category))
        return result.rowcount == 1


def list_messages():
    with connect() as db:
        rows = db.execute("""
            SELECT m.*, c.external_id AS sender_id
            FROM messages m JOIN customers c ON c.id = m.customer_id
            ORDER BY m.id DESC
        """).fetchall()
        return [dict(row) for row in rows]


def update_status(message_id, status):
    with connect() as db:
        result = db.execute("UPDATE messages SET status = ? WHERE id = ?",
                            (status, message_id))
        return result.rowcount == 1
