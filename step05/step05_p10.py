# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: Temperature Table


def to_fahrenheit(celsius):
    """
    Purpose: Convert a Celsius temperature to Fahrenheit.
    Parameters: celsius (float) - the temperature in Celsius
    Returns: float - the temperature in Fahrenheit
    """
    return celsius * 9 / 5 + 32


print("Celsius  Fahrenheit")
for celsius in range(0, 101, 20):
    fahrenheit = to_fahrenheit(celsius)
    print(f"{celsius:<9}{fahrenheit:.1f}")
