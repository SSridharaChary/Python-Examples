# For loop
for i in range(1, 6):
    print("Number:", i)

# While loop
count = 1

while count <= 5:
    print("Count:", count)
    count += 1

# Multiplication table
number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)

# Break statement
for i in range(1, 10):
    if i == 5:
        break
    print(i)

# Continue statement
for i in range(1, 6):
    if i == 3:
        continue
    print(i)