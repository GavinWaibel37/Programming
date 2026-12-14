# Name: Gavin
# Date: 14 Dec 2026
# Program: Total and average

prices = [4.99, 12.50, 3.25, 8.00]

total = 0
for price in prices:
    total += price

average = total / len(prices)
print(f"Total:   ${total:.2f}")
print(f"Average: ${average:.2f}")
