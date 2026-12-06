import csv
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import main
import rooms
from player import Player


class LogicVaultTests(unittest.TestCase):
    def test_correct_prime_answer_opens_door_after_wrong_answer_penalty(self):
        player = Player("Asha")
        with patch("rooms.random.randint", return_value=23):
            with patch("builtins.input", side_effect=["27", "29"]):
                with redirect_stdout(StringIO()):
                    completed = rooms.play_prime_door(player)
        self.assertTrue(completed)
        self.assertEqual(player.penalties, 10)

    def test_invalid_prime_answer_adds_ten_seconds(self):
        player = Player("Asha")
        with patch("rooms.random.randint", return_value=23):
            with patch("builtins.input", side_effect=["twenty-nine", "29"]):
                with redirect_stdout(StringIO()):
                    completed = rooms.play_prime_door(player)
        self.assertTrue(completed)
        self.assertEqual(player.penalties, 10)

    def test_correct_fibonacci_answer_opens_door(self):
        player = Player("Asha")
        with patch("rooms.random.randint", return_value=5):
            with patch("builtins.input", return_value="8"):
                with redirect_stdout(StringIO()):
                    completed = rooms.play_fibonacci_lock(player)
        self.assertTrue(completed)
        self.assertEqual(player.penalties, 0)

    def test_triangle_options_contain_exactly_one_right_triangle(self):
        for _ in range(20):
            options = rooms.make_triangle_options()
            self.assertEqual(len(options), 3)
            self.assertEqual(sum(rooms.is_right_triangle(side) for side in options), 1)

    def test_correct_triangle_answer_opens_door(self):
        player = Player("Asha")
        options = [(2, 3, 4), (6, 8, 10), (5, 5, 5)]
        with patch("rooms.make_triangle_options", return_value=options):
            with patch("builtins.input", return_value="B"):
                with redirect_stdout(StringIO()):
                    completed = rooms.play_triangle_gate(player)
        self.assertTrue(completed)
        self.assertEqual(player.penalties, 0)

    def test_every_clue_has_one_word_appearing_exactly_three_times(self):
        clue_path = Path(rooms.__file__).with_name("clues.txt")
        with open(clue_path, "r", encoding="utf-8") as clue_file:
            for clue in clue_file:
                if clue.strip():
                    self.assertEqual(len(rooms.words_appearing_three_times(clue)), 1)

    def test_correct_secret_file_answer_opens_door(self):
        player = Player("Asha")
        clue = "A silver key waits. Find the key. Keep the key safe."
        with tempfile.TemporaryDirectory() as folder:
            clue_path = Path(folder) / "clue.txt"
            clue_path.write_text(clue, encoding="utf-8")
            with patch("builtins.input", return_value="key"):
                with redirect_stdout(StringIO()):
                    completed = rooms.play_secret_file(player, clue_path)
        self.assertTrue(completed)
        self.assertEqual(player.penalties, 0)

    def test_quitting_does_not_create_or_save_a_score(self):
        with tempfile.TemporaryDirectory() as folder:
            leaderboard_path = Path(folder) / "scores.csv"
            with patch.object(main, "LEADERBOARD_FILE", leaderboard_path):
                with patch("builtins.input", side_effect=["1", "Asha", "quit", "3"]):
                    with redirect_stdout(StringIO()):
                        main.main()
            self.assertFalse(leaderboard_path.exists())

    def test_game_runs_all_rooms_and_saves_combined_escape_time(self):
        with tempfile.TemporaryDirectory() as folder:
            leaderboard_path = Path(folder) / "scores.csv"
            with patch.object(main, "LEADERBOARD_FILE", leaderboard_path):
                with patch("builtins.input", return_value="Asha"):
                    with patch.object(main.time, "time", side_effect=[100.0, 130.0]):
                        with patch.object(main, "play_prime_door", return_value=True) as prime:
                            with patch.object(main, "play_fibonacci_lock", return_value=True) as fib:
                                with patch.object(main, "play_triangle_gate", return_value=True) as triangle:
                                    with patch.object(main, "play_secret_file", return_value=True) as secret:
                                        main.start_game()
            for room in (prime, fib, triangle, secret):
                room.assert_called_once()
            saved_scores = main.load_leaderboard(leaderboard_path)
            self.assertEqual(len(saved_scores), 1)
            self.assertEqual(saved_scores[0]["name"], "Asha")
            self.assertEqual(saved_scores[0]["escape_time"], 30.0)

    def test_leaderboard_sorts_and_displays_only_five_fastest(self):
        with tempfile.TemporaryDirectory() as folder:
            leaderboard_path = Path(folder) / "scores.csv"
            with open(leaderboard_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(
                    file, fieldnames=["name", "escape_time", "date"]
                )
                writer.writeheader()
                for score in range(10, 0, -1):
                    writer.writerow(
                        {
                            "name": "Player{}".format(score),
                            "escape_time": score,
                            "date": "2026-01-01",
                        }
                    )
            scores = main.load_leaderboard(leaderboard_path)
            self.assertEqual(
                [score["escape_time"] for score in scores],
                [float(value) for value in range(1, 11)],
            )
            output = StringIO()
            with redirect_stdout(output):
                main.show_leaderboard(scores)
            self.assertIn("Player1", output.getvalue())
            self.assertIn("Player5", output.getvalue())
            self.assertNotIn("Player6", output.getvalue())

    def test_missing_clue_and_leaderboard_files_are_handled(self):
        with tempfile.TemporaryDirectory() as folder:
            missing_file = Path(folder) / "missing.txt"
            with redirect_stdout(StringIO()):
                completed = rooms.play_secret_file(Player("Asha"), missing_file)
            self.assertFalse(completed)
            self.assertEqual(main.load_leaderboard(missing_file), [])


if __name__ == "__main__":
    unittest.main()
