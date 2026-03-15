from dataclasses import dataclass


class ShapeEvent:
    pass


@dataclass
class Circle(ShapeEvent):
    radius: float


@dataclass
class Square(ShapeEvent):
    size: float


@dataclass
class Triangle(ShapeEvent):
    size: float

@dataclass
class ClearCanvas:
    pass

@dataclass
class ScaleFactor:
    factor: int # > 0