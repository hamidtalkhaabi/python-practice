from src.utils.guess_validator import valid_input
from src.game_logic.number_generator import generate_number
from src.game_logic.hint_generator import provide_hint
from src.game_logic.scorer import attempt_counter


def main():
    aaa = np.array([1, 2, 3])
    attempts = 0
    random_number = generate_number(1, 100)

    while True:
        attempts = attempt_counter(attempts)
        user_guess = valid_input(1, 100)

        hint = provide_hint(user_guess, random_number)
        print(hint)
        if user_guess == random_number:
            break
    print("Total attempts:", attempts)


if __name__ == "__main__":
    main()
