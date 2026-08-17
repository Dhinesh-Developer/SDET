# Abstraction

from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):

    def sound(self):
        print("Dob Barks")

dog = Dog()
dog.sound()

# Example 2

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class UPI(Payment):

    def pay(self, amount):
        print(f"Paid {amount} using UPI")

class Card(Payment):

    def pay(self, amount):
        print(f"Paid {amount} using Card")

upi = UPI()
card = Card()

upi.pay(100)
card.pay(100)




