# Encapsulation

class BankAccount:

    def __init__(self,balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

account = BankAccount(100000)
res = account.get_balance()
print("Balance: ",res)        



class Student:

    def __init__(self):
        self.__mark = 0

    def set_mark(self,mark):
        self.__mark = mark

    def get_mark(self):
        return self.__mark

obj = Student()
obj.set_mark(100)
print(obj.get_mark())            





