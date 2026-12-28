
import sqlite3


# 1. Database Connection
def create_connection():
    conn = sqlite3.connect("expense.db")
    return conn


# 2. Create Table
def create_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            type TEXT NOT NULL,
            category TEXT,
            date TEXT
        )
    """)

    conn.commit()
    conn.close()


# 3. Insert Transaction
def insert_transaction(title, amount, type, category, date):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions
        (title, amount, type, category, date)
        VALUES (?, ?, ?, ?, ?)
    """, (title, amount, type, category, date))

    conn.commit()
    conn.close()


# 4. Get All Transactions
def get_transactions():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transactions ORDER BY id DESC")
    data = cursor.fetchall()

    conn.close()
    return data


# 5. Update Transaction
def update_transaction(amount, transaction_id):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE transactions
        SET amount = ?
        WHERE id = ?
    """, (amount, transaction_id))

    conn.commit()
    conn.close()


# 6. Delete Transaction
def delete_transaction(transaction_id):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM transactions
        WHERE id = ?
    """, (transaction_id,))

    conn.commit()
    conn.close()


# 7. Calculate Total Income
def get_total_income():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount) FROM transactions
        WHERE type = 'Income'
    """)

    total = cursor.fetchone()[0]
    conn.close()

    return total if total else 0


# 8. Calculate Total Expense
def get_total_expense():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount) FROM transactions
        WHERE type = 'Expense'
    """)

    total = cursor.fetchone()[0]
    conn.close()

    return total if total else 0

# 10. Get Monthly Expenses
def get_monthly_expenses():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            substr(date, 1, 7) AS month,
            SUM(amount)
        FROM transactions
        WHERE type = 'Expense'
        GROUP BY month
        ORDER BY month
    """)

    data = cursor.fetchall()

    conn.close()
    return data



# 9. Main Program
if __name__ == "__main__":
    create_table()
    print("Database created successfully!")
    print("Total Income:", get_total_income())
    print("Total Expense:", get_total_expense())
