
class laptop:
    def __init__(self):
        self.price = 0
        self.ram = ""
        self.processor = ""

    def display(self):
        print("Display")
        print("PRICE: ",self.price)
        print("RAM: ",self.ram)
        print("PROCESSOR: ",self.processor)

hp = laptop()
#50000,"8GB","INTEL"
hp.price=50000
hp.ram="8GB"
hp.processor = "INTEL"
hp.display()

