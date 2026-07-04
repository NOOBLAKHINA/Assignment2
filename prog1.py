bookInfo = [
    {
        "Title": "The Great Gatsby",
        "Author": "F. Scott Fitzgerald",
        "Year": 1925
    },
    {
        "Title": "To Kill a Mockingbird",
        "Author": "Harper Lee",
        "Year": 1960
    },
    {
        "Title": "1984",
        "Author": "George Orwell",
        "Year": 1949
    },
    {
        "Title": "Pride and Prejudice",
        "Author": "Jane Austen",
        "Year": 1813
    },
    {
        "Title": "The Catcher in the Rye",
        "Author": "J.D. Salinger",
        "Year": 1951
    }
]


def getBookInfo(title):
    for book in bookInfo:
        if book["Title"].lower() == title.lower():
            return book
    return None


def addBookInfo():
    title = input("Enter the title of the book: ")

    if getBookInfo(title):
        print("Book already exists!")
        return

    author = input("Enter the author: ")
    year = int(input("Enter the publication year: "))

    newBook = {
        "Title": title,
        "Author": author,
        "Year": year
    }

    bookInfo.append(newBook)
    print("Book added successfully!")


def displayBookInfo(title):
    book = getBookInfo(title)

    if book:
        print("\nBook Details")
        print("-----------------------------")
        print(f"Title  : {book['Title']}")
        print(f"Author : {book['Author']}")
        print(f"Year   : {book['Year']}")
    else:
        print("Book not found.")


def displayAllBooks():
    print("\nLibrary Books")
    print("-----------------------------")

    for book in bookInfo:
        print(f"Title  : {book['Title']}")
        print(f"Author : {book['Author']}")
        print(f"Year   : {book['Year']}")
        print("-----------------------------")


def booksPublishedAfter(year):
    return [book for book in bookInfo if book["Year"] > year]


def main():

    while True:

        print("\n===== Library Management System =====")
        print("1. Display all books")
        print("2. Search a book by title")
        print("3. Add a new book")
        print("4. Display books published after a year")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            displayAllBooks()

        elif choice == "2":
            title = input("Enter the book title: ")
            displayBookInfo(title)

        elif choice == "3":
            addBookInfo()

        elif choice == "4":
            year = int(input("Enter the year: "))
            books = booksPublishedAfter(year)

            if books:
                print(f"\nBooks published after {year}")
                print("-----------------------------")
                for book in books:
                    print(f"Title  : {book['Title']}")
                    print(f"Author : {book['Author']}")
                    print(f"Year   : {book['Year']}")
                    print("-----------------------------")
            else:
                print("No books found.")

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()