
class student:
    def __init__(self,name,regno):
        self.name = name
        self.regno = regno

    def display(self):
       print("Name:",self.name)
       print("Registor Name:",self.regno)

s1 = student("kumar","2k23cse")
s1.display()


class Fruit:
    def __init__(self,color):
        self.color = color

f1 = Fruit("WHITE")
print(f1.color)


class calculator:
    def __init__(self,num1,num2):
        self.num1 = num1
        self.num2 = num2
    def add(self):
        print("Addition:",self.num1+self.num2)
    def sub(self):
        print("Subtraction:",self.num1-self.num2)

calc = calculator(100,100)
calc.add()
calc.sub()
