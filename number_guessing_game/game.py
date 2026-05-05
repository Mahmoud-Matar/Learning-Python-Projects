import random


# -------------------------------
# Game Configuration
# -------------------------------

MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7


# -------------------------------
# Core Game Logic
# -------------------------------

def get_valid_guess():
    while True:
        try:
            guess = int(input(f"Enter your guess ({MIN_NUMBER}-{MAX_NUMBER}): "))
            if MIN_NUMBER <= guess <= MAX_NUMBER:
                return guess
            else:
                print("⚠️ Guess out of range.")
        except ValueError:
            print("⚠️ Please enter a valid number.")


def play_game():
    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    attempts_left = MAX_ATTEMPTS

    print("\n🎮 Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between {MIN_NUMBER} and {MAX_NUMBER}.")
    print(f"You have {MAX_ATTEMPTS} attempts.\n")

    while attempts_left > 0:
        print(f"Attempts left: {attempts_left}")
        guess = get_valid_guess()

        if guess == secret_number:
            print(f"🎉 Correct! You guessed the number in {MAX_ATTEMPTS - attempts_left + 1} tries.")
            return

        elif guess < secret_number:
            print("📉 Too low!")
        else:
            print("📈 Too high!")

        attempts_left -= 1
        print()

    print(f"💀 Game Over! The number was {secret_number}.")


# -------------------------------
# Replay System
# -------------------------------

def main():
    while True:
        play_game()

        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            print("Goodbye 👋")
            break


if __name__ == "__main__":
    main()