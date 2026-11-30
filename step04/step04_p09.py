# Name: Gavin Waibel
# Date: 2026 - 11 - 24
# Program: Step 4 - Positive or negative

input_num = int(input("Enter a number (0 to stop): "))

while input_num != 0:
    if(input_num < 0):    
        print("Negative")
    elif(input_num > 0):
        print("Positive")
    input_num = int(input("Enter a number (0 to stop): "))

print("All done.")
