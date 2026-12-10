# Simple function
def greet():
    print("Welcome to Python!")

greet()


# Function with parameters
def add(a, b):
    return a + b

result = add(10, 20)
print("Addition:", result)


# Default arguments
def welcome(name="Guest"):
    print("Hello", name)

welcome()
welcome("John")


# Lambda function
square = lambda x: x * x

print("Square:", square(5))


# Recursive function
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial:", factorial(5))