# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def show(self):
#         print("Student Name:", self.name)
#         if int(self.marks)>=40:
#             print(f"{self.name} Passed")

#         else:
#             print({self.name},"Failed")
# s1=Student("Siam", 100)
# print(s1.name, s1.marks)
# print(s1.show())


class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposite(self, amount):
        self.balance += amount
        print(amount, f" {self.owner} Deposited Successfully")

    def withdraw(self, amount):
        if (amount > self.balance):
            print("Isufficient Balance")
        else:
            self.balance -= amount
            print(amount, f"{self.owner} Withdraw Successfully")

    def show_balance(self):
        print(f"{self.owner}'s Balance -> {self.balance}")

a1 = Account("Siam", 1000)
a1.deposite(500)
a1.withdraw(300)
a1.show_balance()