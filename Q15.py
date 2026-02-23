# Q15: Prime Number Checker

try:
    # Step 1: Take input for single number
    number = int(input("Enter a number: "))

    # Step 2: Check if number is prime
    if number <= 1:
        print(f"{number} is NOT a prime number")
    else:
        is_prime = True

        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                is_prime = False
                break

        if is_prime:
            print(f"{number} is a PRIME number")
        else:
            print(f"{number} is NOT a prime number")

    # Step 3: Range part
    start = int(input("\nEnter start range: "))
    end = int(input("Enter end range: "))

    print("Prime numbers:", end=" ")

    for num in range(start, end + 1):
        if num > 1:
            is_prime = True
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    is_prime = False
                    break
            if is_prime:
                print(num, end=" ")

except ValueError:
    print("Invalid input! Please enter integers only.")