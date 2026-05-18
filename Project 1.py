# Function to add two numbers
def add_numbers(a, b):
    return a + b

# Function to subtract two numbers
def subtract_numbers(a, b):
    return a - b

#Function to multiply two numbers
def multiply_numbers(a, b):
    return a * b

#function to divide two numbers
def divide_numbers(a, b):
    if b == 0:
        return "Error! Division by zero."
    else:
        return a / b
# --- Main menu ---
print("---Welcome to the Simple Calculator---")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

#Ask the user for their choice
choice = input("Please select an option (1 or 2 or 3 or 4): ")

#Ask the user for the numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

#logic to decide which operation to run if choice == '1':
if choice == '1':
    result = add_numbers(num1, num2)
    print(f"The result is: {result}")
elif choice == '2':
    result = subtract_numbers(num1, num2)
    print(f"The result is: {result}")
elif choice == '3':
    result = multiply_numbers(num1, num2)
    print(f"The result is: {result}")
elif choice == '4':
    result = divide_numbers(num1, num2)
    print(f"The result is: {result}")
else:
    print("Invalid input. Please try again.")