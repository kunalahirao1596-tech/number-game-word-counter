"""Number Guessing Game and Word Counter (Python 3.10+)."""

import random
import string
from collections import Counter

LOWEST = 1
HIGHEST = 100
MAX_ATTEMPTS = 10
START_SCORE = 100
PENALTY = 10  # points lost for each wrong guess


def read_guess():
    """Keep asking until the player types a whole number in range."""
    while True:
        entry = input(f"Your guess ({LOWEST}-{HIGHEST}): ").strip()
        try:
            guess = int(entry)
        except ValueError:
            print("Please type a whole number.")
            continue
        if LOWEST <= guess <= HIGHEST:
            return guess
        print(f"The number must be between {LOWEST} and {HIGHEST}.")


def play_round():
    """Play one round and return the score."""
    secret = random.randint(LOWEST, HIGHEST)  # picked once per round
    print(f"\nI'm thinking of a number. You have {MAX_ATTEMPTS} attempts.")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        guess = read_guess()  # invalid entries do not use up an attempt
        if guess == secret:
            score = START_SCORE - PENALTY * (attempt - 1)
            print(f"Correct! Attempts used: {attempt}. Score: {score}")
            return score

        hint = "Too high" if guess > secret else "Too low"
        print(f"{hint}. Attempts left: {MAX_ATTEMPTS - attempt}")

    print(f"Out of attempts. The number was {secret}.")
    print(f"Attempts used: {MAX_ATTEMPTS}. Score: 0")
    return 0


def play_game(best_score):
    """Play rounds until the player stops, and return the best score."""
    while True:
        best_score = max(best_score, play_round())
        print(f"Best score so far: {best_score}")
        if input("Play again? (y/n): ").strip().lower() not in ("y", "yes"):
            return best_score


def count_words(path):
    """Return a Counter of the words in a file, or None if it can't be read."""
    try:
        # utf-8-sig is UTF-8 that also skips the hidden marker some files start with
        with open(path, encoding="utf-8-sig") as file:
            text = file.read().lower()
    except FileNotFoundError:
        print(f"File not found: {path}. Check the name and folder.")
        return None
    except UnicodeDecodeError:
        print("That file is not UTF-8 text. Save it as UTF-8 and try again.")
        return None
    except OSError as error:
        print(f"Could not open the file: {error}")
        return None

    # Dashes become spaces so that "yes--no" counts as two words.
    # Other punctuation, including curly quotes, is removed.
    dashes = "-\u2013\u2014"
    curly_marks = "\u2018\u2019\u201c\u201d\u2026"
    table = str.maketrans(dashes, " " * len(dashes),
                          string.punctuation.replace("-", "") + curly_marks)
    return Counter(text.translate(table).split())


def show_word_report():
    """Ask for a file and print its totals and ten most common words."""
    path = input("File name (press Enter for sample.txt): ").strip() or "sample.txt"
    counts = count_words(path)
    if counts is None:
        return
    if not counts:
        print("The file has no words to count.")
        return

    print(f"\nTotal words : {sum(counts.values())}")
    print(f"Unique words: {len(counts)}")
    print(f"\n{'Word':<15}{'Count':>7}")
    print("-" * 22)
    for word, number in counts.most_common(10):
        print(f"{word:<15}{number:>7}")


def main():
    """Show the start menu until the user quits."""
    best_score = 0
    while True:
        print("\n1. Play the game\n2. Count words in a file\n3. Quit")
        choice = input("Choose 1, 2 or 3: ").strip()
        if choice == "1":
            best_score = play_game(best_score)
        elif choice == "2":
            show_word_report()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
