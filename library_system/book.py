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

    def __init__(self, title, author, publication_year, genre,
                 is_borrowed=False, borrowed_by=None):
        super().__init__(title, author, publication_year,
                         is_borrowed, borrowed_by)
        self.genre = genre

    def show_info(self):
        super().show_info()
        print(f"   Tür: {self.genre}")

    def to_dict(self):
        d = super().to_dict()
        d["type"] = "Novel"
        d["genre"] = self.genre
        return d

class Magazine(Book):

    def __init__(self, title, author, publication_year, issue, is_borrowed=False, borrowed_by=None):
        super().__init__(title, author, publication_year, is_borrowed, borrowed_by)
        self.issue = issue

    def show_info(self):
        super().show_info()
        print(f"   Sayı: {self.issue}")

    def to_dict(self):
        d = super().to_dict()
        d["type"] = "Magazine"
        d["issue"] = self.issue
        return d