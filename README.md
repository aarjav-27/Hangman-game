# Hangman Game 🎮

A simple command-line Hangman game built using Python. The player must guess a randomly selected word one letter at a time before running out of attempts.

## Features

- Random word selection from a predefined word list.
- Visual Hangman drawing that updates after incorrect guesses.
- Six incorrect guesses allowed.
- Displays correctly guessed letters.
- Tracks previously guessed letters.
- Prevents repeated guesses.
- Validates input to accept only single alphabetic characters.
- Displays the final result and the correct word.

## Technologies Used

- Python 3
- `random` module

## How to Run

1. Clone this repository:
   ```bash
   [git clone YOUR_REPOSITORY_URL](https://github.com/aarjav-27/Hangman-game/blob/main/README.md)
   ```

2. Open the project folder:
   ```bash
   cd hangman-game
   ```

3. Run the Python file:
   ```bash
   python main.py
   ```

## How to Play

1. Run the program.
2. A random word will be selected.
3. Enter one letter at a time.
4. Correct guesses reveal the letter in the word.
5. Incorrect guesses update the Hangman drawing and reduce your remaining attempts.
6. Guess the complete word before all six attempts are used to win!

## Python Concepts Practised

- Variables and data types
- Lists and list indexing
- `while` loops and `for` loops
- Conditional statements (`if`, `elif`, `else`)
- String methods (`lower()`, `isalpha()`)
- User input and type validation
- Random selection using `random.choice()`
- List operations (`append()`)
- `continue` statements
- Working with strings and lists

## Project Status

Completed ✅

Built as a Python learning project to practise programming
