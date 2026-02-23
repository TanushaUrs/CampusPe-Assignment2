# Q2: Simple Calculator

try:
    # Step 1: Take input from user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Step 2: Perform operations
    addition = num1 + num2
    subtraction = num1 - num2
    multiplication = num1 * num2

    # Handle division separately to avoid division by zero
    if num2 != 0:
        division = num1 / num2
        modulus = num1 % num2
    else:
        division = "Undefined (division by zero)"
        modulus = "Undefined (modulus by zero)"

    exponent = num1 ** num2

    # Step 3: Display results
    print("\nResults:")
    print(f"{num1} + {num2} = {addition}")
    print(f"{num1} - {num2} = {subtraction}")
    print(f"{num1} * {num2} = {multiplication}")
    print(f"{num1} / {num2} = {division}")
    print(f"{num1} % {num2} = {modulus}")
    print(f"{num1} ^ {num2} = {exponent}")

except ValueError:
    print("Invalid input! Please enter numeric values only.")