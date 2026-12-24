# 07 - SET OPERATIONS
# Sets store unique items. They are mutable, but are not indexed or ordered.

numbers = {10, 20, 30, 20, 10}
print("Set (duplicates removed):", numbers)
print("Number of unique items:", len(numbers))
print("20 is present:", 20 in numbers)

print("\n=== ADD AND REMOVE ===")
numbers.add(40)
print("After add:", numbers)
numbers.update([50, 60])
print("After update:", numbers)
numbers.discard(100)  # Safe even if 100 is absent
numbers.remove(10)    # Removes 10; error if it is absent
print("After removal:", numbers)

print("\n=== SET MATHEMATICS ===")
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("A:", a)
print("B:", b)
print("Union A | B:", a | b)
print("Intersection A & B:", a & b)


