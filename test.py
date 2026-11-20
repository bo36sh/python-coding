print("test")


# Greenwood Community Library

#class that  sotores the info and keep all info in one place
class LibraryItem:
#i used init to give each new book  its own information
    def __init__(self, book_id, title, author):
        self.set_book_id(book_id)
        self.set_title(title)
        self.set_author(author)
        self.set_status("Available")

    #i used this to get book info
    def get_book_id(self):
        return self.__book_id

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    def get_status(self):
        return self.__status

    # i used this these to update  book information  and check values
    def set_book_id(self, book_id):
        if not book_id.strip():
            raise ValueError("Book ID cannot be empty.")
        self.__book_id = book_id.strip()

    def set_title(self, title):
        if not title.strip():
            raise ValueError("Title cannot be empty.")
        self.__title = title.strip()

    def set_author(self, author):
        if not author.strip():
            raise ValueError("Author cannot be empty.")
        self.__author = author.strip()

    def set_status(self, status):
        if status not in ["Available", "Borrowed"]:
            raise ValueError("Invalid book status.")
        self.__status = status

    
    def display_details(self):
        return (
            self.__book_id + " | "
            + self.__title + " | "
            + self.__author + " | "
            + self.__status
        )

#i used this calss to reuse the code  from libraryitem

class Book(LibraryItem):

    def display_details(self):
        return (
            self.get_book_id() + " | "
            + self.get_title() + " | "
            + self.get_author()
        )


# i used this class to manage all books in  the library
class Library:

    def __init__(self):
        self.books = []

    # this lets me add new book
    def add_book(self, book):

        for existing_book in self.books:
            if existing_book.get_book_id().lower() == book.get_book_id().lower():
                raise ValueError("This Book ID already exists.")

        self.books.append(book)
        return "Book added successfully."

     #i used this to find a book by its id 
    def find_book(self, book_id):

        for book in self.books:
            if book.get_book_id().lower() == book_id.strip().lower():
                return book

        return None

    #this lets me borrow a book and change its status
    def borrow_book(self, book_id):

        book = self.find_book(book_id)

        if book is None:
            return "Book not found."

        if book.get_status() == "Borrowed":
            return "This book is already borrowed."

        book.set_status("Borrowed")
        return "Book borrowed successfully."

    #this lt me return a book and make it available again
    def return_book(self, book_id):

        book = self.find_book(book_id)

        if book is None:
            return "Book not found."

        if book.get_status() == "Available":
            return "This book has not been borrowed."

        book.set_status("Available")
        return "Book returned successfully."

    #i used this to show only books that available
    def show_available_books(self):

        available_books = []

        for book in self.books:
            if book.get_status() == "Available":
                available_books.append(book)

        if len(available_books) == 0:
            print("\nNo available books.")
        else:
            print("\nAvailable Books:")
            for book in available_books:
                print(book.display_details())


#this shows the user the options they can  choose from
def display_menu():

    print("\n===== GREENWOOD COMMUNITY LIBRARY =====")
    print("1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Show Available Books")
    print("5. Exit")


# this is were i control the whole program 
def main():

    library = Library()
# used this loop to keep the menu runing until the user exits.
    while True:

        display_menu()

        choice = input("\nSelect an option: ").strip()

        if choice == "1":

            print("\n--- Add New Book ---")
# i used this to catch error so the program dont stop 
            try:
                book_id = input("Enter Book ID: ")
                title = input("Enter Title: ")
                author = input("Enter Author: ")

                new_book = Book(book_id, title, author)

                print(library.add_book(new_book))

            except ValueError as error:
                print("Error:", error)

        elif choice == "2":

            book_id = input("\nEnter Book ID: ")
            print(library.borrow_book(book_id))

        elif choice == "3":

            book_id = input("\nEnter Book ID: ")
            print(library.return_book(book_id))

        elif choice == "4":

            library.show_available_books()

        elif choice == "5":

            print("\nThank you for using Greenwood Community Library.")
            print("Goodbye!")
            break

        else:

            print("\nInvalid option. Please select a number from 1 to 5.")



if __name__ == "__main__":
    main()
