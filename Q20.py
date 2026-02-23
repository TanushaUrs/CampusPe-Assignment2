# Q20: Number System Functions

# Step 1: Define functions

def factorial(n):
    if n < 0:
        return "Not defined"
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def sum_of_digits(n):
    return sum(int(digit) for digit in str(abs(n)))

def reverse_number(n):
    return int(str(n)[::-1])

def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = sum(int(d)**power for d in digits)
    return total == n

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    return abs(a * b) // gcd(a, b)

def is_perfect_number(n):
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum == n

# Step 2: Menu function
def math_menu():
    try:
        while True:
            print("\n=== MATH MENU ===")
            print("1. Factorial")
            print("2. Prime Check")
            print("3. Fibonacci")
            print("4. Sum of Digits")
            print("5. Reverse Number")
            print("6. Armstrong Number")
            print("7. GCD")
            print("8. LCM")
            print("9. Perfect Number")
            print("10. Exit")

            choice = int(input("Enter choice: "))

            if choice == 10:
                break

            num = int(input("Enter number: "))

            if choice == 1:
                print("Factorial:", factorial(num))
            elif choice == 2:
                print("Prime:", is_prime(num))
            elif choice == 3:
                print("Fibonacci:", fibonacci(num))
            elif choice == 4:
                print("Sum of digits:", sum_of_digits(num))
            elif choice == 5:
                print("Reversed:", reverse_number(num))
            elif choice == 6:
                print("Armstrong:", is_armstrong(num))
            elif choice == 7:
                num2 = int(input("Enter second number: "))
                print("GCD:", gcd(num, num2))
            elif choice == 8:
                num2 = int(input("Enter second number: "))
                print("LCM:", lcm(num, num2))
            elif choice == 9:
                print("Perfect Number:", is_perfect_number(num))
            else:
                print("Invalid choice!")

    except ValueError:
        print("Invalid input! Enter numbers only.")

# Step 3: Call menu
math_menu()