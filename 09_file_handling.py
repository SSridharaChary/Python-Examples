# Write to a file
with open("sample.txt", "w") as file:
    file.write("Welcome to Python File Handling!\n")
    file.write("This is a sample file.")

# Read from a file
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)

# Append content
with open("sample.txt", "a") as file:
    file.write("\nNew content added.")

# Read line by line
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())