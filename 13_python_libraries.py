# Math library
import math

print("Square root:", math.sqrt(25))
print("Power:", math.pow(2, 3))
print("Factorial:", math.factorial(5))


# Random library
import random

print("Random number:", random.randint(1, 100))
print("Random choice:", random.choice(["Python", "Java", "C++"]))


# Date and time
from datetime import datetime

current_time = datetime.now()

print("Current date and time:", current_time)
print("Current year:", current_time.year)


# JSON library
import json

student = {
    "name": "John",
    "age": 22
}

json_data = json.dumps(student, indent=4)

print(json_data)