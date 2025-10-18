num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

continue_calc = True

while(continue_calc):
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        if num2 == 0:
            result = "Error! Division by zero."
        else:
            result = num1 / num2
    else:
        result = "Invalid operation!"

    print("Result:", result)

    choice = input("Do you want to perform another operation? (yes/no): ")
    if choice.lower() == "yes":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        operation = input("Enter operation (+, -, *, /): ")
    else:
        continue_calc = False

print("Thank you for using the calculator!")

