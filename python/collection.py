# List
a = [1,2,3,4,5]
print(a)
a.append(6)
print(a)

a.append(6)
print(a)
a.insert(0,100)
print(a)

print(a[0])
print(a[1])

a[0] = 11
print(a)

# pop accepts only index
a.pop(5)
print(a)

# last value pop
a.pop()
print(a)

b = [11,22,33]
a.extend(b)
print(a)

# Tuple
# allows duplicate,  any data type can be stored, we cannot modify the tuple item, we cannot add or remove

a=(1,2,3,4,5)
print(a)
b = list(a)
print(b)
b.append(5)
b.pop()
b.extend([1,2,3])
print(b)


# set
# do not allow duplicates,duplicates values will be removed, any type of data van be stored, sets are unordered

a = {1,2,3,4,5}
a.add(10)
a.add(100)
a.remove(4)
a.pop() # removing the any data, because unordered
print(a)


# dictionary

a = {"name":"kumar",
     "age":10,
     "location":"salem",
     "students":["bala","kavin"]
     }
print(a)
print(a.keys())
print(a.values())

a["color"] = "red"
a["age"] = 20
print(a)

del a["age"]
print(a)
a.clear()
print(a)




















































