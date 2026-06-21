import sqlite3
DB_NAME = "database.db"
def get_connection():
    return sqlite3.connect(DB_NAME)
def create_tables():
    conn = get_connection()
    cur = conn.cursor()
    # Users Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT
    )
    """)
    # Papers Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS papers(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        paper_name TEXT,
        original_path TEXT,
        encrypted_path TEXT,
        hash_value TEXT,
        signature_path TEXT,
        exam_time TEXT,
        uploaded_by TEXT
    )
    """)
    conn.commit()
    conn.close()
def insert_default_users():
    conn = get_connection()
    cur = conn.cursor()
    # Admin
    cur.execute("SELECT * FROM users WHERE username='admin'")
    if not cur.fetchone():
        cur.execute("""
        INSERT INTO users(username,password,role)
        VALUES(?,?,?)
        """, ("admin", "admin123", "admin"))
    # Teacher
    cur.execute("SELECT * FROM users WHERE username='teacher'")
    if not cur.fetchone():
        cur.execute("""
        INSERT INTO users(username,password,role)
        VALUES(?,?,?)
        """, ("teacher", "teacher123", "teacher"))
    # Student
    cur.execute("SELECT * FROM users WHERE username='student'")
    if not cur.fetchone():
        cur.execute("""
        INSERT INTO users(username,password,role)
        VALUES(?,?,?)
        """, ("student", "student123", "student"))
    conn.commit()
    conn.close()
def verify_user(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    SELECT role
    FROM users
    WHERE username=? AND password=?
    """, (username, password))
    result = cur.fetchone()
    conn.close()
    if result:
        return result[0]
    return None
def save_paper(
    paper_name,
    original_path,
    encrypted_path,
    hash_value,
    signature_path,
    exam_time,
    uploaded_by
):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO papers(
    paper_name,
    original_path,
    encrypted_path,
    hash_value,
    signature_path,
    exam_time,
    uploaded_by
    )
    VALUES(?,?,?,?,?,?,?)
    """, (
        paper_name,
        original_path,
        encrypted_path,
        hash_value,
        signature_path,
        exam_time,
        uploaded_by
    ))
    conn.commit()
    conn.close()
def get_all_papers():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM papers")
    rows = cur.fetchall()
    conn.close()
    return rows