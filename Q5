# Q5: Bill Splitter

try:
    # Step 1: Take inputs
    total_bill = float(input("Enter total bill amount: "))
    number_of_people = int(input("Enter number of people: "))
    tax_percentage = float(input("Enter tax percentage: "))
    tip_percentage = float(input("Enter tip percentage: "))

    # Step 2: Calculate tax
    tax_amount = (tax_percentage / 100) * total_bill
    bill_after_tax = total_bill + tax_amount

    # Step 3: Calculate tip
    tip_amount = (tip_percentage / 100) * bill_after_tax

    # Step 4: Final total
    final_total = bill_after_tax + tip_amount

    # Step 5: Amount per person
    if number_of_people > 0:
        amount_per_person = final_total / number_of_people
    else:
        amount_per_person = "Invalid (people cannot be zero)"

    # Step 6: Display results
    print("\n=== BILL BREAKDOWN ===")
    print(f"Subtotal: ₹{total_bill:.2f}")
    print(f"Tax ({tax_percentage}%): ₹{tax_amount:.2f}")
    print(f"After tax: ₹{bill_after_tax:.2f}")
    print(f"Tip ({tip_percentage}%): ₹{tip_amount:.2f}")
    print(f"Total: ₹{final_total:.2f}")
    print(f"Per person: ₹{amount_per_person}")

except ValueError:
    print("Invalid input! Please enter correct numeric values.")