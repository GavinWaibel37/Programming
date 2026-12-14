# Name: Gavin
# Date: 14 Dec 2026
# Program: Highest temperature

temps = [61, 58, 67, 72, 64, 59, 70]

highest = temps[0]
for temperature in temps:
    if temperature > highest:
        highest = temperature

print("Highest:", highest)
