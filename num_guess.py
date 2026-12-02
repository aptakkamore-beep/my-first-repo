import random

attempts = 7

def display_rules():
    print("Welcome to the Number Guessing Game!")
    print("I have selected a random number between 1 and 100.")
    print(f"You have {attempts} attempts to guess the number.")
    print("After each guess, I will tell you if your guess is too high, too low, or correct.")
    print("Good luck!\n")

def play_game(number, attempt=1):
    if attempt > attempts:
        print(f"Sorry, you've used all {attempts} attempts. The number was {number}.")
        return

    guess = input(f"Attempt {attempt}: Enter your guess (1-100): ")
    try:
        guess = int(guess)
    except ValueError:
        print("Please enter a valid integer.")
        return play_game(number, attempt)

    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.")
        return play_game(number, attempt)

    check_guess = lambda x, y: "correct" if x == y else (
            "low" if x < y else "high")

    result = check_guess(guess, number)

    if result == "correct":
        print(f"Congratulations! You've guessed the number {number} correctly in {attempt} attempts!")

    if result == "low":
        print("You guessed too low. Try again.")
    else:
        print("You guessed too high. Try again.")

    play_game(number, attempt + 1)

display_rules()
random_number = random.randint(1, 100)
play_game(random_number)
