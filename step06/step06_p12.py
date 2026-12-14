# Name: Gavin
# Date: 14 Dec 2026
# Program: Average with a function


def average(numbers):
    """
    Purpose: Find the average of a list of numbers.
    Parameters: numbers (list) - the numbers to average
    Returns: float - the average
    """
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)


quiz_average = average([8, 9, 8.5, 8.5])
test_average = average([80, 90, 85])

print(f"Quiz average: {quiz_average}")
print(f"Test average: {test_average}")
