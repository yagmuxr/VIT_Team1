"""Admin işlemleri sayfası."""

from PyQt6.QtWidgets import QWidget


class AdminMenuPage(QWidget):
    def __init__(self, main):
        super().__init__()
        self.main = main  # sayfa değiştirmek için: self.main.go("sayfa_adi")
