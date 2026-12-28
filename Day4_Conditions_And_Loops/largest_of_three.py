# Day 4 - Exercise 3: Largest of Three Numbers
# Preserved from user's original VS Code execution (Screenshot 2026-12-28 200851).

# Read three integer numbers from the user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

# Compare pairs using >= to find the largest value safely (even on ties)
if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)
