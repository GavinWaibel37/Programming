# Name: Gavin Waibel
# Date: 2026 - 11 - 30
# Program: Step 4 - Count until zero

total = 0
count = 1

number = int(input("Enter a number (0 to stop): "))

while number != 0:
    count = count + 1
    total = total + number
    number = int(input("Enter a number (0 to stop): "))

print(f"You entered {count} numbers")
print(f"The total is {total}")
