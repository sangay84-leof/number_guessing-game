"""
number_guessing_game.py

Description:
This Python script implements a simple number guessing game. 
The program randomly selects a number between 1 and 100, and the player has to guess it.
After each guess, the program provides hints whether the guess is too high or too low.
The game continues until the player guesses the correct number.

Usage:
1. Run the script in a Python environment.
2. Follow the prompts to guess the number.
3. The program will indicate if your guess is too high or too low.
4. When the correct number is guessed, the program will congratulate you.

Example:
$ python number_guessing_game.py
Guess a number between 1 and 100: 50
Too low!
Guess a number between 1 and 100: 75
Too high!
Guess a number between 1 and 100: 63
Congratulations! You guessed the number.
"""

import random

def number_guessing_game():
    number_to_guess = random.randint(1, 100)
    attempts = 0
    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            attempts += 1
            if guess < number_to_guess:
                print("Too low!")
            elif guess > number_to_guess:
                print("Too high!")
            else:
                print(f"Congratulations! You guessed the number in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid integer.")

if __name__ == "__main__":
    number_guessing_game()
