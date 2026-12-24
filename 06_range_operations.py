# 06 - RANGE OPERATIONS
# range() generates a sequence of integers. The stop value is excluded.

r1 = range(5)
r2 = range(2, 10)
r3 = range(2, 11, 2)

print("range(5) as list:", list(r1))
print("range(2, 10) as list:", list(r2))
print("range(2, 11, 2) as list:", list(r3))

print("\n=== ACCESS AND CHECK ===")
numbers = range(10, 16)
print("First item:", numbers[0])
print("Last item:", numbers[-1])
print("Length:", len(numbers))
print("13 is in range:", 13 in numbers)
print("20 is in range:", 20 in numbers)


print("\n=== COUNT BACKWARDS ===")
for number in range(5, 0, -1):
    print(number)
