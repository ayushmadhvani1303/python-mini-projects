"""Smoke tests for the mini-projects. Run: python3 -m unittest discover tests"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import guess_the_number
import hangman
import rock_paper_scissors as rps
import slot_machine
import tic_tac_toe


def scripted_ask(answers):
    """Return an input() replacement that replays a list of answers."""
    queue = iter(answers)
    return lambda prompt="": next(queue)


class TestGames(unittest.TestCase):
    def test_guess_the_number(self):
        attempts = guess_the_number.play(
            secret=42, ask=scripted_ask(["10", "90", "42"]), say=lambda *a: None)
        self.assertEqual(attempts, 3)

    def test_rock_paper_scissors_rules(self):
        self.assertEqual(rps.round_winner("rock", "scissors"), "player")
        self.assertEqual(rps.round_winner("paper", "scissors"), "computer")
        self.assertEqual(rps.round_winner("paper", "paper"), "tie")

    def test_hangman_win_and_display(self):
        self.assertEqual(hangman.show_word("cat", {"c"}), "c _ _")
        won = hangman.play(word="cat", ask=scripted_ask(["c", "a", "t"]),
                           say=lambda *a: None)
        self.assertTrue(won)

    def test_tic_tac_toe_winner(self):
        board = ["X", "X", "X", "O", "O", "", "", "", ""]
        self.assertEqual(tic_tac_toe.winner(board), "X")
        self.assertIsNone(tic_tac_toe.winner([""] * 9))

    def test_slot_machine_payout(self):
        self.assertEqual(slot_machine.payout(("BELL", "BELL", "BELL"), 10), 100)
        self.assertEqual(slot_machine.payout(("BELL", "BELL", "STAR"), 10), 20)
        self.assertEqual(slot_machine.payout(("BELL", "STAR", "LEMON"), 10), 0)


if __name__ == "__main__":
    unittest.main()
