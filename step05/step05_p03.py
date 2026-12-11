# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: Square Numbers


def square(number):
    """
    Purpose: Calculate the square of a number.
    Parameters: number (int) - the number to square
    Returns: int - the number multiplied by itself
    """
    return number * number


for number in range(1, 6):
    print(f"{number} squared is {square(number)}")
