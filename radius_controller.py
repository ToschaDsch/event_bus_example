# radius_controller.py

from events import RadiusEntered, RadiusValid, RadiusInvalid


class RadiusController:

    def __init__(self, bus):
        self.bus = bus
        bus.subscribe(RadiusEntered, self.validate)

    def validate(self, event: RadiusEntered):
        if event.radius > 55:
            self.bus.publish(RadiusValid(event.radius))
        else:
            self.bus.publish(RadiusInvalid("Radius must be > 55"))