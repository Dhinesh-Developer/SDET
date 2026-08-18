# file handling

# syntax: file = open("filename.txt","mode")

#| Mode   | Meaning         |
#| ------ | --------------- |
#| `"r"`  | Read            |
#| `"w"`  | Write           |
#| `"a"`  | Append          |
#| `"x"`  | Create new file |
#| `"rb"` | Read binary     |
#| `"wb"` | Write binary    |

file = open("data.txt","w")
file.write("Hello python")
file.write("\nI am learning file handling")
file.write("\nNew content")
file.close()

# read

file = open("data.txt","r")
data = file.read()
print(data)
file.close()

# append

file = open("data.txt","a")
file.write("\nThis is new content")
file.close()


# better way: because automattically close the files.

with open("student.txt","w") as file:
    file.write("Name: dhinesh\n")
    file.write("Age: 20\n")

with open("student.txt","r") as file:
    data = file.read()

print(data)





