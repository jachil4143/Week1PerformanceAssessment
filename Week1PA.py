# Week 1 Programming Assignment

# Get user information
name = input("Please enter your name: ")
student_id = input("Please enter your Student ID: ")

# Get two whole numbers
num1 = int(input("Please enter a whole number: "))
num2 = int(input("Please enter a different second whole number: "))

# Perform three calculations
multiplication = num1 * num2
division = num1 / num2
addition = num1 + num2

# Display calculation results with 2 decimal places
print(f"\nThe result of {num1} times {num2} is: {multiplication:.2f}")
print(f"The result of {num1} divided by {num2} is: {division:.2f}")
print(f"The result of {num1} plus {num2} is: {addition:.2f}")

# Determine which number is larger
if num1 > num2:
    print("Number 1 is larger than Number 2")
elif num1 < num2:
    print("Number 1 is smaller than Number 2")
else:
    print("Number 1 is equal to Number 2")

# Output your information
print("\nJacob")
print("jachil4143")

