from library import Library

def main():
    library = Library()

    while True:
        print("\n===== Library Management System =====")
        print("1. Display Books")
        print("2. Add Book")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            library.display_books()

        elif choice == "2":
            book = input("Enter book name: ")
            library.add_book(book)

        elif choice == "3":
            book = input("Enter book to borrow: ")
            library.borrow_book(book)

        elif choice == "4":
            book = input("Enter book to return: ")
            library.return_book(book)

        elif choice == "5":
            print("Thank you for using LMS")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()

print("New feature added in branch")