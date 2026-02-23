# Q7: Temperature Converter

try:
    while True:
        # Step 1: Display menu
        print("\n=== TEMPERATURE CONVERTER ===")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")
        print("5. Fahrenheit to Kelvin")
        print("6. Kelvin to Fahrenheit")
        print("7. Exit")

        choice = int(input("Enter your choice: "))

        # Exit condition
        if choice == 7:
            print("Exiting program...")
            break

        # Step 2: Take temperature input
        temperature = float(input("Enter temperature: "))

        # Step 3: Perform conversions
        if choice == 1:
            result = (temperature * 9/5) + 32
        elif choice == 2:
            result = (temperature - 32) * 5/9
        elif choice == 3:
            result = temperature + 273.15
        elif choice == 4:
            result = temperature - 273.15
        elif choice == 5:
            result = (temperature - 32) * 5/9 + 273.15
        elif choice == 6:
            result = (temperature - 273.15) * 9/5 + 32
        else:
            print("Invalid choice!")
            continue

        # Step 4: Display result
        print("Converted temperature:", result)

except ValueError:
    print("Invalid input! Please enter correct values.")