"""Rock, Paper, Scissors - play against the computer.

Rules: rock beats scissors, scissors beats paper, paper beats rock.
First to win 3 rounds wins the match.
"""

import random

CHOICES = ("rock", "paper", "scissors")
BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}


def round_winner(player, computer):
    """Return 'player', 'computer' or 'tie' for one round."""
    if player == computer:
        return "tie"
    return "player" if BEATS[player] == computer else "computer"


def play(ask=input, say=print, pick=random.choice):
    player_score = 0
    computer_score = 0
    say("Rock, Paper, Scissors - first to 3 wins!")

    while player_score < 3 and computer_score < 3:
        move = ask("Type rock, paper or scissors: ").strip().lower()
        if move not in CHOICES:
            say("That is not a valid choice.")
            continue

        computer_move = pick(CHOICES)
        say(f"Computer chose {computer_move}.")
        result = round_winner(move, computer_move)

        if result == "tie":
            say("Tie!")
        elif result == "player":
            player_score += 1
            say(f"You win this round. Score {player_score}-{computer_score}")
        else:
            computer_score += 1
            say(f"Computer wins this round. Score {player_score}-{computer_score}")

    say("You win the match!" if player_score == 3 else "Computer wins the match.")
    return player_score, computer_score


if __name__ == "__main__":
    play()
