"""Tic-Tac-Toe - two players sharing one keyboard.

Players take turns typing a square number from 1 to 9:

    1 | 2 | 3
    4 | 5 | 6
    7 | 8 | 9
"""

WIN_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
             (0, 3, 6), (1, 4, 7), (2, 5, 8),
             (0, 4, 8), (2, 4, 6)]


def draw(board, say=print):
    for row in range(3):
        cells = [board[row * 3 + col] or str(row * 3 + col + 1) for col in range(3)]
        say(" | ".join(cells))
        if row < 2:
            say("--+---+--")


def winner(board):
    """Return 'X', 'O' or None."""
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None


def play(ask=input, say=print):
    """Play one game. Returns 'X', 'O' or 'draw'."""
    board = [""] * 9
    current = "X"

    for _ in range(9):
        draw(board, say)
        while True:
            raw = ask(f"Player {current}, pick a square (1-9): ").strip()
            if raw.isdigit() and 1 <= int(raw) <= 9 and not board[int(raw) - 1]:
                board[int(raw) - 1] = current
                break
            say("Pick an empty square number from 1 to 9.")

        result = winner(board)
        if result:
            draw(board, say)
            say(f"Player {result} wins!")
            return result
        current = "O" if current == "X" else "X"

    draw(board, say)
    say("It is a draw!")
    return "draw"


if __name__ == "__main__":
    play()
