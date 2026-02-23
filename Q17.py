# Q17: Palindrome Checker

try:
    # Step 1: Take input
    user_input = input("Enter a word/number: ")

    # Step 2: Normalize input (ignore case)
    normalized = user_input.lower()

    # Step 3: Reverse string
    reversed_input = normalized[::-1]

    # Step 4: Display steps
    print("Original:", user_input)
    print("Reversed:", reversed_input)

    # Step 5: Check palindrome
    if normalized == reversed_input:
        print("Result: PALINDROME")
    else:
        print("Result: NOT A PALINDROME")

except Exception as error:
    print("Error:", error)