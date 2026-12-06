import random
from pathlib import Path

CLUE_FILE = Path(__file__).with_name("clues.txt")


def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, number):
        if number % divisor == 0:
            return False
    return True


def next_prime_after(number):
    candidate = number + 1
    while not is_prime(candidate):
        candidate += 1
    return candidate


def play_prime_door(player):
    number = random.randint(20, 50)
    answer_key = next_prime_after(number)
    print("\nROOM 1: Prime Door")
    print("Enter the next prime number after {}.".format(number))

    while True:
        answer = input("Your answer (or quit): ").strip()
        if answer.casefold() == "quit":
            return False
        try:
            guess = int(answer)
        except ValueError:
            player.add_penalty()
            print("Invalid answer! 10-second penalty.")
            continue
        if guess == answer_key:
            print("Door opened!")
            return True
        player.add_penalty()
        print("Wrong! 10-second penalty.")


def make_fibonacci_sequence():
    sequence = [1, 1]
    sequence_length = random.randint(5, 7)
    while len(sequence) < sequence_length:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


def play_fibonacci_lock(player):
    sequence = make_fibonacci_sequence()
    answer_key = sequence[-1] + sequence[-2]
    shown_sequence = ", ".join(str(number) for number in sequence)
    print("\nROOM 2: Fibonacci Lock")
    print("What number comes next? {}, ?".format(shown_sequence))

    while True:
        answer = input("Your answer (or quit): ").strip()
        if answer.casefold() == "quit":
            return False
        try:
            guess = int(answer)
        except ValueError:
            player.add_penalty()
            print("Invalid answer! 10-second penalty.")
            continue
        if guess == answer_key:
            print("Door opened!")
            return True
        player.add_penalty()
        print("Wrong! 10-second penalty.")


def is_right_triangle(sides):
    ordered_sides = sorted(sides)
    return ordered_sides[0] ** 2 + ordered_sides[1] ** 2 == ordered_sides[2] ** 2


def make_triangle_options():
    right_triangles = [(3, 4, 5), (5, 12, 13), (8, 15, 17)]
    distractors = [
        (2, 3, 4),
        (5, 5, 5),
        (3, 4, 6),
        (4, 5, 6),
        (4, 6, 7),
        (7, 8, 10),
    ]
    options = [random.choice(right_triangles)]
    options.extend(random.sample(distractors, 2))
    random.shuffle(options)
    return options


def play_triangle_gate(player):
    options = make_triangle_options()
    print("\nROOM 3: Triangle Gate")
    print("Which set of sides forms a right-angled triangle?")
    for index, sides in enumerate(options):
        print("{}. {}".format(chr(ord("A") + index), sides))

    while True:
        answer = input("Your answer (A, B, C, or quit): ").strip().upper()
        if answer.casefold() == "quit":
            return False
        if answer not in ("A", "B", "C"):
            player.add_penalty()
            print("Invalid answer! 10-second penalty.")
            continue
        selected_sides = options[ord(answer) - ord("A")]
        if is_right_triangle(selected_sides):
            print("Door opened!")
            return True
        player.add_penalty()
        print("Wrong! 10-second penalty.")


def words_appearing_three_times(clue):
    word_counts = {}
    cleaned_clue = "".join(
        character.casefold() if character.isalnum() else " "
        for character in clue
    )
    for word in cleaned_clue.split():
        word_counts[word] = word_counts.get(word, 0) + 1
    return [word for word, count in word_counts.items() if count == 3]


def play_secret_file(player, clue_file=CLUE_FILE):
    print("\nROOM 4: Secret File")
    try:
        with open(clue_file, "r", encoding="utf-8") as file:
            clues = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print("Room unavailable: clues.txt could not be found.")
        return False
    except OSError as error:
        print("Room unavailable: could not read the clue file ({})".format(error))
        return False

    if not clues:
        print("Room unavailable: the clue file is empty.")
        return False

    clue = random.choice(clues)
    answers = words_appearing_three_times(clue)
    if len(answers) != 1:
        print("Room unavailable: the clue file must contain valid clues.")
        return False

    print(clue)
    print("Which word appears exactly three times?")
    while True:
        answer = input("Your answer (or quit): ").strip().casefold()
        if answer == "quit":
            return False
        if answer == answers[0]:
            print("Door opened!")
            return True
        player.add_penalty()
        print("Wrong! 10-second penalty.")
