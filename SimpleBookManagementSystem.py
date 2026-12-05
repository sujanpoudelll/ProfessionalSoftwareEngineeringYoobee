
books = []

while True:
    command = input("\nEnter command (ADD, REMOVE, SEARCH, EXIT): ")

    if command.startswith("ADD "):
        details = command[4:].split(",")

        if len(details) == 2:
            title = details[0].strip()
            author = details[1].strip()

            found = False

            for book in books:
                if book["title"].lower() == title.lower():
                    found = True

            if found:
                print("Book already exists")
            else:
                book = {
                    "title": title,
                    "author": author
                }

                books.append(book)
                print("Book added successfully")

        else:
            print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")

    elif command.startswith("REMOVE "):
        title = command[7:].strip()
        found = False

        for book in books:
            if book["title"].lower() == title.lower():
                books.remove(book)
                found = True
                print("Book removed successfully")
                break

        if not found:
            print("Book not found")

    elif command.startswith("SEARCH "):
        title = command[7:].strip()
        found = False

        for book in books:
            if book["title"].lower() == title.lower():
                print(f"Book found: {book['title']} by {book['author']}")
                found = True
                break

        if not found:
            print("Book not found")

    elif command == "EXIT":
        print("Exiting Book Management System")
        break

    else:
        print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
