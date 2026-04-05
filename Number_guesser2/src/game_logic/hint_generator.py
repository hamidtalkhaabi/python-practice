def provide_hint(guess, target):
    if guess < target:
        return "Your guess is too low."
    elif guess > target:
        return "Your guess is too high."
    else:
        return "Congratulations! You've guessed the correct number!"
