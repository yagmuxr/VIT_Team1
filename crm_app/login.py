"""Giriş sayfası."""

from PyQt6.QtWidgets import QWidget


class LoginPage(QWidget):
    def __init__(self, main):
        super().__init__()
        self.main = main  # sayfa değiştirmek için: self.main.go("sayfa_adi")
