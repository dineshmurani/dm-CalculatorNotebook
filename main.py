### Basic Implementation

def add(x, y):
    """Add two numbers"""
    return x + y

def subtract(x, y):
    """Subtract second number from first number"""
    return x - y

def multiply(x, y):
    """Multiply two numbers"""
    return x * y

def divide(x, y):
    """Divide first number by second number"""
    if y == 0:
        return "Error: Cannot divide by zero!"
    return x / y

def modulus(x, y):
    """Find remainder when first number is divided by second number"""
    if y == 0:
        return "Error: Cannot divided by zero!"
    return x % y

def display_menu():
    """Display the calculator menu"""
    print("\n🧮 Simple Calculator")
    print("=======================")
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Substraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Exit")

def get_numbers():
    """Get two numbers from user with error handling"""
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1, num2
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        return None, None

def calculator():
    """Main calculator function"""
    operations = {
        '1': (add, '+'),
        '2': (subtract, '-'),
        '3': (multiply, '*'),
        '4': (divide, '/'),
        '5': (modulus, '%')
    }

    while True:
        display_menu()

        choice = input("\nEnter your choice (1-6): ")

        if choice == '6':
            print("Thank you for using the calculator! 👋")
            break

        if choice in operations:
            num1, num2 = get_numbers()

            if num1 is not None and num2 is not None:
                operation_func, operation_symbol = operations[choice]
                result = operation_func(num1, num2)

                print(f"\nResult: {num1} {operation_symbol} {num2} = {result}")

                # Ask if user wants to continue
                continue_calc = input("\nDo you want to perform another calculation? (y/n): ")
                if continue_calc.lower() != 'y':
                    print("Thank you for using the calculator! 👋")
                    break

        else:
            print("Invalid choice! Please select a number between 1 and 6.")

# Run the calculator
calculator()