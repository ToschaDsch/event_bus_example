# status_widget.py

from PySide6.QtWidgets import QLabel
from events import RadiusInvalid, RadiusValid


class StatusWidget(QLabel):

    def __init__(self, bus):
        super().__init__("Enter radius")

        bus.subscribe(RadiusInvalid, self.error)
        bus.subscribe(RadiusValid, self.ok)

    def error(self, event: RadiusInvalid):
        self.setText(event.message)

    def ok(self, event: RadiusValid):
        self.setText(f"Circle radius {event.radius}")