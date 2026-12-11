# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: Pizza Order

PIZZA_PRICE = 11.99
TAX_RATE = 0.0675


def get_pizza_count():
    """
    Purpose: Ask for a pizza count and repeat until it is from 1 to 10.
    Parameters: None
    Returns: int - the valid pizza count
    """
    count = int(input("How many pizzas? (1-10): "))
    while count < 1 or count > 10:
        print("Please enter 1 to 10.")
        count = int(input("How many pizzas? (1-10): "))
    return count


def calculate_subtotal(pizzas):
    """
    Purpose: Calculate the subtotal for a pizza order.
    Parameters: pizzas (int) - the number of pizzas
    Returns: float - the subtotal
    """
    return pizzas * PIZZA_PRICE


def calculate_tax(subtotal):
    """
    Purpose: Calculate tax for a pizza order subtotal.
    Parameters: subtotal (float) - the order subtotal
    Returns: float - the tax amount
    """
    return subtotal * TAX_RATE


def print_receipt(name, pizzas, subtotal, tax):
    """
    Purpose: Print the completed pizza order receipt.
    Parameters: name (str) - the name for the order
                pizzas (int) - the number of pizzas
                subtotal (float) - the order subtotal
                tax (float) - the tax amount
    Returns: None
    """
    total = subtotal + tax
    print(f"\n--- Order for {name} ---")
    print(f"Pizzas:    {pizzas}")
    print(f"Subtotal:  ${subtotal:.2f}")
    print(f"Tax:       ${tax:.2f}")
    print(f"Total:     ${total:.2f}")


def main():
    """
    Purpose: Collect order information and print the pizza receipt.
    Parameters: None
    Returns: None
    """
    # Input
    name = input("Name for the order: ")
    pizzas = get_pizza_count()

    # Processing
    subtotal = calculate_subtotal(pizzas)
    tax = calculate_tax(subtotal)

    # Output
    print_receipt(name, pizzas, subtotal, tax)


if __name__ == "__main__":
    main()
