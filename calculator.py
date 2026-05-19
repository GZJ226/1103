import math

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

def power(x, y):
    return x ** y

def sqrt(x):
    if x < 0:
        return "Error: Cannot calculate square root of negative number"
    return math.sqrt(x)

def percentage(x, y):
    return (x * y) / 100

def modulus(x, y):
    if y == 0:
        return "Error: Modulus by zero"
    return x % y

def calculator():
    print("=" * 40)
    print("          Python Calculator")
    print("=" * 40)
    print("Operations available:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (^)")
    print("6. Square Root (√)")
    print("7. Percentage (%)")
    print("8. Modulus (%)")
    print("9. Exit")
    print("=" * 40)

    while True:
        try:
            choice = int(input("\nEnter operation number (1-9): "))
            
            if choice == 9:
                print("\nThank you for using the calculator! Goodbye!")
                break
            
            if choice < 1 or choice > 9:
                print("Invalid input. Please enter a number between 1 and 9.")
                continue
            
            if choice == 6:
                num = float(input("Enter number: "))
                result = sqrt(num)
                print(f"\n√{num} = {result}")
            else:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                
                if choice == 1:
                    result = add(num1, num2)
                    print(f"\n{num1} + {num2} = {result}")
                elif choice == 2:
                    result = subtract(num1, num2)
                    print(f"\n{num1} - {num2} = {result}")
                elif choice == 3:
                    result = multiply(num1, num2)
                    print(f"\n{num1} * {num2} = {result}")
                elif choice == 4:
                    result = divide(num1, num2)
                    print(f"\n{num1} / {num2} = {result}")
                elif choice == 5:
                    result = power(num1, num2)
                    print(f"\n{num1} ^ {num2} = {result}")
                elif choice == 7:
                    result = percentage(num1, num2)
                    print(f"\n{num2}% of {num1} = {result}")
                elif choice == 8:
                    result = modulus(num1, num2)
                    print(f"\n{num1} % {num2} = {result}")
            
            print("\n" + "=" * 40)
        
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    calculator()