# constructor

class student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

obj1 = student("dhinesh",20)
print(obj1.name)
print(obj1.age)        

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display(self):
        print(self.name)
        print(self.salary)

obj = Employee("kumar",100000000000000)
obj.display()