# Absolute imports
from shapes import Circle, Rectangle
from shapes.utils import demo

c = Circle(5)
r = Rectangle(6, 4)

print("Circle Area (absolute import):", c.area())
print("Rectangle Area (absolute import):", r.area())

# Function using relative imports internally
demo()
