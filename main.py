import os

from library_app.book_operations import add_book, delete_book, search_books, view_books
from library_app.file_handler import (
    export_to_csv,
    import_from_csv,
    load_library,
    save_library,
)

LIBRARY_PATH = "data/library.json"


def main_menu():
    print("\n===== Personal Library Manager =====")
    print("1. Add a book")
    print("2. View all books")
    print("3. Search books")
    print("4. Delete a book")
    print("5. Export to CSV")
    print("6. Import from CSV")
    print("7. Exit")
    return int(input("Choose an option: ").strip())


def main():
    """Kütüphaneyi diskten yükler ve menü döngüsünü çalıştırır."""
    books = load_library(LIBRARY_PATH) or []

    # İlk çalıştırmada boş kütüphane dosyasını oluşturur
    if not os.path.exists(LIBRARY_PATH):
        save_library(LIBRARY_PATH, books)

    while True:
        try:
            choice = main_menu()
        except ValueError:
            print("Please select from the menu with numbers.")
            continue

        if choice == 1:
            count_before = len(books)
            add_book(books)
            if len(books) > count_before:
                save_library(LIBRARY_PATH, books)
                print("Book added and saved!")

        elif choice == 2:
            view_books(books)

        elif choice == 3:
            search_books(books)

        elif choice == 4:
            # delete_book silme yaptıysa True döndürür
            if delete_book(books):
                save_library(LIBRARY_PATH, books)
                print("Book deleted and saved!")

        elif choice == 5:
            filepath = input("CSV file to export to: ").strip()
            try:
                export_to_csv(books, filepath)
            except OSError as exc:
                print(f"Could not write the file: {exc}")

        elif choice == 6:
            filepath = input("CSV file to import from: ").strip()
            imported = import_from_csv(filepath)
            if imported:
                books.extend(imported)
                save_library(LIBRARY_PATH, books)
                print(f"{len(imported)} book(s) imported and saved!")

        elif choice == 7:
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose a number from 1 to 7.")


if __name__ == "__main__":
    main()
