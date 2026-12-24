# 03 - BOOLEAN DATA TYPE AND LOGICAL OPERATIONS
# Boolean values are True and False (capital first letter).

age = 20
has_id = True
has_ticket = False

print("age >= 18:", age >= 18)
print("has_id:", has_id)
print("has_ticket:", has_ticket)

print("\n=== LOGICAL OPERATORS ===")
print("AND:", has_id and (age >= 18))
print("OR:", has_ticket or has_id)
print("NOT:", not has_id)

print("\n=== COMPARISON OPERATORS ===")
x = 10
y = 20
print("x == y:", x == y)
print("x != y:", x != y)
print("x < y:", x < y)
print("x <= 10:", x <= 10)
