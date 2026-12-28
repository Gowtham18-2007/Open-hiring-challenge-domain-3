# Day 4 - Exercise 2: Even or Odd Number Check
# Preserved from user's original VS Code execution (Screenshot 2026-12-28 200811).

# Read an integer input from the user
n = int(input("Enter a number: "))

# Modulo (%) checks whether the remainder after dividing by 2 is zero
if n % 2 == 0:
    print(n, "is Even")
else:
    print(n, "is Odd")
