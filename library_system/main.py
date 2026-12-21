"""Library Management System - giriş noktası.

Çalıştırmak için:
    cd library_system
    python main.py
"""

from book import Book, Magazine, Novel
from library import Library
from user import User

DATA_FILE = "data/library.json"


def add_sample_books(library):
    """İlk çalıştırmada kütüphane boşsa örnek kitaplar ekler."""
    library.add_book(Book("Nutuk", "Mustafa Kemal Atatürk", 1927))
    library.add_book(Novel("Dune", "Frank Herbert", 1965, "Bilim Kurgu"))
    library.add_book(Novel("1984", "George Orwell", 1949, "Distopya"))
    library.add_book(Magazine("National Geographic", "NatGeo", 2024, 12))


def login_screen(library):
    """Kullanıcı giriş yapana ya da hesap açana kadar giriş ekranını gösterir."""
    user = None
    while user is None:
        print("\n===== Giriş =====")
        print("1 - Giriş yap")
        print("2 - Hesap oluştur")
        choice = input("Seçiminiz: ").strip()

        if choice == "1":
            name = input("Kullanıcı adı: ").strip()
            password = input("Şifre: ").strip()
            user = library.login(name, password)
            if user is None:
                print("Hatalı ad veya şifre.")

        elif choice == "2":
            name = input("Kullanıcı adı: ").strip()
            password = input("Şifre: ").strip()
            if not name or not password:
                print("Ad ve şifre boş olamaz.")
                continue
            new_user = User(name, password)
            if library.add_user(new_user):
                print("Hesap oluşturuldu.")
                user = new_user

        else:
            print("Lütfen 1 veya 2 girin.")

    print(f"\nHoş geldin, {user.name}!")
    return user


def ask_book(library):
    """Kitap adını sorar, kitabı bulursa döndürür; bulamazsa None."""
    title = input("Kitap adı: ").strip()
    book = library.find_book(title)
    if book is None:
        print("Kitap bulunamadı.")
    return book


def main_menu():
    """Ana menüyü yazdırır."""
    print("\n===== Menü =====")
    print("1 - Tüm kitapları listele")
    print("2 - Kitap ödünç al")
    print("3 - Kitap iade et")
    print("4 - Ödünç aldıklarım")
    print("5 - Kaydet ve çık")


def main():
    """Giriş ekranı ve menü akışı. (Görev: OOP 7, #20)"""
    library = Library("VIT Library")
    library.load(DATA_FILE)

    if not library.books:
        add_sample_books(library)

    user = login_screen(library)

    while True:
        main_menu()
        try:
            choice = int(input("Seçiminiz: "))
        except ValueError:
            print("Lütfen 1-5 arası bir sayı girin.")
            continue

        if choice == 1:
            library.show_all_books()
        elif choice == 2:
            book = ask_book(library)
            if book is not None:
                user.borrow_book(book)
        elif choice == 3:
            book = ask_book(library)
            if book is not None:
                user.return_book(book)
        elif choice == 4:
            user.list_borrowed_books()
        elif choice == 5:
            library.save(DATA_FILE)
            print("Kaydedildi, görüşmek üzere!")
            break
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()
