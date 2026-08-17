# inherintance

class Animal:
    def eat(self):
        print("Animal eats")

class Dog(Animal):
    def bark(self):
        print("Dog Bark")

dog = Dog()
dog.eat()
dog.bark()        

class vehicle:
    def start(self):
        print("Vehicle started")

class Car(vehicle):
    def stop(self):
        print("Car stopped")

car = Car()
car.start()
car.stop()