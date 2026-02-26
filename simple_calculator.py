#while loop to allow the user to perform multiple calculations until they choose to quit
while True:
    user_input = input("Type 'quit' to exit or press Enter to continue: ")
    if user_input.lower() == "quit":
        break

# Ask the user for two numbers and an operator
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
#operators input
    operation = input("What operation do you want to perform (+, -, *, /)? ")

# Perform the calculation based on the operator
    if operation == "+":
        print("The sum is:", num1 + num2)
    elif operation == "-":
        print("The difference is:", num1 - num2)
    elif operation == "*":
        print("The product is:", num1 * num2)
    elif operation == "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            print("The quotient is:", num1 / num2)
    else:
        print("Invalid operator")