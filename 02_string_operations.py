# 02 - STRING OPERATIONS
# A string is a sequence of characters. Strings are immutable.

name = "Python Programming"
print("Original:", name)
print("Length:", len(name))
print("First character:", name[0])
print("Last character:", name[-1])
print("First six characters:", name[0:6])
print("Characters from index 7:", name[7:])

print("\n=== STRING OPERATORS ===")
first = "Hello"
second = "Students"
print("Concatenation:", first + " " + second)
print("Repetition:", first * 3)
print("'Python' in name:", "Python" in name)

print("\n=== COMMON STRING METHODS ===")
message = "  welcome to python class  "
print("Uppercase:", message.upper())
print("Lowercase:", message.lower())
print("Title case:", message.title())
print("Remove outer spaces:", message.strip())
print("Replace:", message.replace("python", "programming"))
print("Split into words:", message.split())
print("Starts with spaces:", message.startswith("  "))
print("Count of 'o':", message.count("o"))

