# Q13: Sum, Average Calculator 

try:
    # Step 1: Ask how many numbers
    count = int(input("How many numbers? "))

    numbers = []

    # Step 2: Take inputs using loop
    for i in range(count):
        num = float(input(f"Enter number {i+1}: "))
        numbers.append(num)

    # Step 3: Calculate basic values
    total_sum = sum(numbers)
    average = total_sum / count if count > 0 else 0
    maximum = max(numbers) if numbers else None
    minimum = min(numbers) if numbers else None

    # Step 4: Calculate MEDIAN
    sorted_numbers = sorted(numbers)

    if count == 0:
        median = None
    elif count % 2 == 1:
        # Odd count → middle element
        median = sorted_numbers[count // 2]
    else:
        # Even count → average of two middle values
        mid1 = sorted_numbers[count // 2 - 1]
        mid2 = sorted_numbers[count // 2]
        median = (mid1 + mid2) / 2

    # Step 5: Calculate MODE
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1

    max_count = max(frequency.values()) if frequency else 0

    # Get all numbers with highest frequency
    mode = [num for num, freq in frequency.items() if freq == max_count]

    # If all values appear once → no mode
    if max_count == 1:
        mode_result = "No mode (all values occur once)"
    else:
        mode_result = mode

    # Step 6: Display results
    print("\n=== RESULTS ===")
    print("Numbers:", numbers)
    print("Sum:", total_sum)
    print("Average:", average)
    print("Maximum:", maximum)
    print("Minimum:", minimum)
    print("Median:", median)
    print("Mode:", mode_result)

except ValueError:
    print("Invalid input! Please enter valid numbers.")