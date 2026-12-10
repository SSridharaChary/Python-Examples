# 1. Factorial

def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result

print("Factorial:", factorial(5))


# 2. Fibonacci Series

a, b = 0, 1

for i in range(10):
    print(a, end=" ")
    a, b = b, a + b

print()


# 3. Prime Number Check

number = 17

if number > 1:
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime Number")
else:
    print("Not Prime")


# 4. Palindrome Check

text = "madam"

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


# 5. Find Largest Number

numbers = [10, 25, 5, 40, 15]

print("Largest number:", max(numbers))


# 6. Swap Two Numbers

a = 10
b = 20

a, b = b, a

print("a =", a)
print("b =", b)


# 7. Sum of List Elements

numbers = [10, 20, 30, 40]

print("Sum:", sum(numbers))