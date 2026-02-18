"""
Library Management System
Developed By: Prabhat Yadav
Course: B.Tech CSE
"""


import json
import datetime
import os

BOOK_FILE = "books.json"
MEMBER_FILE = "members.json"
TRANSACTION_FILE = "transactions.json"


# ---------------- Utility Functions ----------------

def load_data(file):
    if not os.path.exists(file):
        return []
    with open(file, "r") as f:
        return json.load(f)


def save_data(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)


# ---------------- Book Management ----------------

class BookManager:

    @staticmethod
    def add_book():
        books = load_data(BOOK_FILE)
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Title: ")
        author = input("Enter Author: ")

        books.append({
            "id": book_id,
            "title": title,
            "author": author,
            "available": True
        })

        save_data(BOOK_FILE, books)
        print("Book Added Successfully!")

    @staticmethod
    def view_books():
        books = load_data(BOOK_FILE)
        for book in books:
            status = "Available" if book["available"] else "Issued"
            print(book["id"], book["title"], "-", status)

    @staticmethod
    def update_book():
        books = load_data(BOOK_FILE)
        book_id = int(input("Enter Book ID to Update: "))
        for book in books:
            if book["id"] == book_id:
                book["title"] = input("New Title: ")
                book["author"] = input("New Author: ")
                save_data(BOOK_FILE, books)
                print("Book Updated!")
                return
        print("Book Not Found!")


# ---------------- Membership ----------------

class MemberManager:

    @staticmethod
    def add_member():
        members = load_data(MEMBER_FILE)
        member_id = int(input("Enter Member ID: "))
        name = input("Enter Name: ")

        members.append({
            "id": member_id,
            "name": name
        })

        save_data(MEMBER_FILE, members)
        print("Member Added Successfully!")

    @staticmethod
    def view_members():
        members = load_data(MEMBER_FILE)
        for member in members:
            print(member["id"], "-", member["name"])


# ---------------- Transactions ----------------

class TransactionManager:

    @staticmethod
    def issue_book():
        books = load_data(BOOK_FILE)
        transactions = load_data(TRANSACTION_FILE)

        book_id = int(input("Enter Book ID: "))
        member_id = int(input("Enter Member ID: "))

        for book in books:
            if book["id"] == book_id and book["available"]:
                book["available"] = False

                transactions.append({
                    "book_id": book_id,
                    "member_id": member_id,
                    "issue_date": str(datetime.date.today()),
                    "return_date": None,
                    "fine": 0
                })

                save_data(BOOK_FILE, books)
                save_data(TRANSACTION_FILE, transactions)
                print("Book Issued Successfully!")
                return

        print("Book Not Available!")

    @staticmethod
    def return_book():
        books = load_data(BOOK_FILE)
        transactions = load_data(TRANSACTION_FILE)

        book_id = int(input("Enter Book ID: "))

        for transaction in transactions:
            if transaction["book_id"] == book_id and transaction["return_date"] is None:

                issue_date = datetime.datetime.strptime(
                    transaction["issue_date"], "%Y-%m-%d").date()

                today = datetime.date.today()
                days = (today - issue_date).days

                fine = 0
                if days > 7:
                    fine = (days - 7) * 5

                transaction["return_date"] = str(today)
                transaction["fine"] = fine

                for book in books:
                    if book["id"] == book_id:
                        book["available"] = True

                save_data(BOOK_FILE, books)
                save_data(TRANSACTION_FILE, transactions)

                print("Book Returned Successfully!")
                print("Fine:", fine)
                return

        print("Transaction Not Found!")

    @staticmethod
    def overdue_report():
        transactions = load_data(TRANSACTION_FILE)

        today = datetime.date.today()
        print("\n--- Overdue Books ---")

        for t in transactions:
            if t["return_date"] is None:
                issue_date = datetime.datetime.strptime(
                    t["issue_date"], "%Y-%m-%d").date()
                days = (today - issue_date).days

                if days > 7:
                    print("Book ID:", t["book_id"],
                          "| Member:", t["member_id"],
                          "| Days:", days)


# ---------------- Menus ----------------

def admin_menu():
    while True:
        print("\n--- Admin Menu ---")
        print("1. Add Book")
        print("2. Update Book")
        print("3. View Books")
        print("4. Add Member")
        print("5. View Members")
        print("6. Overdue Report")
        print("7. Logout")

        choice = input("Enter Choice: ")

        if choice == "1":
            BookManager.add_book()
        elif choice == "2":
            BookManager.update_book()
        elif choice == "3":
            BookManager.view_books()
        elif choice == "4":
            MemberManager.add_member()
        elif choice == "5":
            MemberManager.view_members()
        elif choice == "6":
            TransactionManager.overdue_report()
        elif choice == "7":
            break
        else:
            print("Invalid Choice!")


def user_menu():
    while True:
        print("\n--- User Menu ---")
        print("1. View Books")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Logout")

        choice = input("Enter Choice: ")

        if choice == "1":
            BookManager.view_books()
        elif choice == "2":
            TransactionManager.issue_book()
        elif choice == "3":
            TransactionManager.return_book()
        elif choice == "4":
            break
        else:
            print("Invalid Choice!")


# ---------------- Main ----------------

def main():
    while True:
        print("\n===== Library Management System =====")
        print("1. Admin Login")
        print("2. User Login")
        print("3. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            username = input("Username: ")
            password = input("Password: ")
            if username == "admin" and password == "1234":
                admin_menu()
            else:
                print("Invalid Credentials!")

        elif choice == "2":
            user_menu()

        elif choice == "3":
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()
