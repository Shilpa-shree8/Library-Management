from database import connect

def most_issued_books():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute('''
    SELECT books.title, COUNT(*) as count
    FROM transactions
    JOIN books ON books.id = transactions.book_id
    GROUP BY book_id
    ORDER BY count DESC
    LIMIT 5
    ''')

    for row in cursor.fetchall():
        print(f"{row[0]} - Issued {row[1]} times")

    conn.close()

def active_users():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute('''
    SELECT users.username, COUNT(*) as count
    FROM transactions
    JOIN users ON users.id = transactions.user_id
    GROUP BY user_id
    ORDER BY count DESC
    LIMIT 5
    ''')

    for row in cursor.fetchall():
        print(f"{row[0]} - {row[1]} transactions")

    conn.close()
