# class variables vs instance variables
class Employee:
  company = "UBS"
  def __init__(self,name,employee_id,basic_salary):
    self.name = name
    self.employee_id = employee_id
    self.basic_salary = basic_salary

  def annual_salary(self):
    return self.basic_salary*12
  def calculate_bonus(self):
    if(self.basic_salary*12>800000):
      return 0.1*self.basic_salary*12
    return 0
  def display_details(self):
    print(self.basic_salary)
    print(self.employee_id)
    print(self.name)