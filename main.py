from database import setup
from auth import register, login
from library import add_book, view_books, issue_book, return_book
from analytics import most_issued_books, active_users

setup()

while True:
    print("\n1. Register\n2. Login\n3. Exit")
    choice = input("Choice: ")

    if choice == "1":
        u = input("Username: ")
        p = input("Password: ")
        register(u, p)

    elif choice == "2":
        u = input("Username: ")
        p = input("Password: ")
        user = login(u, p)

        if user:
            print("Login successful!")
            user_id = user[0]
            role = user[3]

            while True:
                print("\n1. View Books\n2. Issue\n3. Return\n4. Analytics\n5. Add Book (Admin)\n6. Logout")
                ch = input("Choice: ")

                if ch == "1":
                    view_books()
                elif ch == "2":
                    bid = int(input("Book ID: "))
                    issue_book(user_id, bid)
                elif ch == "3":
                    bid = int(input("Book ID: "))
                    return_book(bid)
                elif ch == "4":
                    most_issued_books()
                    active_users()
                elif ch == "5" and role == "admin":
                    t = input("Title: ")
                    a = input("Author: ")
                    add_book(t, a)
                elif ch == "6":
                    break
        else:
            print("Invalid login!")

    elif choice == "3":
        break
