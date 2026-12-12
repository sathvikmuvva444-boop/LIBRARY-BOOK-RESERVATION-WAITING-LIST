
from waitlist import Library

library = Library()

while True:
    try:
        print("\n====================================")
        print(" LIBRARY BOOK RESERVATION SYSTEM")
        print("          WAITING LIST")
        print("====================================")
        print("1. Display Books")
        print("2. Search Book")
        print("3. Reserve Book")
        print("4. View Waiting List")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. Exit")

        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            library.display_books()

        elif choice == 2:
            title = input("Enter book title: ")
            library.search_book(title)

        elif choice == 3:
            name = input("Enter student name: ")
            book_id = input("Enter Book ID: ")
            library.reserve_book(name, book_id)

        elif choice == 4:
            library.display_waiting_list()

        elif choice == 5:
            book_id = input("Enter Book ID: ")
            library.issue_book(book_id)

        elif choice == 6:
            name = input("Enter student name: ")
            book_id = input("Enter Book ID: ")
            library.return_book(name, book_id)

        elif choice == 7:
            print("Thank you for using the Library System!")
            break

        else:
            print("Please enter a choice between 1 and 7.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

    except Exception as error:
        print("An error occurred:", error)
