from point_9 import Point
import math

class Circle:
    def __init__(self, center: Point, radius):
        self.center = center
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def circumference(self):
        return 2 * math.pi * self.radius

    def display(self):
        return (
            f"\nCenter: {self.center.display()}, "
            f"\nRadius: {self.radius}, "
            f"\nArea: {self.area():.2f}, "
            f"\nCircumference: {self.circumference():.2f}"
        )
