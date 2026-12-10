text = "Welcome to Python Programming"

# String operations
print("Original:", text)
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Title:", text.title())

# String length
print("Length:", len(text))

# Replace text
print(text.replace("Python", "Java"))

# Split string
words = text.split()
print("Words:", words)

# Join strings
result = "-".join(words)
print("Joined:", result)

# String slicing
print("First 7 characters:", text[:7])

# Reverse string
print("Reverse:", text[::-1])

# Check substring
print("Python" in text)