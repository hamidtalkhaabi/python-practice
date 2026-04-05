def valid_input(start, end):
    while True:
        try:
            user_input = int(
                input(f"Enter a number between {start} and {end}: "))
            if start <= user_input <= end:
                return user_input
            else:
                print(
                    f"Input must be between {start} and {end}. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
