# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: Average of Three


def average_of_three(a, b, c):
    """
    Purpose: Calculate the average of three numbers.
    Parameters: a (float) - the first number
                b (float) - the second number
                c (float) - the third number
    Returns: float - the average of the three numbers
    """
    return (a + b + c) / 3


score1 = float(input("Score 1: "))
score2 = float(input("Score 2: "))
score3 = float(input("Score 3: "))

average = average_of_three(score1, score2, score3)
print(f"Average: {average:.1f}")
