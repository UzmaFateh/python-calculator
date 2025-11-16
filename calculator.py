def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        raise ValueError("Division by zero is not allowed.")
    return num1 / num2

def calculate():
    while True:
        try:
            num1_input = input("Enter the first number (or 'q' to quit): ")
            if num1_input.lower() == 'q':
                print("Exiting calculator.")
                break

            num1 = float(num1_input)
            operator = input("Enter an operator (+, -, *, /): ")

            if operator not in ['+', '-', '*', '/']:
                print("Invalid operator. Please try again.")
                continue

            num2 = float(input("Enter the second number: "))

            result = None
            if operator == '+':
                result = add(num1, num2)
            elif operator == '-':
                result = subtract(num1, num2)
            elif operator == '*':
                result = multiply(num1, num2)
            elif operator == '/':
                result = divide(num1, num2)
            
            print(f"The result is: {result}")

        except ValueError as ve:
            print(f"Error: {ve}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        
        print("-" * 20)

if __name__ == "__main__":
    print("Simple Python Calculator")
    print("Enter 'q' as the first number to exit.")
    print("-" * 20)
    calculate()

