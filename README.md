# Number Guess

A small Python desktop game based on the classic 4-digit deduction game.

The computer chooses a secret 4-digit number. All digits are unique. You try to
guess it, and the computer reports:

- `+N` for digits that are correct and in the right position
- `-M` for digits that are correct but in the wrong position

For example, if the secret number is `3579` and the guess is `3912`, the result
is `+1-1`.

## Run the Game

```powershell
python -m number_game.app
```

## Run the Tests

```powershell
python -m unittest discover -s tests
```

## Project Layout

```text
number-guess/
  number_game/
    __init__.py
    app.py
    game.py
  tests/
    test_game.py
  README.md
  pyproject.toml
  .gitignore
```
