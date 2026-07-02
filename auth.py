import hashlib
from database import connect

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register(username, password, role="admin"):
    conn = connect()
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                       (username, hash_password(password), role))
        conn.commit()
        print("User registered successfully!")
    except:
        print("Username already exists!")

    conn.close()

def login(username, password):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?",
                   (username, hash_password(password)))

    user = cursor.fetchone()
    conn.close()

    return user
