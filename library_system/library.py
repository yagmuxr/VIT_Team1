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
        pass

    def add_book(self, book):
        """Kitabı books listesine ekle."""
        pass

    def add_user(self, user):
        """Aynı isimde kullanıcı yoksa ekle ve True döndür, varsa False."""
        pass

    def show_all_books(self):
        """Tüm kitapları numaralı olarak yazdır (boşsa mesaj ver)."""
        pass

    def login(self, name, password):
        """Ad ve şifre eşleşen User nesnesini döndür, yoksa None."""
        pass

    def find_book(self, title):
        """Başlığa göre kitabı döndür (büyük/küçük harf duyarsız), yoksa None."""
        pass

    def find_user(self, name):
        """Ada göre kullanıcıyı döndür, yoksa None."""
        pass

    # ---- Görev: OOP 6, #19 ----

    def save(self, file):
        """Tüm kitapları ve kullanıcıları JSON dosyasına kaydet."""
        pass

    def load(self, file):
        """JSON dosyasından verileri yükle ve kitap-kullanıcı ilişkilerini geri kur."""
        pass
