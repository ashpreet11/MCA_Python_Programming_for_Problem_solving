from .circle import Circle
from .rectangle import Rectangle

def demo():
    c = Circle(3)
    r = Rectangle(4, 5)

    print("Circle Area (relative import):", c.area())
    print("Rectangle Area (relative import):", r.area())
