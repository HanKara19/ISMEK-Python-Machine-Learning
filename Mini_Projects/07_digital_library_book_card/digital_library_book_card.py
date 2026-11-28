# Mini Project - Digital Library Book Card


class Book:

    def __init__(
        self,
        title,
        author,
        page_count,
        is_borrowed=False
    ):

        self.title = title
        self.author = author
        self.page_count = page_count
        self.is_borrowed = is_borrowed

    # Borrow the book if it is available.

    def borrow(self):

        if self.is_borrowed:

            return (
                f"Warning: '{self.title}' "
                "is currently borrowed by another reader."
            )

        self.is_borrowed = True

        return f"Success: '{self.title}' has been borrowed."

    # Return the book to the library.

    def return_book(self):

        if not self.is_borrowed:

            return (
                f"Information: '{self.title}' "
                "is already available in the library."
            )

        self.is_borrowed = False

        return (
            f"Success: '{self.title}' "
            "has been returned to the library."
        )

    # Display the current book status.

    def show_status(self):

        status = "Borrowed" if self.is_borrowed else "Available"

        return (
            f"'{self.title}' - {self.author} "
            f"({self.page_count} pages) | Status: {status}"
        )


# Test the Book class.

if __name__ == "__main__":

    book1 = Book("The Alchemist", "Paulo Coelho", 184)

    print("=== DIGITAL LIBRARY BOOK CARD ===")

    print(book1.show_status())

    print(book1.borrow())

    print(book1.borrow())

    print(book1.return_book())

    print(book1.show_status())
