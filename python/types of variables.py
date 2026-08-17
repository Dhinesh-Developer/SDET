class phone():
    chargerType = "C-TYPE"
    def __init__(self,brand,price):
        self.brand = brand
        self.price = price
    def display(self):
        print("Brand:",self.brand)
        print("Price:",self.price)
        print("Charging-type:",self.chargerType)

samsung = phone("SAMSUNG",20000)
samsung.display()
samsung.chargerType = "B-TYPE"
samsung.display()
