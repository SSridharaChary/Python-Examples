# List
fruits = ["Apple", "Banana", "Orange"]

fruits.append("Mango")
fruits.remove("Banana")

print("List:", fruits)
print("First fruit:", fruits[0])


# Tuple
colors = ("Red", "Green", "Blue")

print("Tuple:", colors)
print("First color:", colors[0])


# Set
numbers = {1, 2, 3, 3, 4}

numbers.add(5)

print("Set:", numbers)


# Dictionary
student = {
    "name": "John",
    "age": 22,
    "city": "Hyderabad"
}

student["course"] = "Python"

print("Student:", student)
print("Name:", student["name"])

# Dictionary iteration
for key, value in student.items():
    print(key, ":", value)