"""Password Generator

:Author: Hamid
:date: 2026-Feb-03
"""

import random
import string
from abc import ABC, abstractmethod

import nltk

nltk.download("words")


class PasswordGenerator(ABC):
    """Abstract Base Class for Password Generators"""

    @abstractmethod
    def generate(self) -> str:
        """Generate a password"""


class PinGenerator(PasswordGenerator):
    """Generates a numeric PIN of specified length"""

    def __init__(self, length: int = 8):
        self.length = length

    def generate(self) -> str:
        return "".join(random.choice(string.digits) for _ in range(self.length))


class RandomPasswordGenerator(PasswordGenerator):
    """Generates a random password with specified options"""

    def __init__(
        self,
        length: int = 12,
        include_symbols: bool = True,
        include_numbers: bool = True,
    ):
        self.length = length
        self.include_symbols = include_symbols
        self.include_numbers = include_numbers

    def generate(self) -> str:
        characters = string.ascii_letters
        if self.include_numbers:
            characters += string.digits
        if self.include_symbols:
            characters += string.punctuation
        return "".join(random.choice(characters) for _ in range(self.length))


class WordPasswordGenerator(PasswordGenerator):
    """Generates a password by combining random words"""

    def __init__(
        self, word_list: list = None, num_words: int = 4, separator: str = "-"
    ):
        if word_list is None:
            word_list = nltk.corpus.words.words()

        self.word_list = word_list
        self.num_words = num_words
        self.separator = separator

    def generate(self) -> str:
        words = [random.choice(self.word_list) for _ in range(self.num_words)]
        return self.separator.join(words)


if __name__ == "__main__":
    pin_gen = PinGenerator(length=6)
    print(f"Generated PIN: {pin_gen.generate()}")

    random_pass_gen = RandomPasswordGenerator(
        length=16, include_symbols=True, include_numbers=True
    )
    print(f"Generated Random Password: {random_pass_gen.generate()}")

    word_pass_gen = WordPasswordGenerator(num_words=3, separator="_")
    print(f"Generated Word Password: {word_pass_gen.generate()}")
