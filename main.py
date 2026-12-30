# import random

# words = ["python", "computer", "programming", "developer", "keyboard"]

# secret_word = random.choice(words)

# display = ["_"] * len(secret_word)

# attempts = 6
# guessed_letters = []

# while attempts > 0 and "_" in display:

#     print("\nWord:", " ".join(display))
#     print("Attempts remaining:", attempts)

#     guess = input("Guess a letter: ").lower()

#     if guess in guessed_letters:
#         print("You already guessed that letter!")

#     else:
#         guessed_letters.append(guess)

#         if guess in secret_word:
#             print("Correct guess!")

#             for i in range(len(secret_word)):
#                 if secret_word[i] == guess:
#                     display[i] = guess

#         else:
#             print("Wrong guess!")
#             attempts -= 1

# if "_" not in display:
#     print("\nCongratulations! You won!")
#     print("The word was:", secret_word)

# else:
#     print("\nGAME OVER!")
#     print("The word was:", secret_word)

'''Hangman is really there in this code'''

import random

words = ["python", "computer", "programming", "developer", "keyboard"]

hangman = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """
]

secret_word = random.choice(words)
display = ["_"] * len(secret_word)

attempts = 6
guessed_letters = []

while attempts > 0 and "_" in display:

    print(hangman[6 - attempts])
    print("Word:", " ".join(display))
    print("Guessed letters:", ", ".join(guessed_letters))
    print("Attempts remaining:", attempts)

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess

    else:
        print("Wrong guess!")
        attempts -= 1

print(hangman[6 - attempts])
print("Word:", " ".join(display))

if "_" not in display:
    print("\nCongratulations! You won!")
else:
    print("\nGAME OVER!")

print("The word was:", secret_word)