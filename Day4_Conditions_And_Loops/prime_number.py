# Day 4 - Exercise 5: Prime Number Check
# Preserved verbatim from C:\Users\GOWTHAM\Music\open hiring.py (Screenshot 2026-12-28 201041).

# Read integer input from the user
n = int(input("Enter a number: "))

# Numbers less than 2 cannot be prime
if n < 2:
    print("Not a Prime Number")
else:
    # Count total exact divisors from 1 up to n
    count = 0

    for i in range(1, n + 1):
        if n % i == 0:
            count += 1
    # A prime number has exactly 2 divisors: 1 and itself
    if count == 2:
        print("Prime Number")
    else:
        print("Not a Prime Number")
