# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: Letter Grade


def letter_grade(score):
    """
    Purpose: Convert a numeric score to a letter grade.
    Parameters: score (float) - the numeric score
    Returns: str - the letter grade
    """
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


score = float(input("Score: "))
print(f"Letter grade: {letter_grade(score)}")
