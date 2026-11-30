# Name: Gavin Waibel
# Date: 2026 - 11 - 24
# Program: Step 4 - Password checker

PASSWORD = "python123"

guess = input("Enter the password: ")

while guess != PASSWORD:
    print("Try Again!")
    guess = input("Enter the password: ")

print("Access Granted!")

