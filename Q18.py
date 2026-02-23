# Q18: Calculator Functions (with Square Root and Percentage)

import math  # Needed for square root

# Step 1: Define basic functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def modulus(a, b):
    if b == 0:
        return "Cannot modulus by zero"
    return a % b

def power(a, b):
    return a ** b

# ⭐ Step 2: New functions

# Square root function (only one input)
def square_root(a):
    if a < 0:
        return "Cannot find square root of negative number"
    return math.sqrt(a)

# Percentage function (a% of b)
def percentage(a, b):
    return (a / 100) * b


# Step 3: Main calculator function
def calculator():
    try:
        while True:
            print("\n=== CALCULATOR MENU ===")
            print("1. Add")
            print("2. Subtract")
            print("3. Multiply")
            print("4. Divide")
            print("5. Modulus")
            print("6. Power")
            print("7. Square Root")
            print("8. Percentage")
            print("9. Exit")

            choice = int(input("Enter choice: "))

            # Exit option
            if choice == 9:
                print("Exiting calculator...")
                break

            # Square root needs only one input
            if choice == 7:
                a = float(input("Enter number: "))
                print("Result:", square_root(a))
                continue

            # Other operations need two inputs
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                print("Result:", add(a, b))
            elif choice == 2:
                print("Result:", subtract(a, b))
            elif choice == 3:
                print("Result:", multiply(a, b))
            elif choice == 4:
                print("Result:", divide(a, b))
            elif choice == 5:
                print("Result:", modulus(a, b))
            elif choice == 6:
                print("Result:", power(a, b))
            elif choice == 8:
                print(f"{a}% of {b} =", percentage(a, b))
            else:
                print("Invalid choice!")

    except ValueError:
        print("Invalid input! Please enter numeric values.")

# Step 4: Call function
calculator()