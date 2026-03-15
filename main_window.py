import sys

from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QApplication

from event_bus import EventBus
from canvas import Canvas
from controls import Controls


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        bus = EventBus()

        canvas = Canvas(bus)
        controls = Controls(bus)

        central = QWidget()

        layout = QHBoxLayout(central)
        layout.addWidget(controls)
        layout.addWidget(canvas)

        self.setCentralWidget(central)

def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    window.resize(500, 500)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()