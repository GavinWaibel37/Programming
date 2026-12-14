# Name: Gavin
# Date: 14 Dec 2026
# Program: Lowest and which day

temps = [61, 58, 67, 72, 64, 59, 70]

lowest = temps[0]
lowest_index = 0
for i in range(len(temps)):
    if temps[i] < lowest:
        lowest = temps[i]
        lowest_index = i

print(f"Lowest: {lowest} on day {lowest_index + 1}")
