# instance method

class Student:
    def display(self):
        print("Student")
obj = Student()
obj.display()        


# ckass method

class student:
    college = "KIOT"

    @classmethod
    def display_college(cls):
        print(cls.college)
student.display_college()

class vehicle:
    brand = "Dummy"

    @classmethod
    def display_brand(cls):
        print(cls.brand)
vehicle.display_brand()        


# static method

class calculator:

    @staticmethod
    def add(a,b):
        return a+b

print(calculator.add(10,10))

class info:

    @staticmethod
    def information(msg):
        print(msg)

print(info.information("This message is from DK, placed in Expleo solutions!!"))        





