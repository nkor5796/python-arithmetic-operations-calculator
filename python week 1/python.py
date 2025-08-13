# Simple Python calculator for basic arithmetic operations
def calculate(num1, num2, operation):
    if operation == 'add':
        return num1 + num2
    elif operation == 'subtract':
        return num1 - num2
    elif operation == 'multiply':
        return num1 * num2
    elif operation == 'divide':
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Division by zero is not allowed."
    else:
        return "Error: Invalid operation."
    
   # Get user input for the two numbers and the operation
def main():
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        operation = input("Enter the operation (add, subtract, multiply, divide): ").strip().lower()
        
        result = calculate(num1, num2, operation)
        print(f"The result is: {result}")
    except ValueError:
        print("Error: Please enter valid numbers.")
if __name__ == "__main__":
    main()