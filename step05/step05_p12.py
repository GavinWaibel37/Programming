# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: Order Cost


def calculate_total(price, quantity):
    """
    Purpose: Calculate the total cost of an order.
    Parameters: price (float) - the price of one item
                quantity (int) - the number of items
    Returns: float - the total cost of the order
    """
    return price * quantity


def main():
    """
    Purpose: Ask for order details and display the total cost.
    Parameters: None
    Returns: None
    """
    item = input("Item: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    total = calculate_total(price, quantity)

    print(f"{quantity} {item} cost ${total:.2f}")


if __name__ == "__main__":
    main()
