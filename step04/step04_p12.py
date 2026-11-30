# Name: Gavin Waibel
# Date: 2026 - 11 - 30
# Program: Step 4 - Star Bar

bar = ""
name = input("Player Name: ")
ptsScored = int(input("Points Scored: "))

for p in range(ptsScored):
    bar = bar + "*"

print(f"{name}: {bar}")
