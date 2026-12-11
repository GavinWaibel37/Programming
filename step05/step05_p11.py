# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: Bigger of Two


def bigger(a, b):
    """
    Purpose: Determine the bigger of two numbers.
    Parameters: a (float) - the first number
                b (float) - the second number
    Returns: float - the bigger of the two numbers
    """
    if a > b:
        return a
    else:
        return b


first = float(input("First number: "))
second = float(input("Second number: "))

bigger_number = bigger(first, second)

if bigger_number == int(bigger_number):
    print(f"The bigger number is {int(bigger_number)}")
else:
    print(f"The bigger number is {bigger_number}")
