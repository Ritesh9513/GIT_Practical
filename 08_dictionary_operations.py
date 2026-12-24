# 08 - DICTIONARY OPERATIONS
# A dictionary stores key-value pairs. Keys must be unique.

student = {
    "name": "Asha",
    "age": 21,
    "course": "Computer Science",
    "marks": 86
}
print("Dictionary:", student)
print("Student name:", student["name"])
print("Age using get():", student.get("age"))
print("Missing key using get():", student.get("city", "Not available"))

print("\n=== ADD AND UPDATE ===")
student["city"] = "Sangli"       # Add a new key-value pair
student["marks"] = 90            # Update an existing value
student.update({"year": 3, "active": True})
print("After add/update:", student)

print("\n=== REMOVE ===")
removed_value = student.pop("active")
print("pop returned:", removed_value)
print("After pop:", student)
# del student["year"]            # Uncomment to delete a specific key

print("\n=== KEYS, VALUES, ITEMS ===")
print("Keys:", student.keys())
print("Values:", student.values())
print("Key-value pairs:", student.items())


print("\n=== CHECK KEY AND LENGTH ===")
print("'name' in student:", "name" in student)
print("Number of key-value pairs:", len(student))

