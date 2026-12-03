def double(number):
    return number * 2

double(12)

print(f"Double 12: {double(12)}")


def area_print(width, length):
    print(width * length)

area_print(20, 20)

def area_return(width, length):
    return (width * lenght)

def calculate_tip(bill, percent):
    #this is a Docstring
    """Purpose: worh out the tip on a restaurant
    Parameters: bill (float) - the bill amount
                percent (int) - the tip percent, example: 20
    Returns: the tip amount
    """

    return bill * (percent / 100)

print(f"Tip: ${calculate_tip(12.00, 0)}")
print(f"Tip: ${calculate_tip(20.00, 20)}")
print(f"Tip: ${calculate_tip(20.00, 20):.2f}")

def letter_grade(score):
    """
    Docstring to descriobe the function and parameters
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


print(f"Your letter grade is: {letter_grade(86)}")



for score in [85, 92, 98]:
    print(f"{score}: {letter_grade(score)}")



def calculate_total(price, quantity):
    """
    Docstring to descriobe the function and parameters
    """
    return price * quantity


def main():
    """
    Docstring to descriobe the function and parameters
    """
    #Input
    price = float(input("Input the price (float): "))
    quantity = int(input("Input the quantity (int): "))

    #Processing
    total = calculate_total(price, quantity)

    #Output
    print(f"Price: ${price}, Quantity: {quantity}, Total: ${total}:.2f")

if __name__ == "__main__":
    main()


    



