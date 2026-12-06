# LogicVault: A Text-Based Challenge System Using Python

LogicVault is a text-based escape game made for a Python college mini project.
The player must solve four randomized puzzle rooms to escape the vault.

## Features

- Enter a player name and solve four rooms in order.
- Try prime-number, Fibonacci, triangle, and word-count puzzles.
- Type `quit` in a room to return to the menu without saving a score.
- Get a 10-second penalty for each wrong or invalid room answer.
- Save successful escape times and dates to a leaderboard.
- View the five fastest scores.

## How to Run

1. Open a terminal in the project folder.
2. Run:

   ```text
   python main.py
   ```

3. Choose an option from the menu. Python 3 is required; no third-party
   packages are needed.

Run the automated tests with:

```text
python -m unittest
```

## Project Files

| File or folder | Purpose |
| --- | --- |
| `main.py` | Displays the menu and controls the game, timer, and leaderboard. |
| `rooms.py` | Contains the four room functions and puzzle helpers. |
| `player.py` | Defines the `Player` class and tracks the player's penalties and escape time. |
| `clues.txt` | Supplies clue choices for the Secret File room. |
| `leaderboard.csv` | Stores successful players' names, escape times, and dates. |
| `test_logicvault.py` | Tests room answers, penalties, clues, quit behavior, and leaderboard behavior. |
| `Screenshot/` | Contains the project screenshots listed below. |

## How the Rooms Work

1. **Prime Door:** A random number is shown; enter the next prime number.
2. **Fibonacci Lock:** Complete a randomly sized Fibonacci sequence.
3. **Triangle Gate:** Choose which of three side sets forms a right-angled triangle.
4. **Secret File:** Read a clue and enter the word that appears exactly three times.

## Timer, Penalties, and Leaderboard

The timer starts after the player enters their name. It measures the time
spent completing the rooms. Each wrong or invalid answer in a room adds
10 seconds to the penalty total. The final escape time is the elapsed time
plus the penalties. Quitting before escaping does not save a score.

Successful scores are written to `leaderboard.csv` with the player's name,
escape time, and date. The game loads scores when displaying the leaderboard,
sorts them from fastest to slowest, and displays up to five players.

## Python Concepts Used

- **Classes and objects:** `Player` stores information for the current player.
- **Modules and imports:** `main.py` imports the player and room code.
- **Functions, loops, and conditions:** Organize the game and repeat menus and
  answer prompts until a room is solved or the player quits.
- **Randomization:** Varies numbers, sequences, triangle options, and clues.
- **Lists and tuples:** Hold sequences and triangle side sets.
- **Dictionaries and strings:** Count the words in each Secret File clue.
- **File handling and exceptions:** Read clue text and safely load or save CSV scores.
- **Time and dates:** Measure elapsed time and record the score date.

## Screenshots

The workspace has a folder named `Screenshot` (singular). These links point to
the image files that are present there:

- [Main menu](Screenshot/Menu.png)
- [Room 1](Screenshot/Room1.png)
- [Room 2](Screenshot/Room2.png)
- [Room 3](Screenshot/Room%203.png)
- [Room 4](Screenshot/Room4.png)
- [Leaderboard](Screenshot/LeaderBoard.png)
