class Book:
    def __init__(self, title, author, copies=1):
        self.title = title
        self.author = author
        self.copies = copies

    def __str__(self):
        return f"{self.title} by {self.author} book {self.copies} is available"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        for b in self.books:
            if b.title == book.title and b.author == book.author:
                b.copies += book.copies
                print(f"Adding {book.copies} more copies of {book.title}")
                return
        self.books.append(book)
        print(f"Book {book.title} added successfully")

    def display_books(self):
        print("\nAvailable books in library:")
        if not self.books:
            print("No book is available right now")
        else:
            for i, book in enumerate(self.books, start=1):
                print(f"{i}. {book}")

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower() and book.copies > 0:
                book.copies -= 1
                print(f"You borrowed {book.title}. Enjoy reading!")
                return
        print(f"Sorry, {title} is not available")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                book.copies += 1
                print(f"Thank you for returning {book.title}")
                return
        print("This book does not belong to the library")
library = Library()
while True:
    print("\n " + "=" * 40)
    print("library management system")
    print("=" * 40)
    print("1 add book")
    print('2 display books')
    print("3 brrow book")
    print("4 return book")
    print("5 exit")
    choice = input("enter your choice -: ")
    if choice == '1':
        title = input("enter the title ")
        author = input("enter the author name")
        copies = int(input("enter the number of copies "))
        library.add_book(Book(title, author, copies))
    elif choice == '2':
        library.display_books()
    elif choice == '3':
        title = input("enter the titleof the book to borrow")
        library.borrow_book(title)
    elif choice == '4':
        title = input("enter the title of the book to return")
        library.return_book(title)
    elif choice == '5':
        print("exiting  from library system ")
        break
    else:
        print("invalid choice plee try again")