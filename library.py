class Library:

    def __init__(self):
        self.books = ["Python", "Machine Learning", "Data Structures"]

    def display_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            print("-", book)

    def add_book(self, book):
        self.books.append(book)
        print(book, "added successfully.")

    def borrow_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print("You borrowed", book)
        else:
            print("Book not available")

    def return_book(self, book):
        self.books.append(book)
        print("You returned", book)