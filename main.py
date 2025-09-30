# ### Basic Implementation
#
# def add(x, y):
#     """Add two numbers"""
#     return x + y
#
# def subtract(x, y):
#     """Subtract second number from first number"""
#     return x - y
#
# def multiply(x, y):
#     """Multiply two numbers"""
#     return x * y
#
# def divide(x, y):
#     """Divide first number by second number"""
#     if y == 0:
#         return "Error: Cannot divide by zero!"
#     return x / y
#
# def modulus(x, y):
#     """Find remainder when first number is divided by second number"""
#     if y == 0:
#         return "Error: Cannot divided by zero!"
#     return x % y
#
# def display_menu():
#     """Display the calculator menu"""
#     print("\n🧮 Simple Calculator")
#     print("=======================")
#     print("\nChoose an operation:")
#     print("1. Addition (+)")
#     print("2. Substraction (-)")
#     print("3. Multiplication (*)")
#     print("4. Division (/)")
#     print("5. Modulus (%)")
#     print("6. Exit")
#
# def get_numbers():
#     """Get two numbers from user with error handling"""
#     try:
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
#         return num1, num2
#     except ValueError:
#         print("Invalid input! Please enter numbers only.")
#         return None, None
#
# def calculator():
#     """Main calculator function"""
#     operations = {
#         '1': (add, '+'),
#         '2': (subtract, '-'),
#         '3': (multiply, '*'),
#         '4': (divide, '/'),
#         '5': (modulus, '%')
#     }
#
#     while True:
#         display_menu()
#
#         choice = input("\nEnter your choice (1-6): ")
#
#         if choice == '6':
#             print("Thank you for using the calculator! 👋")
#             break
#
#         if choice in operations:
#             num1, num2 = get_numbers()
#
#             if num1 is not None and num2 is not None:
#                 operation_func, operation_symbol = operations[choice]
#                 result = operation_func(num1, num2)
#
#                 print(f"\nResult: {num1} {operation_symbol} {num2} = {result}")
#
#                 # Ask if user wants to continue
#                 continue_calc = input("\nDo you want to perform another calculation? (y/n): ")
#                 if continue_calc.lower() != 'y':
#                     print("Thank you for using the calculator! 👋")
#                     break
#
#         else:
#             print("Invalid choice! Please select a number between 1 and 6.")
#
# # Run the calculator
# calculator()

### Solution 2 Advanced with History and More Operations
import math

class AdvancedCalculator:
    def __init__(self):
        """Initialize Calculator with empty history"""
        self.history = []
        self.memory = 0

    def add_to_history(self, operation, num1, num2=None, result=None):
        """Add calculation to history"""
        if num2 is not None:
            entry = f"{num1} {operation} {num2} = {result}"
        else:
            entry = f"{operation}({num1}) = {result}"

        self.history.append(entry)

    def basic_operations(self, operation, num1, num2):
        """Perform basic arithmatic operations"""
        operations = {
            '+': num1 + num2,
            '-': num1 - num2,
            '*': num1 * num2,
            '/': num1 / num2 if num2 != 0 else "Error: Division by Zero!",
            '%': num1 % num2 if num2 != 0 else "Error: Division by Zero!",
            '**': num1 ** num2
        }

        result = operations.get(operation, "Error: Invalid operation")

        if not isinstance(result, str):      # if not an error message
            self.add_to_history(operation, num1, num2, result)

        return result

    def advanced_operations(self, operation, num):
        """Perform advanced mathematical operations"""
        try:
            if operation == 'sqrt':
                if num < 0:
                    return "Error: Cannot take square root of negative number!"
                result = math.sqrt(num)
            elif operation == 'factorial':
                if num < 0 or num != int(num):
                    return "Error: Factorial only defined for non-negative integers!"
                result = math.factorial(int(num))
            elif operation == 'sin':
                result = math.sin(math.radians(num))
            elif operation == 'cos':
                result = math.cos(math.radians(num))
            elif operation == 'tan':
                result = math.tan(math.radians(num))
            elif operation == 'log':
                if num <= 0:
                    return "Error: Logarithm undefined for non-positive number!"
                result = math.log(num)
            else:
                return "Error: invalid operation"

            self.add_to_history(operation, num, result=result)
            return result

        except Exception as e:
            return f"Error: {str(e)}"

    def memory_operations(self, operation, value=None):
        """Handle memory operations"""
        if operation == 'store':
            self.memory = value
            return f"Value {value} stored in memory"
        elif operation == 'recall':
            return self.memory
        elif operation == 'clear':
            self.memory = 0
            return 'Memory cleared'
        elif operation == 'add':
            self.memory += value
            return f"Added {value} to memory. New value: {self.memory}"

    def show_history(self):
        """Display calculation history"""
        self.history = []
        print("History cleared!")

    def display_advanced_menu(self):
        """Display the advanced calculator menu"""
        print("\n🧮 Advanced Calculator")
        print("=" * 30)
        print("\nBasic Operations:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulus (%)")
        print("6. Power (**)")
        print("\nAdvanced Operations:")
        print("7. Square Root")
        print("8. Factorial")
        print("9. Sine (degrees)")
        print("10. Cosine (degrees)")
        print("11. Tangent (degrees)")
        print("12. Log (base 10)")
        print("13. Natural Log")
        print("\nMemory Operations:")
        print("14. Store in Memory")
        print("15. Recall from Memory")
        print("16. Clear Memory")
        print("\nOther:")
        print("17. Show History")
        print("18. Clear History")
        print("19. Exit")

    def get_number(self, prompt="Enter number: "):
        """Get a number from user with error handling"""
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            return None

    def run(self):
        """Main calculator loop"""
        basic_ops = {
            '1': '+', '2': '-', '3': '*', '4': '/', '5': '%', '6': '**'
        }

        advanced_ops = {
            '7': 'sqrt', '8': 'factorial', '9': 'sin', '10': 'cos',
            '11': 'tan', '12': 'log', '13': 'ln'
        }

        print("Welcome to the Advanced Calculator! 🧮✨")

        while True:
            self.display_advanced_menu()
            choice = input("\nEnter your choice (1-19): ")

            if choice == '19':
                print("Thank you for using the Advanced Calculator! 👋")
                break

            elif choice in basic_ops:
                num1 = self.get_number("Enter first number: ")
                if num1 is None:
                    continue

                num2 = self.get_number("Enter second number: ")
                if num2 is None:
                    continue

                result = self.basic_operations(basic_ops[choice], num1, num2)
                print(f"\nResult: {num1} {basic_ops[choice]} {num2} = {result}")

            elif choice in advanced_ops:
                num = self.get_number("Enter number: ")
                if num is None:
                    continue

                result = self.advanced_operations(advanced_ops[choice], num)
                print(f"\nResult: {advanced_ops[choice]}({num}) = {result}")

            elif choice == '14':  # Store in memory
                num = self.get_number("Enter number to store: ")
                if num is not None:
                    result = self.memory_operations('store', num)
                    print(f"\n{result}")

            elif choice == '15':  # Recall from memory
                result = self.memory_operations('recall')
                print(f"\nMemory contains: {result}")

            elif choice == '16':  # Clear memory
                result = self.memory_operations('clear')
                print(f"\n{result}")

            elif choice == '17':  # Show history
                self.show_history()

            elif choice == '18':  # Clear history
                self.clear_history()

            else:
                print("Invalid choice! Please select a number between 1 and 19.")

            # Pause before showing menu again
            if choice != '17':  # Don't pause after showing history
                input("\nPress Enter to continue...")

# Create and run the advanced calculator
calc = AdvancedCalculator()
calc.run()