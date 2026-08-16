
class goa:
    name = ""
    drink = ""

    def party(self):
        print("Let's party")

    def beach(self):
        print("Enjoying the beach")
# object
kumar = goa()
dk = goa()
kumar.drink = "cool drinks"
kumar.name = "Kumar"

dk.name = "DK"
dk.drink = "Thumps up"

print(kumar.name)
print(kumar.drink)

print(dk.name)
print(dk.drink)

kumar.party()
kumar.beach()

dk.party()
dk.beach()



class laptop:
    price = 0
    processor = ""
    ram = ""

    def display(self):
        print(price,processor,ram)


hp = laptop()
hp.price = 50000
hp.processor = "15"
hp.ram = "8GB"

print(hp.price,hp.processor,hp.ram)

dell = laptop()

dell = laptop()
dell.price = 70000
dell.processor = "16"
dell.ram = "12GB"

print(dell.price,dell.processor,dell.ram)

lenovo = laptop()









