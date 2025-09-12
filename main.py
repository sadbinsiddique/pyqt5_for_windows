import sys

from PyQt5.QtGui import QIcon

from viewmodel import dashboard

from PyQt5.QtCore import QCoreApplication

from PyQt5.QtWidgets import QApplication, QStackedWidget


class App:
    def __init__(self):
        self.widget = QStackedWidget()
        self.setup_windows()

    def setup_windows(self):
        # Create instance of dashboard window
        self.dashboard_window = dashboard()
        self.dashboard_window.set_main_widget(self.widget)

        # Add dashboard window to the main stack
        self.widget.addWidget(self.dashboard_window)

    def show(self):
        self.widget.show()

    def get_widget(self):
        return self.widget


if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Set application name
    app.setApplicationName("Vital Glow")
    app.setApplicationDisplayName("Vital Glow Lifestyle")
    app.setOrganizationName("Vital Glow Lifestyle")
    app.setOrganizationDomain("vitalglowlifestyle.com")
    
    # Set application icon from resources
    app.setWindowIcon(QIcon(":/logo/logo.png"))
    
    # Alternative way to set the application name using QCoreApplication
    QCoreApplication.setApplicationName("Vital Glow")
    
    main_app = App()
    
    # Set window title and icon for the main widget
    main_app.get_widget().setWindowTitle("Dashboard")
    main_app.get_widget().setWindowIcon(QIcon(":/logo/logo.png"))
    
    main_app.show()
    sys.exit(app.exec_())
