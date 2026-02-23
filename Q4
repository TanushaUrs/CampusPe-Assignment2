# Q4 : Exact Age Calculator using full birth date

# Step 1: Import datetime module to work with dates
from datetime import datetime

try:
    # Step 2: Take input from user
    birth_day = int(input("Enter your birth day (1-31): "))
    birth_month = int(input("Enter your birth month (1-12): "))
    birth_year = int(input("Enter your birth year: "))

    # Step 3: Create birth date object
    birth_date = datetime(birth_year, birth_month, birth_day)

    # Step 4: Get current date
    current_date = datetime.now()

    # Step 5: Check if birth date is in future
    if birth_date > current_date:
        print("Invalid input! Birth date cannot be in the future.")

    else:
        # Step 6: Calculate difference between current date and birth date
        difference = current_date - birth_date

        # Total days lived
        total_days = difference.days

        # Step 7: Calculate years, months, days manually
        years = current_date.year - birth_date.year
        months = current_date.month - birth_date.month
        days = current_date.day - birth_date.day

        # Adjust if days are negative
        if days < 0:
            months -= 1
            days += 30   # Approximate month days

        # Adjust if months are negative
        if months < 0:
            years -= 1
            months += 12

        # Step 8: Convert into other units
        total_hours = total_days * 24
        total_minutes = total_hours * 60

        # Step 9: Years left to 100
        years_to_100 = 100 - years

        # Step 10: Display results
        print("\n=== EXACT AGE DETAILS ===")
        print(f"Age: {years} years, {months} months, {days} days")
        print("Total days lived:", total_days)
        print("Total hours lived:", total_hours)
        print("Total minutes lived:", total_minutes)

        if years_to_100 > 0:
            print("Years until 100:", years_to_100)
        else:
            print("You are already 100 or above!")

# Step 11: Handle invalid input (like letters, wrong values)
except ValueError:
    print("Invalid input! Please enter valid numeric date values.")

except Exception as error:
    print("Error:", error)