# Q9: Ticket Pricing System

try:
    # Step 1: Take inputs
    age = int(input("Enter age: "))
    day = input("Enter day of the week: ").lower()
    number_of_tickets = int(input("Enter number of tickets: "))

    # Step 2: Determine base price
    if age < 3:
        base_price = 0
        category = "Free"
    elif 3 <= age <= 12:
        base_price = 150
        category = "Child"
    elif 13 <= age <= 59:
        base_price = 300
        category = "Adult"
    else:
        base_price = 200
        category = "Senior"

    # Step 3: Calculate total base price
    total_base = base_price * number_of_tickets

    # Step 4: Apply weekend discount
    if day in ["friday", "saturday", "sunday"]:
        discount = 0.20 * total_base
    else:
        discount = 0

    final_price = total_base - discount

    # Step 5: Display results
    print("\n=== TICKET DETAILS ===")
    print("Category:", category)
    print("Base price:", total_base)
    print("Discount:", discount)
    print("Final price:", final_price)

except ValueError:
    print("Invalid input! Please enter correct values.")