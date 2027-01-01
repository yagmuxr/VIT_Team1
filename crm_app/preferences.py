"""Normal kullanıcı menüsü."""

from PyQt6.QtWidgets import QApplication, QWidget

from preferences_ui import Ui_Form


class PreferencesPage(QWidget, Ui_Form):
    def __init__(self, main):
        super().__init__()
        self.main = main  # sayfa değiştirmek için: self.main.go("sayfa_adi")
        self.setupUi(self)

        self.applications_button.clicked.connect(lambda: self.main.go("applications"))
        self.mentor_interview_button.clicked.connect(lambda: self.main.go("mentor_interview"))
        self.interviews_button.clicked.connect(lambda: self.main.go("interviews"))
        self.close_button.clicked.connect(QApplication.quit)