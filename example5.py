
class Shape:
    def __init__(self,color = 'None', shape = 'None'):
        self.color = color
        self.shape = shape


    def area(self):
        pass

    def display(self):
        print("Color:", self.color, "| Shape:", self.shape, "| Area:", self.area())

class Circle(Shape):
        #radius = 0
    def __init__(self,color,radius):
        super().__init__(color,'Circle')
        self.radius = radius


    def area(self):
        return 3.14*(self.radius**2)

class Rectangle(Shape):
    def __init__(self,color,width,height):
        super().__init__(color,'Rectangle')
        self.width = width
        self.height = height

    def area(self):
        return self.width*self.height



c1 = Circle('Green',10)
r1 = Rectangle('Red', 4,6)

c1.display()
r1.display()



