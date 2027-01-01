"""Admin menüsü."""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QWidget

from preferences_admin_ui import Ui_Form


class PreferencesAdminPage(QWidget, Ui_Form):
    def __init__(self, main):
        super().__init__()
        self.main = main
        self.setupUi(self)
        self.admin_label.setStyleSheet("color: #5F7161; font-size: 20px; font-weight: bold;")
        self.frame.layout().removeWidget(self.admin_label)
        self.frame.layout().insertWidget(0, self.admin_label)
        self.admin_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.admin_label.setFixedHeight(40)

        self.applications_button.clicked.connect(lambda: self.main.go("applications"))
        self.mentor_interview_button.clicked.connect(lambda: self.main.go("mentor_interview"))
        self.interviews_button.clicked.connect(lambda: self.main.go("interviews"))
        self.admin_button.clicked.connect(lambda: self.main.go("admin_menu"))
        self.close_button.clicked.connect(QApplication.quit)