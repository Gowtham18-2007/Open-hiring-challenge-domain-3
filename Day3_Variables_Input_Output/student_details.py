# Day 3 - Variables, Data Types, and User Input/Output
# Collects student details and displays formatted types and summary output.

# Taking user input (input() always returns str by default)
name = input("Enter Student Name: ")
roll_no = input("Enter Register / Roll Number: ")
age = int(input("Enter Age: "))                  # int data type
cgpa = float(input("Enter Current CGPA: "))      # float data type
is_enrolled = True                               # bool data type

print("\n--- Student Profile Summary ---")
print(f"Name       : {name} (type: {type(name).__name__})")
print(f"Roll No.   : {roll_no} (type: {type(roll_no).__name__})")
print(f"Age        : {age} (type: {type(age).__name__})")
print(f"CGPA       : {cgpa:.2f} (type: {type(cgpa).__name__})")
print(f"Enrolled   : {is_enrolled} (type: {type(is_enrolled).__name__})")
