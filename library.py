from database import connect
from datetime import datetime

def add_book(title, author):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO books (title, author, available) VALUES (?, ?, 1)",
                   (title, author))
    conn.commit()
    conn.close()

    print("Book added!")

def view_books():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    for b in books:
        status = "Available" if b[3] else "Issued"
        print(b[0], b[1], b[2], status)

    conn.close()

def issue_book(user_id, book_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT available FROM books WHERE id=?", (book_id,))
    result = cursor.fetchone()

    if result and result[0]:
        cursor.execute("UPDATE books SET available=0 WHERE id=?", (book_id,))
        cursor.execute("INSERT INTO transactions (user_id, book_id, issue_date) VALUES (?, ?, ?)",
                       (user_id, book_id, datetime.now()))
        conn.commit()
        print("Book issued!")
    else:
        print("Book not available!")

    conn.close()

def return_book(book_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("UPDATE books SET available=1 WHERE id=?", (book_id,))
    cursor.execute("UPDATE transactions SET return_date=? WHERE book_id=? AND return_date IS NULL",
                   (datetime.now(), book_id))
    conn.commit()

    print("Book returned!")
    conn.close()
