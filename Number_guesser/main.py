import random


def validation(user_input):
    if not user_input.isdigit():
        print("Please enter a valid number.")
        return False

    user_guess = int(user_input)
    if user_guess < 1 or user_guess > 100:
        print("Number out of range! Please guess a number between 1 and 100.")
        return False

    return True


def main():
    rand_number = random.randint(1, 100)
    attempt = 1
    while True:
        user_guess = input("Enter your guess between 1 to 100: ")
        if user_guess == "q":
            attempt -= 1
            break

        if validation(user_guess):

            user_guess = int(user_guess)
            if user_guess < rand_number:
                print("your guess is low! Try again.")
            elif user_guess > rand_number:
                print("your guess is high! Try again.")
            else:
                print("Congratulations! You've guessed the correct number.")
                break
        else:
            continue

        attempt += 1

    print("-"*31)
    print(
        f"Thank you for playing the Number Guesser game!Your total attempt(s):{attempt}")
    print("-"*10 + ' GAME OVER ' + "-"*10)


if __name__ == "__main__":
    main()
