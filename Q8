# Q8: Leap Year Checker

try:
    # Step 1: Take year input
    year = int(input("Enter a year: "))

    # Step 2: Apply leap year rules
    if (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0):
        print(f"{year} is a LEAP YEAR")
        
        # Explain reason
        if year % 400 == 0:
            print("Reason: Divisible by 400")
        else:
            print("Reason: Divisible by 4 but not by 100")
    else:
        print(f"{year} is NOT a leap year")
        
        # Explain reason
        if year % 100 == 0:
            print("Reason: Divisible by 100 but not by 400")
        else:
            print("Reason: Not divisible by 4")

except ValueError:
    print("Invalid input! Enter a valid year.")