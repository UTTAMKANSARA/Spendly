import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash

# Database file path (in project root)
DB_PATH = Path(__file__).parent.parent / "spendly.db"


def get_db():
    """
    Returns a SQLite connection with row_factory and foreign keys enabled.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """
    Creates all tables using CREATE TABLE IF NOT EXISTS.
    Safe to call multiple times.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT
        )
    """)

    # Create expenses table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()


def seed_db():
    """
    Inserts sample data for development.
    Checks for existing data to prevent duplicates.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Check if users table already has data
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] > 0:
        conn.close()
        return  # Data already exists, skip seeding

    # Create demo user with hashed password
    password_hash = generate_password_hash("demo123")
    cursor.execute("""
        INSERT INTO users (name, email, password_hash)
        VALUES (?, ?, ?)
    """, ("Demo User", "demo@spendly.com", password_hash))

    # Get the demo user's ID
    cursor.execute("SELECT id FROM users WHERE email = ?", ("demo@spendly.com",))
    user_id = cursor.fetchone()[0]

    # Sample expenses across all categories
    # Categories: Food, Transport, Bills, Health, Entertainment, Shopping, Other
    expenses = [
        (user_id, 45.50, "Food", "2026-04-01", "Grocery shopping"),
        (user_id, 25.00, "Transport", "2026-04-02", "Uber ride to airport"),
        (user_id, 120.00, "Bills", "2026-04-03", "Electricity bill"),
        (user_id, 35.00, "Health", "2026-04-04", "Pharmacy - vitamins"),
        (user_id, 60.00, "Entertainment", "2026-04-05", "Movie tickets and dinner"),
        (user_id, 89.99, "Shopping", "2026-04-06", "New headphones"),
        (user_id, 50.00, "Other", "2026-04-07", "Gift for friend"),
        (user_id, 15.75, "Food", "2026-04-08", "Lunch at restaurant"),
    ]

    cursor.executemany("""
        INSERT INTO expenses (user_id, amount, category, date, description)
        VALUES (?, ?, ?, ?, ?)
    """, expenses)

    conn.commit()
    conn.close()
