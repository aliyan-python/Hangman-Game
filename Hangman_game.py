# Hangman Game
# Objective: Create a terminal-based Hangman game where the user guesses letters, To find the hidden word before running out of lives.

import random

# Word List
words = ["football", "cricket", "pizza", "burger", "pen", "Book"]

# Hangman stages
stages = [
    """
     -----
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]


def play_game():
    word = random.choice(words)
    display = ["_"] * len(word)
    guessed_letters = []
    lives = 6

    print("\n Welcome to Hangman!\n")

    while lives > 0 and "_" in display:
        print(stages[6 - lives])
        print("Word:", " ".join(display))
        print("Guessed letters:", guessed_letters)
        print("Lives left:", lives)

        guess = input("\nEnter a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct guess!")
            for i in range(len(word)):
                if word[i] == guess:
                    display[i] = guess
        else:
            print("Wrong guess!")
            lives -= 1

    if "_" not in display:
        print("\n You WIN! The word was:", word)
    else:
        print(stages[6])
        print("\n You LOST! The word was:", word)


while True:
    play_game()
    again = input("\nPlay again? (y/n): ").lower()
    if again != "y":
        print("Thanks for playing!")
        break
