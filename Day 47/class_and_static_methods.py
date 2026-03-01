# class variable
# class Student:
#     school = "ABC School"
#     def __init__(self, name):
#         self.name = name
#     @classmethod
#     def change_school(cls, new_name):
#         cls.school = new_name

# Student.change_school("XYZ School")

# class MathUtils:
#     @staticmethod
#     def add(a, b):
#         return a + b
# print(MathUtils.add(10, 20))

class Bank:
    bank_name = "My Bank"
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    def show(self):
        print(self.name, self.balance)
    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name
    @staticmethod
    def is_valid_amount(amount):
        return amount > 0
    
b1 = Bank("Aman", 1000)
Bank.bank_name = "Aman's Bank"
b1.show()
print(Bank.is_valid_amount(1000))
print(b1.bank_name)