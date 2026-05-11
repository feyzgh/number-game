"""Tkinter UI for Number Guess."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from number_game.game import NUMBER_LENGTH, NumberGuessGame


class NumberGuessApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Number Guess")
        self.resizable(False, False)

        self.game = NumberGuessGame()
        self.guess_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Enter a 4-digit guess with unique digits.")
        self.attempts_var = tk.StringVar(value="Attempts: 0")

        self._build_ui()

    def _build_ui(self) -> None:
        frame = ttk.Frame(self, padding=16)
        frame.grid(row=0, column=0, sticky="nsew")

        title = ttk.Label(frame, text="Number Guess", font=("Segoe UI", 18, "bold"))
        title.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 8))

        instructions = ttk.Label(
            frame,
            text="Guess the computer's 4-digit number. Digits do not repeat.",
            wraplength=360,
        )
        instructions.grid(row=1, column=0, columnspan=3, sticky="w", pady=(0, 12))

        entry = ttk.Entry(frame, textvariable=self.guess_var, width=12, font=("Segoe UI", 14))
        entry.grid(row=2, column=0, sticky="w")
        entry.focus()
        entry.bind("<Return>", lambda _event: self.submit_guess())

        guess_button = ttk.Button(frame, text="Guess", command=self.submit_guess)
        guess_button.grid(row=2, column=1, padx=(8, 0), sticky="w")

        new_game_button = ttk.Button(frame, text="New Game", command=self.new_game)
        new_game_button.grid(row=2, column=2, padx=(8, 0), sticky="w")

        status = ttk.Label(frame, textvariable=self.status_var, wraplength=360)
        status.grid(row=3, column=0, columnspan=3, sticky="w", pady=(12, 4))

        attempts = ttk.Label(frame, textvariable=self.attempts_var)
        attempts.grid(row=4, column=0, columnspan=3, sticky="w", pady=(0, 8))

        self.history = tk.Listbox(frame, width=42, height=10)
        self.history.grid(row=5, column=0, columnspan=3, sticky="ew")

    def submit_guess(self) -> None:
        try:
            feedback = self.game.make_guess(self.guess_var.get())
        except ValueError as error:
            self.status_var.set(str(error))
            return

        guess = self.game.history[-1].guess
        attempt_count = len(self.game.history)
        self.history.insert(tk.END, f"{attempt_count:>2}. {guess}  ->  {feedback}")
        self.attempts_var.set(f"Attempts: {attempt_count}")
        self.guess_var.set("")

        if self.game.is_solved:
            self.status_var.set(f"Solved in {attempt_count} guesses. The number was {guess}.")
        else:
            self.status_var.set(f"{guess} gives {feedback}. Try again.")

    def new_game(self) -> None:
        self.game = NumberGuessGame()
        self.guess_var.set("")
        self.status_var.set("New game started. Enter a 4-digit guess with unique digits.")
        self.attempts_var.set("Attempts: 0")
        self.history.delete(0, tk.END)


def main() -> None:
    app = NumberGuessApp()
    app.mainloop()


if __name__ == "__main__":
    main()
