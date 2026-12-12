
import json
import os

FILE = os.path.join(os.path.dirname(__file__), "library.txt")


class Library:

    def __init__(self):
        try:
            with open(FILE, "r") as f:
                self.data = json.load(f)
        except FileNotFoundError:
            self.data = {
                "books": [],
                "waiting_list": [],
                "issued": []
            }
            self.save()
        except json.JSONDecodeError:
            raise ValueError("library.txt contains invalid data.")

    def save(self):
        with open(FILE, "w") as f:
            json.dump(self.data, f, indent=4)

    def find_book(self, book_id):
        for book in self.data["books"]:
            if book["id"].upper() == book_id.upper():
                return book
        return None

    def display_books(self):
        print("\n--------- BOOK CATALOGUE ---------")

        for book in self.data["books"]:
            print(
                book["id"], "|",
                book["title"], "|",
                book["author"], "| Available:",
                book["available"]
            )

    def search_book(self, title):
        found = False

        for book in self.data["books"]:
            if title.lower() in book["title"].lower():
                print(book)
                found = True

        if not found:
            print("Book not found.")

    def reserve_book(self, student, book_id):
        try:
            student = student.strip()
            book_id = book_id.strip().upper()

            if not student:
                print("Student name cannot be empty.")
                return

            book = self.find_book(book_id)

            if book is None:
                print("Invalid Book ID.")
                return

            if any(
                item["book_id"] == book_id
                and item["student"].lower() == student.lower()
                for item in self.data["waiting_list"] + self.data["issued"]
            ):
                print("Student already has an active request.")
                return

            request = {
                "student": student,
                "book_id": book_id,
                "title": book["title"]
            }

            self.data["waiting_list"].append(request)
            self.save()

            position = sum(
                1 for item in self.data["waiting_list"]
                if item["book_id"] == book_id
            )

            print("Reservation successful!")
            print("Waiting list position:", position)

        except (ValueError, OSError) as error:
            print("Reservation error:", error)

    def display_waiting_list(self):
        print("\n--------- WAITING LIST ---------")

        if not self.data["waiting_list"]:
            print("No waiting students.")
            return

        for i, item in enumerate(
            self.data["waiting_list"], start=1
        ):
            print(
                i, item["student"],
                "-", item["title"]
            )

    def issue_book(self, book_id):
        try:
            book_id = book_id.strip().upper()
            book = self.find_book(book_id)

            if book is None:
                print("Book not found.")
                return

            if book["available"] <= 0:
                print("No copies available.")
                return

            request = next(
                (item for item in self.data["waiting_list"]
                 if item["book_id"] == book_id),
                None
            )

            if request is None:
                print("No waiting students for this book.")
                return

            self.data["waiting_list"].remove(request)
            self.data["issued"].append(request)
            book["available"] -= 1

            self.save()

            print("Book issued successfully to:", request["student"])

        except (ValueError, OSError) as error:
            print("Issue error:", error)

    def return_book(self, student, book_id):
        try:
            student = student.strip()
            book_id = book_id.strip().upper()

            record = next(
                (item for item in self.data["issued"]
                 if item["book_id"] == book_id
                 and item["student"].lower() == student.lower()),
                None
            )

            if record is None:
                print("Issued record not found.")
                return

            book = self.find_book(book_id)

            if book is None:
                print("Book not found.")
                return

            self.data["issued"].remove(record)
            book["available"] += 1

            self.save()

            print("Book returned successfully!")

            next_student = next(
                (item["student"] for item in self.data["waiting_list"]
                 if item["book_id"] == book_id),
                None
            )

            if next_student:
                print("Next waiting student:", next_student)

        except (ValueError, OSError) as error:
            print("Return error:", error)
