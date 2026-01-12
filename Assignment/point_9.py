class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def display(self):
        return f"\n({self.x}, {self.y})"
