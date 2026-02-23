# Q11: Number Pattern Printer

try:
    # Step 1: Take user choice and height
    print("Choose Pattern (1-7):")
    pattern_choice = int(input("Enter pattern number: "))
    height = int(input("Enter height: "))

    print("\n=== OUTPUT ===")

    # Pattern 1: Increasing numbers
    if pattern_choice == 1:
        for i in range(1, height + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    # Pattern 2: Repeating numbers
    elif pattern_choice == 2:
        for i in range(1, height + 1):
            for j in range(i):
                print(i, end=" ")
            print()

    # Pattern 3: Reverse decreasing
    elif pattern_choice == 3:
        for i in range(height, 0, -1):
            for j in range(i, 0, -1):
                print(j, end=" ")
            print()

    # Pattern 4: Pyramid pattern
    elif pattern_choice == 4:
        for i in range(1, height + 1):
            for j in range(1, i + 1):
                print(j, end="")
            for j in range(i - 1, 0, -1):
                print(j, end="")
            print()

    # ⭐ Pattern 5: Right-aligned triangle
    elif pattern_choice == 5:
        for i in range(1, height + 1):
            print(" " * (height - i), end="")
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    # ⭐ Pattern 6: Floyd’s Triangle
    elif pattern_choice == 6:
        num = 1
        for i in range(1, height + 1):
            for j in range(i):
                print(num, end=" ")
                num += 1
            print()

    # ⭐ Pattern 7: Hollow Square
    elif pattern_choice == 7:
        for i in range(1, height + 1):
            for j in range(1, height + 1):
                if i == 1 or i == height or j == 1 or j == height:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print()

    else:
        print("Invalid pattern choice!")

except ValueError:
    print("Invalid input! Please enter numbers only.")
