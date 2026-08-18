
try:
    res = 10/2
    print(res)
except:
    print("Something went wrong")


try:
    num = int(input("Enter the number"))
    print(num)
except:
    print("Invalid input")


try:
    res = 10/0
except ZeroDivisionError:
    print("Cannot divide by zero")


try:
    num = int("abc")
except ValueError:
    print("Invalid Error")            


# else executes when no errors occurs in the try block

try:
    res = 10/2
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("res: ",res) 

# finally always executes

try:
    res = 10/2
    print(res)
except ZeroDivisionError:
    print("Error")
finally:
    print("Program terminated")

try:
    file = open("data.txt","r")
    print(file.read())
except FileNotFoundError:
    print("File Not Found")
finally:
    print("closing operation completed")                               


# raise , used when manually you want to generate an exception

age = 15
if age < 15:
    raise ValueError("Age must be 18 or above")

salary = -5000
if salary < 0:
    raise ValueError("Salary cannot be negative")

# custom Exception

class InvalidAgeError(Exception):
    pass

age = 15

if age < 18:
    raise InvalidAgeError("Age must be 18 or above")

class InsufficientBalanceError(Exception):
    pass

balance = 5000
withdraw = 6000

if withdraw > balance:
    raise InsufficientBalanceError("Insufficient balance")

# | Exception           | Meaning                                 |
# | ------------------- | --------------------------------------- |
# | `ValueError`        | Wrong value                             |
# | `TypeError`         | Wrong data type/operation               |
# | `ZeroDivisionError` | Division by zero                        |
# | `IndexError`        | Invalid list/tuple index                |
# | `KeyError`          | Dictionary key doesn't exist            |
# | `FileNotFoundError` | File doesn't exist                      |
# | `NameError`         | Variable doesn't exist                  |
# | `AttributeError`    | Object doesn't have requested attribute |
# | `ImportError`       | Import problem                          |




