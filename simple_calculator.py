def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def calculator():
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    print("=== Simple Calculator ===")
    print("Operations: +  -  *  /")

    while True:
        num1 = get_number("\nEnter first number: ")
        op = input("Enter operation (+, -, *, /): ").strip()
        num2 = get_number("Enter second number: ")

        try:
            if op not in operations:
                raise ValueError("Invalid operator. Use +, -, * or /.")
            result = operations[op](num1, num2)
            print(f"Result: {num1} {op} {num2} = {result}")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
        finally:
            print("Calculation attempted.")

        again = input("\nDo another calculation? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break

if __name__ == "__main__":
    calculator()