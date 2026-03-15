from PySide6.QtCore import QPoint
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPolygon
from decorators import subscribe
from events import Circle, Square, Triangle, ClearCanvas, ScaleFactor


class Canvas(QWidget):

    def __init__(self, bus):
        super().__init__()

        self.shapes = []
        bus.register(self)  #!!!!

    def universal_draw_function(self, event):
        self.shapes.append(event)
        self.update()

    @subscribe
    def add_circle(self, event: Circle):
        self.universal_draw_function(event)

    @subscribe
    def add_square(self, event: Square):
        self.universal_draw_function(event)

    @subscribe
    def add_triangle(self, event: Triangle):
        self.universal_draw_function(event)

    @subscribe
    def clear_canvas(self, event: ClearCanvas):
        self.universal_draw_function(event)

    @subscribe
    def scale_shapes(self, event: ScaleFactor):
        factor = event.factor
        if factor <= 0:
            return
        new_shapes = []
        for shape in self.shapes:
            if isinstance(shape, Circle):
                new_shapes.append(Circle(radius=shape.radius*factor))
            elif isinstance(shape, Square):
                new_shapes.append(Square(size=shape.size*factor))
            elif isinstance(shape, Triangle):
                new_shapes.append(Triangle(size=shape.size*factor))
        self.shapes = new_shapes
        self.update()

    def paintEvent(self, e):

        painter = QPainter(self)

        cx = self.width() / 2
        cy = self.height() / 2

        for shape in self.shapes:

            if isinstance(shape, Circle):
                r = shape.radius
                painter.drawEllipse(cx - r, cy - r, 2*r, 2*r)
            elif isinstance(shape, Square):
                s = shape.size
                painter.drawRect(cx - s/2, cy - s/2, s, s)
            elif isinstance(shape, Triangle):
                s = shape.size
                points = [
                    (cx, cy - s),
                    (cx - s, cy + s),
                    (cx + s, cy + s)
                ]
                points_2 = [QPoint(x,y) for x,y in [tuple(map(int,p)) for p in points]]
                polygon = QPolygon(points_2)

                painter.drawPolygon(polygon)