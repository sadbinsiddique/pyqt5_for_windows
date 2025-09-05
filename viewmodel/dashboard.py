import os

from PyQt5.QtWidgets import QDialog
from PyQt5.uic import loadUi

import view.qrc.main_rc


class Screen(QDialog):
    def __init__(self):
        super().__init__()
        ui_path = os.path.join(os.path.dirname(__file__), "..", "view", "dashboard.ui")
        loadUi(ui_path, self)

    def set_main_widget(self, widget):
        self.main_widget = widget
