"""
Docstring for main
"""

import random


def monty_hall_game(switch: bool):
    """
    Docstring for monty_hall_game

    :param switch: Description
    :type switch: bool
    """
    doors = ["goat", "goat", "car"]
    random.shuffle(doors)
    person_choice = random.randint(0, 2)

    possible_doors = [i for i in range(3) if i != person_choice and doors[i] != "car"]
    door_revealed = random.choice(possible_doors)

    if switch:
        final_choice = [
            i for i in range(3) if i != person_choice and i != door_revealed
        ][0]
    else:
        final_choice = person_choice

    return doors[final_choice] == "car"


def simulate_game(num_games: int = 1000):
    wins_without_switch = sum([monty_hall_game(False) for _ in range(num_games)])
    wins_with_switch = sum([monty_hall_game(True) for _ in range(num_games)])

    return wins_without_switch, wins_with_switch


if __name__ == "__main__":
    NUM_GAMES = 200
    winrate_without_switch, winrate_with_switch = simulate_game(NUM_GAMES)
    print(
        f"winrate with switch: {winrate_with_switch},\
    \nwinrate without switch: {winrate_without_switch}"
    )
