"""Kütüphane kullanıcısı."""


class User:
    """Giriş yapabilen ve kitap ödünç alabilen kullanıcı. (Görev: OOP 4, #17)"""

    def __init__(self, name, password, borrowed_books=None):
        """name, password ayarla; borrowed_books None ise boş liste yap."""
        self.name = name
        self.password = password
        if borrowed_books is None:
            borrowed_books = []
        self.borrowed_books = borrowed_books

    def borrow_book(self, book):
        """book.borrow(self) başarılıysa kitabı borrowed_books listesine ekle."""
        if book.borrow(self):
            self.borrowed_books.append(book)
            print(f"{book.title} ödünç alındı.")

    def return_book(self, book):
        """Kitap bu kullanıcıdaysa book.return_book() çağır ve listeden çıkar."""
        if book not in self.borrowed_books:
            print("Bu kitap sende değil.")
        else:
            book.return_book()
            self.borrowed_books.remove(book)
            print(f"{book.title} iade edildi.")

    def list_borrowed_books(self):
        """Ödünç alınan kitapları yazdır (liste boşsa mesaj ver)."""
        if not self.borrowed_books:
            print("Ödünç aldığın kitap yok.")
        else:
            for book in self.borrowed_books:
                book.show_info()

    def to_dict(self):
        """{"name", "password", "borrowed_books": [kitap başlıkları]} döndür."""
        return {
            "name": self.name,
            "password": self.password,
            "borrowed_books": [book.title for book in self.borrowed_books],
        }
