class Rectangle:
  def __init__(self,length,breadth):
    if length<=0 or breadth<=0: raise ValueError("Invalid Length or Breadth")
    self.length = length
    self.breadth = breadth
  def area(self):
    return self.length*self.breadth
  def perimeter(self):
    return 2*(self.length + self.breadth)
  def is_square(self):
    return self.length == self.breadth



try:
  a1=Rectangle(-10,10)
except ValueError as e:
  print(e)

a1=Rectangle(10,10)
print(a1.is_square())