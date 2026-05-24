# Text-based Hangman Game (CodeAlpha - Task 1)

import random


WORDS = [
    "python",
    "banana",
    "hangman",
    "computer",
    "programming",
]

MAX_WRONG = 6


def choose_word(words: list[str]) -> str:
    return random.choice(words).lower()


def render_progress(secret: str, guessed: set[str]) -> str:
    return " ".join([ch if ch in guessed else "_" for ch in secret])


def play() -> None:
    secret = choose_word(WORDS)
    guessed_letters: set[str] = set()
    wrong_letters: set[str] = set()
    wrong_count = 0

    print("Welcome to Hangman!")
    print(f"You have {MAX_WRONG} incorrect guesses.\n")

    while True:
        progress = render_progress(secret, guessed_letters)
        print("Word:", progress)
        print(f"Wrong guesses ({wrong_count}/{MAX_WRONG}):", " ".join(sorted(wrong_letters)) or "(none)")

        if "_" not in progress:
            print("\nYou won! The word was:", secret)
            return

        if wrong_count >= MAX_WRONG:
            print("\nGame over! You ran out of guesses.")
            print("The word was:", secret)
            return

        guess = input("\nGuess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter (a-z).\n")
            continue

        if guess in guessed_letters or guess in wrong_letters:
            print("You already guessed that letter. Try a different one.\n")
            continue

        if guess in secret:
            guessed_letters.add(guess)
            print("Good guess!\n")
        else:
            wrong_letters.add(guess)
            wrong_count += 1
            print("Wrong guess.\n")


if __name__ == "__main__":
    play()
