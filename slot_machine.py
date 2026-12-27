"""Slot Machine - a simple betting game with pretend coins.

You start with 100 coins. Each spin costs your bet.
Three matching symbols pay 10x your bet, two matching pay 2x.
This is only a programming exercise - no real money is involved.
"""

import random

SYMBOLS = ["CHERRY", "LEMON", "BELL", "STAR", "DIAMOND"]


def spin(pick=random.choice):
    """Return a tuple of three random symbols."""
    return tuple(pick(SYMBOLS) for _ in range(3))


def payout(result, bet):
    """Coins won for a spin result: 10x for three of a kind, 2x for a pair."""
    if result[0] == result[1] == result[2]:
        return bet * 10
    if len(set(result)) == 2:  # exactly one pair
        return bet * 2
    return 0


def play(ask=input, say=print, pick=random.choice):
    balance = 100
    say("Slot Machine! You start with 100 pretend coins.")

    while balance > 0:
        raw = ask(f"Balance: {balance}. Bet amount (or 'q' to quit): ").strip().lower()
        if raw == "q":
            break
        if not raw.isdigit() or not (1 <= int(raw) <= balance):
            say(f"Bet a whole number between 1 and {balance}.")
            continue

        bet = int(raw)
        balance -= bet
        result = spin(pick)
        won = payout(result, bet)
        balance += won
        say(" | ".join(result))
        say(f"You won {won} coins." if won else "No match this time.")

    say(f"Game over. Final balance: {balance} coins.")
    return balance


if __name__ == "__main__":
    play()
