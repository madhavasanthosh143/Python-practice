"""Show abstraction, inheritance, and polymorphic method calls.

Expected output: areas: [12.0, 12.57]
"""

from abc import ABC, abstractmethod
from math import pi


class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        """Return the area of this shape."""


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return float(self.width * self.height)


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return pi * self.radius**2


if __name__ == "__main__":
    shapes: list[Shape] = [Rectangle(3, 4), Circle(2)]
    areas = [round(shape.area(), 2) for shape in shapes]
    print(f"areas: {areas}")
