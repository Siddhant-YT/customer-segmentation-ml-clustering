import sqlite3

# Create connection
def get_connection():
    conn = sqlite3.connect("customer_data.db", check_same_thread=False)
    return conn

# Create table (run once)
def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_no TEXT,
        quantity INTEGER,
        unit_price REAL,
        invoice_date TEXT,
        customer_id INTEGER
    )
    """)
    
    conn.commit()
    conn.close()