"""Hangman - guess the hidden word one letter at a time.

You get 6 wrong guesses. Correct letters are revealed in place.
"""

import random

WORDS = ["python", "computer", "keyboard", "internet", "developer",
         "website", "database", "function", "variable", "network"]


def show_word(word, guessed):
    """Return the word with unguessed letters shown as underscores."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play(word=None, ask=input, say=print):
    """Play one game. Returns True if the player wins."""
    if word is None:
        word = random.choice(WORDS)
    word = word.lower()

    guessed = set()
    wrong = 0
    max_wrong = 6
    say("Hangman! Guess the word letter by letter.")

    while wrong < max_wrong:
        say(show_word(word, guessed))
        if all(letter in guessed for letter in word):
            say(f"You win! The word was '{word}'.")
            return True

        letter = ask("Guess a letter: ").strip().lower()
        if len(letter) != 1 or not letter.isalpha():
            say("Please type exactly one letter.")
            continue
        if letter in guessed:
            say("You already tried that letter.")
            continue

        guessed.add(letter)
        if letter in word:
            say("Good guess!")
        else:
            wrong += 1
            say(f"Wrong. {max_wrong - wrong} wrong guess(es) left.")

    say(f"Out of guesses. The word was '{word}'.")
    return False


if __name__ == "__main__":
    play()
