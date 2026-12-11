# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: Even or Odd


def is_even(number):
    """
    Purpose: Determine whether a number is even.
    Parameters: number (int) - the number to check
    Returns: bool - True if the number is even, False if it is odd
    """
    return number % 2 == 0


number = int(input("Enter a number: "))

if is_even(number):
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")
