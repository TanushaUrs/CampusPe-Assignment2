# Q3: String Manipulator

try:
    # Step 1: Take sentence input
    sentence = input("Enter a sentence: ")

    # Step 2: Perform operations
    words_list = sentence.split()

    print("\nResults:")
    print("Original:", sentence)
    print("Characters (with spaces):", len(sentence))
    print("Characters (without spaces):", len(sentence.replace(" ", "")))
    print("Words:", len(words_list))
    print("UPPERCASE:", sentence.upper())
    print("lowercase:", sentence.lower())
    print("Title Case:", sentence.title())

    # Handle empty input edge case
    if len(words_list) > 0:
        print("First word:", words_list[0])
        print("Last word:", words_list[-1])
    else:
        print("No words entered.")

    print("Reversed:", sentence[::-1])

except Exception as error:
    print("Something went wrong:", error)