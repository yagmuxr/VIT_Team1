"""Kitap sınıfları: Book (temel sınıf), Novel ve Magazine (alt sınıflar)."""


class Book:
    """Kütüphanedeki bir kitap. (Görev: OOP 2, #15)"""

    def __init__(self, title, author, publication_year, is_borrowed=False, borrowed_by=None):
        """title, author, publication_year, is_borrowed, borrowed_by özelliklerini ayarla."""
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.is_borrowed = is_borrowed
        self.borrowed_by = borrowed_by

    def show_info(self):
        """Başlık, yazar, yıl ve durumu (rafta / ödünçte) yazdır."""
        status = "ödünçte" if self.is_borrowed else "rafta"
        print(f"{self.title} - {self.author} ({self.publication_year}) [{status}]")

    def borrow(self, user):
        """Kitabı user'a ödünç ver. Başarılıysa True, zaten ödünçteyse False döndür."""
        if self.is_borrowed:
            return False
        self.is_borrowed = True
        self.borrowed_by = user
        return True

    def return_book(self):
        """Kitabı iade al. Başarılıysa True, zaten raftaysa False döndür."""
        if not self.is_borrowed:
            return False
        self.is_borrowed = False
        self.borrowed_by = None
        return True

    def to_dict(self):
        """Kitabı JSON'a yazılabilecek bir sözlük olarak döndür ("type": "Book")."""
        borrowed_name = None if self.borrowed_by is None else getattr(self.borrowed_by, "name", self.borrowed_by)
        return {"type": "Book", "title": self.title, "author": self.author, "publication_year": self.publication_year, "is_borrowed": self.is_borrowed, "borrowed_by": borrowed_name}


class Novel(Book):
    """Roman: Book + genre. (Görev: OOP 3, #16)"""

    def __init__(self, title, author, publication_year, genre, is_borrowed=False, borrowed_by=None):
        """super().__init__(...) çağır, sonra genre'yi ayarla."""
        pass

    def show_info(self):
        """super().show_info() + tür bilgisi."""
        pass

    def to_dict(self):
        """super().to_dict() + "type": "Novel" ve "genre"."""
        pass


class Magazine(Book):
    """Dergi: Book + issue. (Görev: OOP 3, #16)"""

    def __init__(self, title, author, publication_year, issue, is_borrowed=False, borrowed_by=None):
        """super().__init__(...) çağır, sonra issue'yu ayarla."""
        pass

    def show_info(self):
        """super().show_info() + sayı bilgisi."""
        pass

    def to_dict(self):
        """super().to_dict() + "type": "Magazine" ve "issue"."""
        pass
