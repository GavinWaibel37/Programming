# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: A Line of Any Length


def print_line(symbol, length):
    """
    Purpose: Print a line made by repeating a symbol.
    Parameters: symbol (str) - the symbol to repeat
                length (int) - the number of times to repeat the symbol
    Returns: None
    """
    line = ""
    for _ in range(length):
        line += symbol
    print(line)


print_line("*", 10)
print_line("-", 15)
print_line("#", 5)
