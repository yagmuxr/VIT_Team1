"""Giriş sayfası."""

from PyQt6.QtWidgets import QWidget
from login_ui import Ui_Form
from PyQt6.QtWidgets import QApplication


class LoginPage(QWidget, Ui_Form):
    def __init__(self, main):
        super().__init__()
        self.setupUi(self)
        self.main = main  # sayfa değiştirmek için: self.main.go("sayfa_adi")
        self.login_button.clicked.connect(self.login)
        self.close_button.clicked.connect(QApplication.quit)       

    def login(self):
        username = self.username_input.text()
        password = self.password_input.text()

        self.main.is_admin = (username == "admin")
        self.main.go_preferences()