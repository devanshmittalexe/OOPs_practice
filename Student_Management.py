class Student:
  def __init__(self, name, roll_number, marks):
    self.name = name
    self.roll_number = roll_number
    self.marks = marks

  def display_details(self):
    print("name:", self.name)
    print("roll_number:", self.roll_number)
    print("marks:", self.marks)

  def is_passed(self):
    if self.marks >=40:
      return True
    else: return False;

ob = Student("Devansh",58, 100);
ob.display_details();
print(ob.is_passed());