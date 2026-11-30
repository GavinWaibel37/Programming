# Name: Gavin Waibel
# Date: 2026 - 11 - 24
# Program: Step 4 - Average 5 test scores

test_score = int(input("Test Score: "))
total = 0

#Range 4 bc I ask for it above too
for i in range(4):
    total = total + test_score
    test_score = int(input("Test Score: "))

average = total / 5
print(f"Average: {average}")
