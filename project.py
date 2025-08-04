# 🎉 Welcome to the Basic Calculator! 🎉
# This program adds, subtracts, multiplies, or divides two numbers entered by the user.

# Step 1: Ask the user to enter two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Step 2: Ask the user to choose an operation
print("Choose an operation: + for addition, - for subtraction, * for multiplication, / for division")
operation = input("Enter your operation (+, -, *, /): ")

# Step 3: Perform the chosen operation
if operation == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")

elif operation == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")

elif operation == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")

elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("❌ Error: Division by zero is not allowed.")

else:
    print("❌ Invalid operation. Please choose +, -, * or /.")