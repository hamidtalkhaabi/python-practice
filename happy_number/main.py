"""
A happy number is defined by the following process:
starting with any positive integer,
replace the number by the sum of the squares of its digits,
and repeat the process until the number equals 1 (where it will stay),
or it loops endlessly in a cycle that does not include 1.
Those numbers for which this process ends in 1 are happy numbers.
Return True if n is a happy number, and False if not.
"""


def is_happy_number(n):
    """
    Docstring for is_happy_number

    :param n: int: A positive integer to check if it is a happy number
    :return: bool: True if n is a happy number, False otherwise
    """

    seen_numbers = set()
    input_n = n
    while n != 1:
        n = sum([int(i) ** 2 for i in str(n)])
        if n in seen_numbers:
            print(f"{input_n} is not a happy number.")
            print(f"Cycle detected with number: {n}")
            print(100 * "-")
            return False
        seen_numbers.add(n)
    print(f"{input_n} is a happy number.")
    print(100 * "-")
    return True


if __name__ == "__main__":
    test_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 19, 23, 28, 31]
    for number in test_numbers:
        is_happy_number(number)
