
def painter():
    print("Painting")

painter()

def painter(msg):
    print(msg)
painter("Painter from caller")
painter("paint my house")
    

def add():
    a = int(input())
    b = int(input())
    print("addition: ",a+b)
#add()

def sub():
    a = int(input())
    b = int(input())
    print("subtraction: ",a-b)
#sub()

def findOddOrEven(num):
    if(num%2==0):
        print("Even")
    else:
        print("Odd")

#num = int(input("Enter the number: "))
#findOddOrEven(num)


def printRange(a,b,val):
    for i in range(a,b):
        print(i)
    for i in val:
        print(i)

val = [1,2,3,4,5,6,7,8,9]
#a = int(input("Enter the start: "))
#b = int(input("Enter the end: "))
#printRange(a,b,val)


def mul():
    return 10*10

res = mul()
print(res)

def div():
    return 100/10
res = div()
print(res)


s_username = "Kumar"
s_password = "123"

uname = input("Enter the username:")
password = input("Enter the password:")

def validate():
    if(s_username==uname and s_password == password):
        print("valid")
    else:
        print("Not valid")
validate()        
























#function
