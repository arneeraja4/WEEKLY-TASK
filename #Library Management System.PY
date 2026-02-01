#Library Management System1
library = {}
def add_book():
    book_name = input("Enter book name: ")
    copies = int(input("Enter number of copies: "))
    if book_name in library:
        library[book_name] += copies
    else:
        library[book_name] = copies
    print("Book added successfully.")
def issue_book():
    book_name = input("Enter book name to issue: ")
    if book_name in library and library[book_name] > 0:
        library[book_name] -= 1
        print("Book issued successfully.")
    else:
        print("Book not available.")
def return_book():
    book_name = input("Enter book name to return: ")
    if book_name in library:
        library[book_name] += 1
    else:
        library[book_name] = 1

    print("Book returned successfully.")
def search_book():
    book_name = input("Enter book name to search: ")

    if book_name in library:
        print("Book found. Available copies:", library[book_name])
    else:
        print("Book not found in library.")
def main():
    while True:
        print("\n--- Library Management Menu ---")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Search Book")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            add_book()
        elif choice == '2':
            issue_book()
        elif choice == '3':
            return_book()
        elif choice == '4':
            search_book()
        elif choice == '5':
            print("Exiting Library System.")
            break
        else:
            print("Invalid choice.")
main()