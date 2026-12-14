# Name: Gavin
# Date: 14 Dec 2026
# Program: Team list from input

team = []

for i in range(3):
    name = input("Player name: ")
    team.append(name)

print("Team:", ", ".join(team))
