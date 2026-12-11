# Name: Gavin Waibel
# Date: 2026 - 12 - 11
# Program: Rectangle Area and Perimeter


def calculate_area(width, height):
    """
    Purpose: Calculate the area of a rectangle.
    Parameters: width (float) - the rectangle width
                height (float) - the rectangle height
    Returns: float - the rectangle area
    """
    return width * height


def calculate_perimeter(width, height):
    """
    Purpose: Calculate the perimeter of a rectangle.
    Parameters: width (float) - the rectangle width
                height (float) - the rectangle height
    Returns: float - the rectangle perimeter
    """
    return 2 * (width + height)


width = float(input("Width: "))
height = float(input("Height: "))

area = calculate_area(width, height)
perimeter = calculate_perimeter(width, height)

print(f"Area:      {area}")
print(f"Perimeter: {perimeter}")
