import datetime
from typing import Dict, List, Optional

class Book:
    def __init__(self, book_id: int, title: str, author: str):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False
    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"Book ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Status: {status}"
class Member:
    def __init__(self, member_id: int, name: str):
        self.member_id = member_id
        self.name = name
        self.borrowed_books: List[int] = []
    def __str__(self):
        return f"Member ID: {self.member_id}, Name: {self.name}, Borrowed Books: {self.borrowed_books}"
class Library:
    def __init__(self):
        self.books: Dict[int, Book] = {}
        self.members: Dict[int, Member] = {}
    def add_book(self, book_id: int, title: str, author: str) -> None:
        if book_id in self.books:
            print("Book ID already exists.")
        else:
            self.books[book_id] = Book(book_id, title, author)
            print("Book added successfully.")
    def remove_book(self, book_id: int) -> None:
        if book_id in self.books:
            if self.books[book_id].is_borrowed:
                print("Cannot remove borrowed book.")
            else:
                del self.books[book_id]
                print("Book removed successfully.")
        else:
            print("Book not found.")
    def find_book(self, book_id: int) -> Optional[Book]:
        return self.books.get(book_id)
    def add_member(self, member_id: int, name: str) -> None:
        if member_id in self.members:
            print("Member ID already exists.")
        else:
            self.members[member_id] = Member(member_id, name)
            print("Member added successfully.")
    def remove_member(self, member_id: int) -> None:
        if member_id in self.members:
            if self.members[member_id].borrowed_books:
                print("Cannot remove member with borrowed books.")
            else:
                del self.members[member_id]
                print("Member removed successfully.")
        else:
            print("Member not found.")
    def borrow_book(self, member_id: int, book_id: int) -> None:
        member = self.members.get(member_id)
        book = self.books.get(book_id)
        if not member:
            print("Member not found.")
        elif not book:
            print("Book not found.")
        elif book.is_borrowed:
            print("Book is already borrowed.")
        else:
            book.is_borrowed = True
            member.borrowed_books.append(book_id)
            print(f"Book '{book.title}' borrowed by {member.name}.")
    def return_book(self, member_id: int, book_id: int) -> None:
        member = self.members.get(member_id)
        book = self.books.get(book_id)
        if not member or book_id not in member.borrowed_books:
            print("No record of this borrowed book for this member.")
        else:
            book.is_borrowed = False
            member.borrowed_books.remove(book_id)
            print(f"Book '{book.title}' returned by {member.name}.")
    def list_borrowed_books(self, member_id: int) -> None:
        member = self.members.get(member_id)
        if not member:
            print("Member not found.")
        elif not member.borrowed_books:
            print("No books borrowed by this member.")
        else:
            print(f"Books borrowed by {member.name}:")
            for book_id in member.borrowed_books:
                print(f"- {self.books[book_id].title}")
def main():
    library = Library()
    while True:
        print("\nOptions:")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Find Book")
        print("4. Add Member")
        print("5. Remove Member")
        print("6. Borrow Book")
        print("7. Return Book")
        print("8. List Borrowed Books")
        print("9. Exit")
        choice = input("Choose an option (1-9): ")
        if choice == '1':
            book_id = int(input("Enter Book ID: "))
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            library.add_book(book_id, title, author)
        elif choice == '2':
            book_id = int(input("Enter Book ID to remove: "))
            library.remove_book(book_id)
        elif choice == '3':
            book_id = int(input("Enter Book ID to find: "))
            book = library.find_book(book_id)
            if book:
                print(book)
            else:
                print("Book not found.")
        elif choice == '4':
            member_id = int(input("Enter Member ID: "))
            name = input("Enter Member Name: ")
            library.add_member(member_id, name)
        elif choice == '5':
            member_id = int(input("Enter Member ID to remove: "))
            library.remove_member(member_id)
        elif choice == '6':
            member_id = int(input("Enter Member ID: "))
            book_id = int(input("Enter Book ID: "))
            library.borrow_book(member_id, book_id)
        elif choice == '7':
            member_id = int(input("Enter Member ID: "))
            book_id = int(input("Enter Book ID: "))
            library.return_book(member_id, book_id)
        elif choice == '8':
            member_id = int(input("Enter Member ID: "))
            library.list_borrowed_books(member_id)
        elif choice == '9':
            print("Exiting...")
            break
        else:
            print("Invalid option. Please try again.")
if __name__ == "__main__":
    main()