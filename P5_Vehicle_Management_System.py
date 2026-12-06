#inheritance as new concept

class Vehicle:
  def __init__(self,brand,model,speed):
    self.brand = brand
    self.model = model
    self.speed = speed

  def vehicle_info(self):
    print(self.brand)
    print(self.model)
    print(self.speed)

class Car(Vehicle):
 
  def __init__(self,brand,model,speed,number_of_doors):
    super().__init__(brand,model,speed)
    self.number_of_doors = number_of_doors

  def vehicle_info(self):
    super().vehicle_info()
    print(self.number_of_doors)
    
class Bike(Vehicle):

  def __init__(self,brand,model,speed,engine_cc):
    super().__init__(brand,model,speed)
    self.engine_cc = engine_cc

  def vehicle_info(self):
    super().vehicle_info()
    print(self.engine_cc)

class Truck(Vehicle):

  def __init__(self, brand, model, speed,load_capacity):
    super().__init__(brand, model, speed)
    self.load_capacity = load_capacity

  def vehicle_info(self):
    super().vehicle_info()
    print(self.load_capacity)


