# Day 3 - Basic Arithmetic Calculator
# Supports addition (+), subtraction (-), multiplication (*), and division (/).

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Choose operation (+, -, *, /): ").strip()

if operator == "+":
    print("Result:", num1 + num2)
elif operator == "-":
    print("Result:", num1 - num2)
elif operator == "*":
    print("Result:", num1 * num2)
elif operator == "/":
    # Prevent ZeroDivisionError when divisor is 0
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Cannot divide by zero.")
else:
    print("Invalid operator selected.")
