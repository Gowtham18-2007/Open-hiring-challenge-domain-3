# Day 4 - Exercise 4: Multiplication Table (1 to 10)
# Preserved from user's original VS Code execution (Screenshot 2026-12-28 200932).

# Read base integer from the user
n = int(input("Enter a number: "))

# Loop from 1 through 10 and print each multiplication step
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
