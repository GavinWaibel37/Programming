# Name: Gavin Waibel
# Date: 2026 - 11 - 24
# Program: Step 4 - Add numbers until zero

total = 0
number = int(input("Enter a number (0 to stop)"))

while number != 0:
    number = int(input("Enter a number (0 to stop)"))
    total = total + number

print(f"The total is {total}")
