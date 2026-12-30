from PyQt6.QtWidgets import QWidget
from crm_app.applications_ui import Ui_ApplicationsForm

class ApplicationsPage(QWidget):
    def __init__(self, main):
        super().__init__()
        self.main = main
        self.ui = Ui_ApplicationsForm()
        self.ui.setupUi(self)
        self.ui.backButton.clicked.connect(self.go_preferences)

    def go_preferences(self):
        self.main.go("preferences")
