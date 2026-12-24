# 05 - TUPLE OPERATIONS
# Tuples are ordered and allow duplicates, but are immutable.

days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Monday")
print("Tuple:", days)
print("First item:", days[0])
print("Last item:", days[-1])
print("Slice:", days[1:4])
print("Length:", len(days))
print("Count Monday:", days.count("Monday"))
print("Index of Wednesday:", days.index("Wednesday"))
print("'Friday' in days:", "Friday" in days)



print("\n=== TUPLE UNPACKING ===")
student = ("Asha", 21, "Computer Science")
student_name, student_age, student_course = student
print("Name:", student_name)
print("Age:", student_age)
print("Course:", student_course)
