import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).with_name("finwise.db")


# Connect to database
def get_connection():

    conn = sqlite3.connect(DB_PATH)

    return conn


# Create expenses table
def create_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            amount INTEGER NOT NULL CHECK(amount > 0),
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS monthly_settings (
            month TEXT PRIMARY KEY,
            income INTEGER NOT NULL CHECK(income >= 0),
            budget INTEGER NOT NULL CHECK(budget >= 0)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            month TEXT NOT NULL,
            income INTEGER NOT NULL CHECK(income >= 0),
            budget INTEGER NOT NULL CHECK(budget >= 0),
            updated_at TEXT NOT NULL
        )
    """)
    conn.commit()

    conn.close()


# Add expense
def add_expense(description, amount, category, expense_date):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses
        (description, amount, category, date)
        VALUES (?, ?, ?, ?)
    """, (description, amount, category, str(expense_date)))

    conn.commit()

    conn.close()


# Retrieve all expenses
def get_expenses():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, description, amount, category, date
        FROM expenses
        ORDER BY date DESC, id DESC
    """)

    expenses = cursor.fetchall()

    conn.close()

    return expenses


# Delete expense
def delete_expense(expense_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM expenses
        WHERE id = ?
    """, (expense_id,))

    conn.commit()

    conn.close()

#Save monthy settings
def save_monthly_settings(month, income, budget):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT income, budget
        FROM monthly_settings
        WHERE month = ?
    """, (month,))

    previous_settings = cursor.fetchone()

    if previous_settings == (income, budget):

        conn.close()
        return

    updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO monthly_settings (month, income, budget)
        VALUES (?, ?, ?)
        ON CONFLICT(month) DO UPDATE SET
            income = excluded.income,
            budget = excluded.budget
    """, (month, income, budget))

    cursor.execute("""
        INSERT INTO settings_history
        (month, income, budget, updated_at)
        VALUES (?, ?, ?, ?)
    """, (month, income, budget, updated_at))

    conn.commit()
    conn.close()

def get_monthly_settings(month):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT income, budget
        FROM monthly_settings
        WHERE month = ?
    """, (month,))

    settings = cursor.fetchone()

    conn.close()

    if settings:
        return settings

    return 0, 0

def get_settings_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, month, income, budget, updated_at
        FROM settings_history
        ORDER BY id DESC
    """)

    history = cursor.fetchall()

    conn.close()

    return history


# Initialize database
if __name__ == "__main__":

    create_table()

    print("Database created successfully!")