
# polymorphism

class Animal:
    def sound(self):
        print("Animal sounds")

class Cat(Animal):
    def sound(self):
        print("cat sounds")

class Dog(Animal):
    def sound(self):
        print("Dog sounds")

cat = Cat()
dog = Dog()

print(cat.sound())
print(dog.sound())

class Developer:
    def work(self):
        print("Developers writes code")

class Tester:
    def work(self):        
        print("tester is testing")

def start_work(employee):
    employee.work()

dev = Developer()
test = Tester()

start_work(dev)
start_work(test)

