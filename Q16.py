# Q16: Number Guessing Game 

# Step 1: Import random module
import random

try:
    best_score = None  # Stores minimum attempts across games

    # Step 2: Game loop (to allow replay)
    while True:
        # Generate random number between 1 and 100
        secret_number = random.randint(1, 100)

        attempts = 0
        max_attempts = 7

        print("\n=== NUMBER GUESSING GAME ===")
        print("Guess a number between 1 and 100")

        # Step 3: Guessing loop
        while attempts < max_attempts:
            guess = int(input("Enter your guess: "))
            attempts += 1

            # Step 4: Check if guess is correct
            if guess == secret_number:
                print(f"🎉 Correct! You guessed it in {attempts} attempts")

                # Step 5: Update best score
                if best_score is None or attempts < best_score:
                    best_score = attempts
                    print("🏆 New Best Score!")

                break

            # Step 6: Give hints
            elif guess < secret_number:
                print("Too low!")
            else:
                print("Too high!")

            # Show attempts left
            print("Attempts left:", max_attempts - attempts)

            # Bonus Hint: If guess is within 5
            if abs(secret_number - guess) <= 5:
                print("🔥 Hint: You are very close!")

        # Step 7: If user fails all attempts
        if attempts == max_attempts and guess != secret_number:
            print(f"❌ Game Over! The number was {secret_number}")

        # Step 8: Show best score
        if best_score is not None:
            print("Best Score (minimum attempts):", best_score)

        # Step 9: Ask to play again
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing!")
            break

# Step 10: Handle invalid input
except ValueError:
    print("Invalid input! Please enter integers only.")