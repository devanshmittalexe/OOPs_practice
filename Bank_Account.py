class BankAccount:
  def __init__(self, account_holder, balance):
    self.account_holder = account_holder
    if balance<0:
      raise ValueError("Invalid Balance")
    self.balance = balance

  def deposit(self,amount):
    if amount>0:
      self.balance+=amount
      print("Amount added to your account")
      print("Your current balance is: ", self.balance)

    else: print("Invalid amount")

  def withdraw(self,amount):
    if amount>0:
      if(self.balance>=amount):
        self.balance-=amount
        print("amount withdrawn")
      else:
        print("Not enough money")
    else:
      print("invalid amount")

  def check_balance(self):
    return self.balance;

a1 = BankAccount("Dev",10000)
a2 = BankAccount("Gareeb",1)

print(a1.check_balance())
print(a2.check_balance())

a1.withdraw(-1)
a2.withdraw(100)

a1.deposit(50)

try:
  a3=BankAccount("dev",-500)
except ValueError as e:
  print(e)

try:
  a3=BankAccount("dev",500)
except ValueError as e:
  print(e)

print(a3.check_balance())