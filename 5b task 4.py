class Shape:
  def area(self):
    return 0


class Square(Shape):

  def __init__(self, side):
    self.side = side

  def area(self):
    return self.side * self.side


class Circle(Shape):

  def __init__(self, radius):
    self.radius = radius

  def area(self):
    return 3.14 * self.radius * self.radius


for s in [Square(4), Circle(3), Shape()]:
  print(type(s).__name__, "area:", s.area())