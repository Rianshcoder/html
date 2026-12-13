class Rectangle:
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    def Area(self):
        return self.length * self.breadth

R1 = Rectangle(12,7)
print("Area is",R1.Area())