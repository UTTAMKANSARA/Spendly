#!/usr/bin/env python3
"""Seed a single random Indian user into the database."""

import sqlite3
import random
from datetime import datetime
from pathlib import Path
from werkzeug.security import generate_password_hash

# Import get_db from database module
import sys
sys.path.insert(0, str(Path(__file__).parent))
from database.db import get_db


# Common Indian first names (mixed gender, diverse regions)
FIRST_NAMES = [
    "Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Reyansh", "Ayaan", "Krishna",
    "Ishaan", "Shaurya", "Aryan", "Karan", "Rohan", "Aarush", "Diya", "Pari",
    "Aisha", "Ananya", "Saanvi", "Aditi", "Priya", "Meera", "Riya", "Neha",
    "Kavya", "Sneha", "Divya", "Rahul", "Amit", "Vikram", "Ajay", "Sanjay",
    "Pradeep", "Suresh", "Rajesh", "Manoj", "Deepak", "Pankaj", "Ankur", "Nitin"
]

# Common Indian surnames (diverse regions and communities)
LAST_NAMES = [
    "Sharma", "Verma", "Gupta", "Agarwal", "Singh", "Kumar", "Patel", "Desai",
    "Reddy", "Rao", "Nair", "Pillai", "Iyer", "Iyengar", "Menon", "Kapoor",
    "Malhotra", "Chopra", "Bhatia", "Arora", "Khanna", "Mehta", "Shah", "Joshi",
    "Kulkarni", "Deshmukh", "Patil", "Jadhav", "Gaikwad", "Pawar", "Bansal",
    "Mittal", "Goyal", "Jain", "Modi", "Pandey", "Tiwari", "Mishra", "Thakur"
]

EMAIL_DOMAINS = ["gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "rediffmail.com"]


def generate_unique_email(cursor, max_attempts=10):
    """Generate a unique email that doesn't exist in the database."""
    for _ in range(max_attempts):
        first = random.choice(FIRST_NAMES).lower()
        last = random.choice(LAST_NAMES).lower()
        num = random.randint(10, 999)
        domain = random.choice(EMAIL_DOMAINS)

        email = f"{first}.{last}{num}@{domain}"

        # Check if email already exists
        cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
        if cursor.fetchone() is None:
            return email, first, last

    # Fallback: add more randomness
    first = random.choice(FIRST_NAMES).lower()
    last = random.choice(LAST_NAMES).lower()
    num = random.randint(1000, 9999)
    domain = random.choice(EMAIL_DOMAINS)
    return f"{first}.{last}{num}@{domain}", first, last


def main():
    conn = get_db()
    cursor = conn.cursor()

    # Generate unique user data
    email, first_lower, last_lower = generate_unique_email(cursor)

    # Capitalize properly for the name
    first_name = first_lower.capitalize()
    last_name = last_lower.capitalize()
    full_name = f"{first_name} {last_name}"

    password = "password123"
    password_hash = generate_password_hash(password)
    created_at = datetime.now().isoformat()

    # Insert the user
    cursor.execute("""
        INSERT INTO users (name, email, password_hash, created_at)
        VALUES (?, ?, ?, ?)
    """, (full_name, email, password_hash, created_at))

    conn.commit()

    # Get the inserted user's ID
    user_id = cursor.lastrowid

    # Print confirmation
    print(f"User created successfully!")
    print(f"  id: {user_id}")
    print(f"  name: {full_name}")
    print(f"  email: {email}")

    conn.close()


if __name__ == "__main__":
    main()
