# Day 4 - Exercise 1: Positive, Negative, or Zero Number Check
# Preserved from user's original VS Code execution (Screenshot 2026-12-28 200727).

# Read an integer input from the user
n = int(input("Enter a number: "))

# Classify sign using if / elif / else branching
if n > 0:
    print("Positive number")
elif n < 0:
    print("Negative number")
else:
    print("Zero")
