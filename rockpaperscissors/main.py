"""ROCK PAPER SCISSORS

:Author: Hamid Talkhabi
:Date: 2026-02-02
"""

import random


class RockPaperScissors:
    """
    Main class to handle the Rock-Paper-Scissors game logic.
    """

    def __init__(self):
        self.choices = ["rock", "paper", "scissors"]

    def get_user_choice(self):
        """Gets the user's choice of rock, paper, or scissors.

        :return: _user's choice
        :rtype: str
        """
        choice = input("Enter rock, paper, or scissors: ").lower()
        while choice not in self.choices:
            choice = input(
                "Invalid choice. Please enter rock, paper, or scissors: "
            ).lower()
        return choice

    def get_computer_choice(self):
        """Randomly selects the computer's choice of rock, paper, or scissors.

        :return: _computer's choice
        :rtype: str
        """
        return random.choice(self.choices)

    def determine_winner(self, user_choice, computer_choice):
        """Determines the winner of the game.

        :param user_choice: _user's choice
        :type user_choice: str
        :param computer_choice: _computer's choice
        :type computer_choice: str
        :return: _result of the game
        :rtype: str
        """
        if user_choice == computer_choice:
            return "It's a tie!"
        elif (
            (user_choice == "rock" and computer_choice == "scissors")
            or (user_choice == "paper" and computer_choice == "rock")
            or (user_choice == "scissors" and computer_choice == "paper")
        ):
            return "You win!"
        else:
            return "Computer wins!"

    def play(self):
        """Plays a round of Rock-Paper-Scissors."""

        user_choice = self.get_user_choice()
        print(f"You chose: {user_choice}")
        computer_choice = self.get_computer_choice()
        print(f"Computer chose: {computer_choice}")
        print(self.determine_winner(user_choice, computer_choice))


if __name__ == "__main__":
    while True:
        game = RockPaperScissors()
        game.play()
        continue_playing = input(
            "if you want to play again press enter any key,\
                else press 'q' to quit: "
        ).lower()
        if continue_playing == "q":
            break
