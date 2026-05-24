# Hangman Game (Text-Based)

A simple console Hangman game where you guess the secret word one letter at a time.

## Features

- 5 predefined words (no file/API)
- Maximum 6 incorrect guesses
- Input validation (single alphabetic character)
- Shows word progress and wrong guesses

## Requirements

- Python 3.10+ (recommended)

## How to Run

From the project folder:

```bash
python HangmanGame.py
```

## How to Play

1. The game selects a random word from the built-in list.
2. Type **one letter** per turn.
3. If the letter is in the word, it is revealed.
4. If not, you lose 1 of your 6 allowed wrong guesses.
5. You win by revealing the whole word before using all wrong guesses.

## Project Structure

- `HangmanGame.py` — game logic
- `README.md` — project instructions
