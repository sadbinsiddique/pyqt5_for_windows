import os

import sys

from PyQt5.uic import loadUi

from public import resource_rc

from PyQt5.QtWidgets import QDialog



class Screen(QDialog):
    def __init__(self):
        super().__init__()
        ui_path = os.path.join(os.path.dirname(__file__), "..", "view", "dashboard.ui")
        loadUi(ui_path, self)
        self.initSidebar()
        self.changeWindeow()

    def set_main_widget(self, widget):
        self.main_widget = widget

    def initSidebar(self):

        if hasattr(self, "widget"):
            self.widget.hide()

        if hasattr(self, "horizontalLayout_3"):
            for i in range(self.horizontalLayout_3.count()):
                widget = self.horizontalLayout_3.itemAt(i).widget()
                if widget:
                    widget.hide()

        if hasattr(self, "btn_logout") or hasattr(self, "_btn_logout"):
            self.btn_logout.clicked.connect(self.logout)
            self._btn_logout.clicked.connect(self.logout)
    
    def logout(self):
        sys.exit()  

    def changeWindeow(self):
        if hasattr(self, "btn_dashboard") or hasattr(self, "_btn_dashboard"):
            self.btn_dashboard.clicked.connect(lambda: self.switchToPage(0))
            self._btn_dashboard.clicked.connect(lambda: self.switchToPage(0))

        if hasattr(self, "btn_customer") or hasattr(self, "_btn_customer"):
            self.btn_customer.clicked.connect(lambda: self.switchToPage(1))
            self._btn_customer.clicked.connect(lambda: self.switchToPage(1))
        
        if hasattr(self, "btn_order") or hasattr(self, "_btn_order"):
            self.btn_order.clicked.connect(lambda: self.switchToPage(2))
            self._btn_order.clicked.connect(lambda: self.switchToPage(2))

        if hasattr(self, "btn_invoice") or hasattr(self, "_btn_invoice"):
            self.btn_invoice.clicked.connect(lambda: self.switchToPage(3))
            self._btn_invoice.clicked.connect(lambda: self.switchToPage(3))

        if hasattr(self, "btn_due_payment") or hasattr(self, "_btn_due_payment"):
            self.btn_due_payment.clicked.connect(lambda: self.switchToPage(4))
            self._btn_due_payment.clicked.connect(lambda: self.switchToPage(4))

        if hasattr(self, "btn_setting") or hasattr(self, "_btn_setting"):
            self.btn_setting.clicked.connect(lambda: self.switchToPage(5))
            self._btn_setting.clicked.connect(lambda: self.switchToPage(5))
  
    def switchToPage(self, index):
        self.stackedWidget.setCurrentWidget(self.stackedWidget.widget(index))
        # Uncheck all buttons first
        for btn_name in ["btn_dashboard", "_btn_dashboard", "btn_customer", "_btn_customer", "btn_order", "_btn_order", "btn_invoice", "_btn_invoice", "btn_due_payment", "_btn_due_payment", "btn_setting", "_btn_setting"]:
            if hasattr(self, btn_name):
                getattr(self, btn_name).setChecked(False)
        
        # Check only the active button
        if index == 0:
            if hasattr(self, "btn_dashboard"):
                self.btn_dashboard.setChecked(True)
            if hasattr(self, "_btn_dashboard"):
                self._btn_dashboard.setChecked(True)
        elif index == 1:
            if hasattr(self, "btn_customer"):
                self.btn_customer.setChecked(True)
            if hasattr(self, "_btn_customer"):
                self._btn_customer.setChecked(True)
        elif index == 2:
            if hasattr(self, "btn_order"):
                self.btn_order.setChecked(True)
            if hasattr(self, "_btn_order"):
                self._btn_order.setChecked(True)
        elif index == 3:
            if hasattr(self, "btn_invoice"):
                self.btn_invoice.setChecked(True)
            if hasattr(self, "_btn_invoice"):
                self._btn_invoice.setChecked(True)
        elif index == 4:
            if hasattr(self, "btn_due_payment"):
                self.btn_due_payment.setChecked(True)
            if hasattr(self, "_btn_due_payment"):
                self._btn_due_payment.setChecked(True)
        elif index == 5:
            if hasattr(self, "btn_setting"):
                self.btn_setting.setChecked(True)
            if hasattr(self, "_btn_setting"):
                self._btn_setting.setChecked(True)

        # Show or hide widgets based on the selected page