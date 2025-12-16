# Simple Calculator Project

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b

def calculator():
    while True:
        print("\nSimple Calculator")
        print("Choose operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Clear")
        print("6. Exit")
        
        choice = input("Enter choice (1-6): ").strip()
        
        if choice == '6':
            print("Exiting calculator. Goodbye!")
            break
        elif choice == '5':
            print("Cleared previous inputs.")
            continue
        elif choice not in ['1', '2', '3', '4']:
            print("Invalid choice! Please try again.")
            continue
        
        # Get numbers
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter numeric values.")
            continue
        
        if choice == '1':
            result = add(num1, num2)
            operator = '+'
        elif choice == '2':
            result = subtract(num1, num2)
            operator = '-'
        elif choice == '3':
            result = multiply(num1, num2)
            operator = '*'
        elif choice == '4':
            result = divide(num1, num2)
            operator = '/'
        
        print(f"\nResult: {num1} {operator} {num2} = {result}")

if __name__ == "__main__":
    calculator()
