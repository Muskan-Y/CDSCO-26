import sqlite3

conn = sqlite3.connect("token_vault.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS tokens (
    token TEXT,
    original TEXT
)
""")
conn.commit()

def store_token(token, value):
    cur.execute(
        "INSERT INTO tokens VALUES (?, ?)",
        (token, value)
    )
    conn.commit()