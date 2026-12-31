"""CRM uygulaması - giriş noktası.

Çalıştırmak için:
    cd crm_app
    python main.py
"""

import sys

from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget

from admin_menu import AdminMenuPage
from applications import ApplicationsPage
from interviews import InterviewsPage
from login import LoginPage
from mentor_interview import MentorInterviewPage
from preferences import PreferencesPage
from preferences_admin import PreferencesAdminPage


class MainWindow(QMainWindow):
    """Bütün sayfaları tutan ve aralarında geçiş yapan ana pencere."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("CRM")
        self.resize(1000, 650)

        # Login sayfası, admin girişinde bunu True yapacak
        self.is_admin = False

        # Sayfalar üst üste duran kartlar gibi, her an sadece biri görünür
        self.stack = QStackedWidget()
        self.stack.setStyleSheet("QStackedWidget { background-color: #F5F1EA; }")
        self.setCentralWidget(self.stack)

        self.pages = {
            "login": LoginPage(self),
            "preferences": PreferencesPage(self),
            "preferences_admin": PreferencesAdminPage(self),
            "applications": ApplicationsPage(self),
            "mentor_interview": MentorInterviewPage(self),
            "interviews": InterviewsPage(self),
            "admin_menu": AdminMenuPage(self),
        }
        for page in self.pages.values():
            self.stack.addWidget(page)

        self.go("login")

    def go(self, name):
        """Adı verilen sayfayı öne getirir."""
        self.stack.setCurrentWidget(self.pages[name])

    def go_preferences(self):
        """Admin ise admin menüsünü, değilse normal menüyü açar."""
        if self.is_admin:
            self.go("preferences_admin")
        else:
            self.go("preferences")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
