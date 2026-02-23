# Q14: Factorial Calculator

try:
    # Step 1: Take input
    number = int(input("Enter a number: "))

    # Step 2: Handle negative numbers
    if number < 0:
        print("Factorial is not defined for negative numbers.")

    else:
        factorial = 1
        steps = ""

        # Step 3: Calculate factorial using loop
        for i in range(number, 0, -1):
            factorial *= i
            steps += str(i)
            if i != 1:
                steps += " × "

        # Step 4: Display result
        print(f"{number}! = {steps} = {factorial}")

except ValueError:
    print("Invalid input! Please enter an integer.")