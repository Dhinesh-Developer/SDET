# class,instance variables

class student:

    college = "KIOT" # class variable

    def __init__(self,name):
        self.name = name   #instance variable

s1 = student("Dhinesh")
s2 = student("kumar")
print(s1.college)
print(s1.college)
print(s1.name)
print(s2.name)        


# Example 2

class Employee:
    company = "ABC" # class variable

    def __init__(self, name):
        self.name = name

emp = Employee("kumar")
print(emp.name)
print(emp.company)        