"""Core game logic for Number Guess."""

from __future__ import annotations

import random
from dataclasses import dataclass, field


NUMBER_LENGTH = 4


@dataclass(frozen=True)
class Feedback:
    correct_place: int
    wrong_place: int

    def __str__(self) -> str:
        return f"+{self.correct_place}-{self.wrong_place}"


@dataclass
class GuessRecord:
    guess: str
    feedback: Feedback


@dataclass
class NumberGuessGame:
    secret: str = field(default_factory=lambda: generate_secret())
    history: list[GuessRecord] = field(default_factory=list)

    def make_guess(self, guess: str) -> Feedback:
        normalized_guess = validate_number(guess)
        feedback = calculate_feedback(self.secret, normalized_guess)
        self.history.append(GuessRecord(normalized_guess, feedback))
        return feedback

    @property
    def is_solved(self) -> bool:
        return bool(self.history) and self.history[-1].feedback.correct_place == NUMBER_LENGTH


def generate_secret() -> str:
    digits = random.sample("0123456789", NUMBER_LENGTH)
    return "".join(digits)


def validate_number(value: str) -> str:
    number = value.strip()

    if len(number) != NUMBER_LENGTH:
        raise ValueError(f"Enter exactly {NUMBER_LENGTH} digits.")

    if not number.isdigit():
        raise ValueError("Use digits only.")

    if len(set(number)) != NUMBER_LENGTH:
        raise ValueError("Digits must be unique.")

    return number


def calculate_feedback(secret: str, guess: str) -> Feedback:
    validate_number(secret)
    validate_number(guess)

    correct_place = sum(secret_digit == guess_digit for secret_digit, guess_digit in zip(secret, guess))
    common_digits = len(set(secret) & set(guess))
    wrong_place = common_digits - correct_place

    return Feedback(correct_place=correct_place, wrong_place=wrong_place)
