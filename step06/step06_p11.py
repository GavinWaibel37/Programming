# Name: Gavin
# Date: 14 Dec 2026
# Program: Sort both ways

times = [48, 52, 45, 50, 47]

fastest = sorted(times)
slowest = sorted(times, reverse=True)

print("Fastest first:", fastest)
print("Slowest first:", slowest)
print("Original:      ", times)
