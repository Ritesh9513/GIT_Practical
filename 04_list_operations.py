# 04 - LIST OPERATIONS
# Lists are ordered, allow duplicates, and are mutable (changeable).

subjects = ["Python", "Java", "SQL", "Python"]
print("Original list:", subjects)
print("First item:", subjects[0])
print("Last item:", subjects[-1])
print("Slice [1:3]:", subjects[1:3])
print("Number of items:", len(subjects))

print("\n=== ADD ITEMS ===")
subjects.append("Power BI")             # Add one item at the end
print("append:", subjects)
subjects.insert(1, "C Programming")     # Add at a chosen index
print("insert:", subjects)
subjects.extend(["HTML", "CSS"])        # Add multiple items
print("extend:", subjects)

print("\n=== UPDATE AN ITEM ===")
subjects[0] = "Advanced Python"
print("After update:", subjects)

print("\n=== REMOVE ITEMS ===")
subjects.remove("Java")                 # Removes first matching value
print("remove:", subjects)
removed_item = subjects.pop()           # Removes and returns last item
print("pop returned:", removed_item)
print("After pop:", subjects)
del subjects[0]                         # Delete by index
print("After del:", subjects)

print("\n=== SEARCH AND COUNT ===")
print("'Python' in list:", "Python" in subjects)
print("Count of Python:", subjects.count("Python"))
# index() returns the first matching position; value must exist.
print("Index of SQL:", subjects.index("SQL"))

print("\n=== ORDERING ===")
numbers = [40, 10, 30, 20]
numbers.sort()
print("Ascending:", numbers)
numbers.sort(reverse=True)
print("Descending:", numbers)
numbers.reverse()
print("Reversed current order:", numbers)

