# Name: Ryan McMaster
# Date: 14 Dec 2026
# Program: Price List - ask for a price and print the fromatted price list

def get_prices(count):
    """
    Purpose: Ask for a price and repeat until it is from 1 to 10.
    Parameters: count (int) - the number of prices to get
    Returns: list of prices
    """
    prices = []
    for i in range(count):
        price = float(input(f"Price {i + 1}: "))
        prices.append(price)
    return prices


def print_prices(prices):
    """
    Purpose: Print the formatted price list.
    Parameters: prices (list) - the list of prices
    Returns: None
    """
    print("\n--- Price List ---")
    for i in range(len(prices)):
        print(f"Price {i + 1}: ${prices[i]:.2f}")




prices = get_prices(4)
print_prices(prices)