# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: Tip Calculator


def calculate_tip(bill, percent):
    """
    Purpose: Calculate the tip for a restaurant bill.
    Parameters: bill (float) - the bill amount
                percent (int) - the tip percentage
    Returns: float - the tip amount
    """
    return bill * (percent / 100)


bill = float(input("Bill amount: "))
tip_percent = int(input("Tip percent: "))

tip = calculate_tip(bill, tip_percent)
total = bill + tip

print(f"Tip:   ${tip:.2f}")
print(f"Total: ${total:.2f}")
