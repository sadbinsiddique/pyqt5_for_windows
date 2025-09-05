import sys

from PyQt5.QtWidgets import QApplication, QStackedWidget

from viewmodel import dashboard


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
    main_app = App()
    main_app.show()
    sys.exit(app.exec_())
