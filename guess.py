import random

def play_game():
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print("\nWelcome to Number Guessing Game!")
    print("Guess a number between 1 and 100")
    print(f"You have {max_attempts} attempts\n")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed it in {attempts} attempts.")
            return

    print(f"Out of attempts! The number was {secret_number}.")


while True:
    play_game()
    choice = input("\nDo you want to play again? (y/n): ").lower()
    if choice != 'y':
        print("Thanks for playing! ")
        break
