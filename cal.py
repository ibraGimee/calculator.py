def calculate(num1, num2, operation):
    if operation == "+":
        return num1 + num2
    elif operation == "-":
        return num1 - num2
    elif operation == "*":
        return num1 * num2
    elif operation == "/":
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return num1 / num2
    else:
        return "Error: Invalid operation."


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")


def main():
    print("=== Simple Calculator ===")
    
    while True:
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")
        
        operation = input("Choose operation (+, -, *, /): ")
        
        result = calculate(num1, num2, operation)
        print("Result:", result)
        
        again = input("Do you want to calculate again? (y/n): ").lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()