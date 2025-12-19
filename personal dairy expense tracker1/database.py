import sqlite3,csv


DB_NAME = "diary_tracker.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS entries(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        date TEXT,
        type TEXT,
        category TEXT,
        amount REAL,
        note TEXT
    )
    """)

    conn.commit()
    conn.close()


# ---------- AUTH ----------
def register_user(username, password):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users(username,password) VALUES(?,?)",
            (username, password)
        )
        conn.commit()
        conn.close()
        return True
    except:
        return False


def login_user(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id FROM users WHERE username=? AND password=?",
        (username, password)
    )
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None


# ---------- DAILY ----------
def add_entry(user_id, date, type_, category, amount, note):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO entries(user_id,date,type,category,amount,note)
    VALUES(?,?,?,?,?,?)
    """, (user_id, date, type_, category, amount, note))
    conn.commit()
    conn.close()


def get_entries(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    SELECT date,type,category,amount,note
    FROM entries
    WHERE user_id=?
    ORDER BY date
    """, (user_id,))
    rows = cur.fetchall()
    conn.close()
    return rows







def export_all_csv(user_id, file_path):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT date, type, category, amount, note
        FROM entries
        WHERE user_id = ?
        ORDER BY date
    """, (user_id,))

    rows = cur.fetchall()

    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Type", "Category", "Amount", "Note"])
        writer.writerows(rows)

    conn.close()



def export_csv_by_date(user_id, start_date, end_date, file_path):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        SELECT date, type, category, amount, note
        FROM entries
        WHERE user_id = ?
        AND date BETWEEN ? AND ?
        ORDER BY date
    """, (user_id, start_date, end_date))

    rows = cur.fetchall()
    conn.close()

    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Type", "Category", "Amount", "Note"])
        writer.writerows(rows)


create_tables()