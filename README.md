# Python Mini-Projects

Five small command-line games written in plain Python 3 (no extra libraries).

A collection of Python practice projects covering loops, conditionals,
functions, dictionaries, sets and input validation.

## Games

| File | Game | Concepts practised |
| --- | --- | --- |
| `guess_the_number.py` | Guess the Number | loops, conditionals, `random`, input validation |
| `rock_paper_scissors.py` | Rock, Paper, Scissors | dictionaries, functions, score tracking |
| `hangman.py` | Hangman | sets, strings, loops |
| `tic_tac_toe.py` | Tic-Tac-Toe (2 players) | lists, win-condition checks |
| `slot_machine.py` | Slot Machine (pretend coins) | functions, balance/bet logic |

## How to run

You need Python 3. Then, from this folder:

```bash
python3 guess_the_number.py
python3 rock_paper_scissors.py
python3 hangman.py
python3 tic_tac_toe.py
python3 slot_machine.py
```

## Tests

Simple smoke tests check the core game logic:

```bash
python3 -m unittest discover tests
```

## What I am learning from this

- Breaking a problem into small functions
- Validating user input instead of crashing
- Using `random` for game behaviour
- Writing a few tests so changes do not break the games
