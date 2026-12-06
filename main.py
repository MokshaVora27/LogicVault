import csv
import time
from datetime import datetime
from pathlib import Path

from player import Player
from rooms import (
    play_fibonacci_lock,
    play_prime_door,
    play_secret_file,
    play_triangle_gate,
)

LEADERBOARD_FILE = Path(__file__).with_name("leaderboard.csv")


def load_leaderboard(leaderboard_file=None):
    if leaderboard_file is None:
        leaderboard_file = LEADERBOARD_FILE
    scores = []
    try:
        with open(leaderboard_file, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    scores.append(
                        {
                            "name": row["name"],
                            "escape_time": float(row["escape_time"]),
                            "date": row["date"],
                        }
                    )
                except (KeyError, TypeError, ValueError):
                    print("Skipping an invalid leaderboard entry.")
    except FileNotFoundError:
        return []
    return sorted(scores, key=lambda score: score["escape_time"])


def save_score(player, date, leaderboard_file=None):
    if leaderboard_file is None:
        leaderboard_file = LEADERBOARD_FILE
    file_exists = leaderboard_file.exists() and leaderboard_file.stat().st_size > 0
    with open(leaderboard_file, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "escape_time", "date"])
        if not file_exists:
            writer.writeheader()
        writer.writerow(
            {
                "name": player.name,
                "escape_time": "{:.2f}".format(player.escape_time),
                "date": date,
            }
        )


def show_leaderboard(scores=None):
    if scores is None:
        scores = load_leaderboard()
    print("\n===== LEADERBOARD: FASTEST FIVE =====")
    if not scores:
        print("No successful escapes have been recorded yet.")
        return
    print("{:<20} {:>12}  {}".format("Player", "Escape time", "Date"))
    for score in scores[:5]:
        print(
            "{:<20} {:>9.2f} sec  {}".format(
                score["name"], score["escape_time"], score["date"]
            )
        )


def start_game():
    name = input("Enter your name (or quit): ").strip()
    if name.casefold() == "quit":
        print("Returning to the main menu.")
        return False
    while not name:
        print("Please enter a name.")
        name = input("Enter your name (or quit): ").strip()
        if name.casefold() == "quit":
            print("Returning to the main menu.")
            return False

    player = Player(name)
    start_time = time.time()
    rooms = (
        play_prime_door,
        play_fibonacci_lock,
        play_triangle_gate,
        play_secret_file,
    )
    for room in rooms:
        if not room(player):
            print("Game ended without a recorded score.")
            return False

    elapsed_time = time.time() - start_time
    player.escape_time = elapsed_time + player.penalties
    today = datetime.now().strftime("%Y-%m-%d")
    print("\nYou escaped!")
    print("Time: {:.2f} seconds".format(elapsed_time))
    print("Penalty: {} seconds".format(player.penalties))
    print("Escape time: {:.2f} seconds".format(player.escape_time))

    try:
        save_score(player, today)
        print("Your score has been saved.")
    except OSError as error:
        print("Could not save your score: {}".format(error))
    return True


def main():
    load_leaderboard()
    while True:
        print("\n===== LOGICVAULT =====")
        print("1. Start game")
        print("2. View leaderboard")
        print("3. Exit")
        choice = input("\nEnter choice: ").strip()
        if choice == "1":
            start_game()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Thanks for playing LogicVault!")
            break
        else:
            print("Invalid menu choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
