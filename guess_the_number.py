"""Guess the Number - a small command-line game.

The computer picks a secret number between 1 and 100.
You keep guessing; after each guess you get a hint
("too low" / "too high") until you find it.
"""

import random


def play(secret=None, ask=input, say=print):
    """Play one round. Returns the number of attempts used.

    `secret`, `ask` and `say` can be injected so tests can run
    the game without a real keyboard or screen.
    """
    if secret is None:
        secret = random.randint(1, 100)

    attempts = 0
    say("I picked a number between 1 and 100. Can you guess it?")

    while True:
        raw = ask("Your guess: ").strip()
        if not raw.isdigit():
            say("Please type a whole number.")
            continue

        guess = int(raw)
        attempts += 1

        if guess < secret:
            say("Too low. Try a bigger number.")
        elif guess > secret:
            say("Too high. Try a smaller number.")
        else:
            say(f"Correct! You found it in {attempts} attempt(s).")
            return attempts


if __name__ == "__main__":
    play()
