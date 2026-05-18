# =============================
# Simple Calculator in Python
# =============================

# Functions for operations
def add_numbers(a, b):
    return a + b

def subtract_numbers(a, b):
    return a - b

def multiply_numbers(a, b):
    return a * b

def divide_numbers(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b


# Main program loop
while True:

    print("\n--- Welcome to the Simple Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    # User choice
    choice = input("Please select an option (1-5): ")

    # Exit option
    if choice == '5':
        print("Thank you for using the calculator. Goodbye!")
        break

    # Validate menu option
    if choice not in ['1', '2', '3', '4']:
        print("Invalid option. Please try again.")
        continue

    # Validate numeric input
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        continue

    # Perform selected operation
    if choice == '1':
        result = add_numbers(num1, num2)
        operation = "+"

    elif choice == '2':
        result = subtract_numbers(num1, num2)
        operation = "-"

    elif choice == '3':
        result = multiply_numbers(num1, num2)
        operation = "*"

    elif choice == '4':
        result = divide_numbers(num1, num2)
        operation = "/"

    # Display result
    if isinstance(result, str):
        print(result)
    else:
        print(f"\n{num1} {operation} {num2} = {result:.2f}")
