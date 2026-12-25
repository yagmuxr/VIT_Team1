"""Kütüphane: kitapları ve kullanıcıları yönetir, verileri JSON'a kaydeder."""

import json
import os

from book import Book, Magazine, Novel
from user import User


class Library:
    """Kitap ve kullanıcı listelerini tutan ana sınıf."""

    # ---- Görev: OOP 5, #18 ----

    def __init__(self, name):
        """name ayarla; books ve users boş liste olsun."""
        self.name = name
        self.books = []
        self.users = []

    def add_book(self, book):
        """Kitabı books listesine ekle."""
        self.books.append(book)

    def add_user(self, user):
        """Aynı isimde kullanıcı yoksa ekle ve True döndür, varsa False."""
        if self.find_user(user.name):
            print("Bu kullanıcı adı alınmış.")
            return False
        self.users.append(user)
        return True

    def show_all_books(self):
        """Tüm kitapları numaralı olarak yazdır (boşsa mesaj ver)."""
        if not self.books:
            print("Kütüphane boş.")
            return
        for i, book in enumerate(self.books, start=1):
            print(f"{i}.", end=" ")
            book.show_info()

    def login(self, name, password):
        """Ad ve şifre eşleşen User nesnesini döndür, yoksa None."""
        user = self.find_user(name)
        if user and user.password == password:
            return user
        return None

    def find_book(self, title):
        """Başlığa göre kitabı döndür (büyük/küçük harf duyarsız), yoksa None."""
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def find_user(self, name):
        """Ada göre kullanıcıyı döndür, yoksa None."""
        for user in self.users:
            if user.name == name:
                return user
        return None
    
    # ---- Görev: OOP 6, #19 ----

    def save(self, file):
        """Tüm kitapları ve kullanıcıları JSON dosyasına kaydet."""
        data = {"name": self.name, "books": [b.to_dict() for b in self.books], "users": [u.to_dict() for u in self.users]}
        folder = os.path.dirname(file)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def load(self, file):
        """JSON dosyasından verileri yükle ve kitap-kullanıcı ilişkilerini geri kur."""
        if not os.path.exists(file):
            return
        try:
            with open(file, encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            print("Kayıt dosyası bozuk, boş kütüphaneyle başlanıyor.")
            return
        for u in data.get("users", []):
            self.add_user(User(u["name"], u["password"]))
        for b in data.get("books", []):
            t = b.get("type")
            if t == "Novel":
                book = Novel(b["title"], b["author"], b["publication_year"], b["genre"])
            elif t == "Magazine":
                book = Magazine(b["title"], b["author"], b["publication_year"], b["issue"])
            else:
                book = Book(b["title"], b["author"], b["publication_year"])
            self.add_book(book)
            if b.get("borrowed_by"):
                user = self.find_user(b["borrowed_by"])
                if user:
                    book.is_borrowed = True
                    book.borrowed_by = user
                    user.borrowed_books.append(book)
