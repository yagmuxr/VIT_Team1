"""Admin menüsü."""

from PyQt6.QtWidgets import QWidget


class PreferencesAdminPage(QWidget):
    def __init__(self, main):
        super().__init__()
        self.main = main  # sayfa değiştirmek için: self.main.go("sayfa_adi")
