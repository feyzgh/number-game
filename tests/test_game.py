import unittest

from number_game.game import Feedback, NumberGuessGame, calculate_feedback, generate_secret, validate_number


class FeedbackTests(unittest.TestCase):
    def test_example_feedback(self) -> None:
        self.assertEqual(calculate_feedback("3579", "3912"), Feedback(1, 1))

    def test_exact_match(self) -> None:
        self.assertEqual(calculate_feedback("3579", "3579"), Feedback(4, 0))

    def test_no_matching_digits(self) -> None:
        self.assertEqual(calculate_feedback("3579", "0124"), Feedback(0, 0))

    def test_matching_digits_in_wrong_places(self) -> None:
        self.assertEqual(calculate_feedback("3579", "9753"), Feedback(0, 4))

    def test_feedback_string_format(self) -> None:
        self.assertEqual(str(Feedback(2, 1)), "+2-1")


class ValidationTests(unittest.TestCase):
    def test_accepts_four_unique_digits(self) -> None:
        self.assertEqual(validate_number(" 3579 "), "3579")

    def test_rejects_short_guess(self) -> None:
        with self.assertRaises(ValueError):
            validate_number("123")

    def test_rejects_repeated_digits(self) -> None:
        with self.assertRaises(ValueError):
            validate_number("1123")

    def test_rejects_letters(self) -> None:
        with self.assertRaises(ValueError):
            validate_number("12a4")


class GameTests(unittest.TestCase):
    def test_generate_secret_has_four_unique_digits(self) -> None:
        secret = generate_secret()

        self.assertEqual(len(secret), 4)
        self.assertTrue(secret.isdigit())
        self.assertEqual(len(set(secret)), 4)

    def test_make_guess_records_history(self) -> None:
        game = NumberGuessGame(secret="3579")

        feedback = game.make_guess("3912")

        self.assertEqual(feedback, Feedback(1, 1))
        self.assertEqual(len(game.history), 1)
        self.assertEqual(game.history[0].guess, "3912")

    def test_is_solved_after_exact_guess(self) -> None:
        game = NumberGuessGame(secret="3579")

        game.make_guess("3579")

        self.assertTrue(game.is_solved)


if __name__ == "__main__":
    unittest.main()
