"""Admin işlemleri sayfası."""

from PyQt6.QtWidgets import QApplication, QHeaderView, QWidget

from admin_menu_ui import Ui_Form


class AdminMenuPage(QWidget, Ui_Form):
    def __init__(self, main):
        super().__init__()
        self.main = main  # sayfa değiştirmek için: self.main.go("sayfa_adi")
        self.setupUi(self)

        # Sütunlar pencereyle birlikte eşit genişlesin (Designer'da bu ayar yok)
        header = self.events_table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        self.return_button.clicked.connect(lambda: self.main.go("preferences_admin"))
        self.exit_button.clicked.connect(QApplication.quit)
        # event_record_button ve mail_button sonraki haftalarda bağlanacak
