"""Kütüphane kullanıcısı."""


class User:
    """Giriş yapabilen ve kitap ödünç alabilen kullanıcı. (Görev: OOP 4, #17)"""

    def __init__(self, name, password, borrowed_books=None):
        """name, password ayarla; borrowed_books None ise boş liste yap."""
        pass

    def borrow_book(self, book):
        """book.borrow(self) başarılıysa kitabı borrowed_books listesine ekle."""
        pass

    def return_book(self, book):
        """Kitap bu kullanıcıdaysa book.return_book() çağır ve listeden çıkar."""
        pass

    def list_borrowed_books(self):
        """Ödünç alınan kitapları yazdır (liste boşsa mesaj ver)."""
        pass

    def to_dict(self):
        """{"name", "password", "borrowed_books": [kitap başlıkları]} döndür."""
        pass
