from PySide6.QtWidgets import QWidget, QPushButton, QVBoxLayout, QInputDialog
from events import Circle, Square, Triangle, ClearCanvas, ScaleFactor


class Controls(QWidget):

    def __init__(self, bus):
        super().__init__()

        self.bus = bus

        layout = QVBoxLayout(self)

        buttons = [QPushButton("Circle"),
        QPushButton("Square"),
        QPushButton("Triangle"),

        QPushButton("Clear canvas"),
        QPushButton("scale shapes")]

        for button in buttons:
            layout.addWidget(button)

        events = [Circle, Square, Triangle,
                  ClearCanvas]

        buttons[0].clicked.connect(lambda: bus.publish(Circle(60)))
        buttons[1].clicked.connect(lambda: bus.publish(Square(40)))
        buttons[2].clicked.connect(lambda: bus.publish(Triangle(40)))

        buttons[3].clicked.connect(lambda: bus.publish(ClearCanvas()))
        buttons[4].clicked.connect(self.scale_shapes_dialog)

    def scale_shapes_dialog(self):
        factor, ok = QInputDialog.getInt(self,
                                         "Scale shapes",
                                         'Enter scale factor (>0):', 0, 0)
        if ok:
            self.bus.publish(ScaleFactor(factor))