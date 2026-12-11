snacks = ["Chips", "papa johns", "Cheese Sticks", "100 yams"]
scores = [100, 96, 88, 98, 99]

print(snacks)
print(scores)

print(scores[0])
print(snacks[2])

print(snacks[-1]) #Gives the last value

# Adding a vlue to a list
names = []
names.append("Ryan McMaster")
names.append("Myan RcMaster")
names.append("Myan McRaster")
print(names)

#Numbers
prices = [3.5, 100.0, 14.0]
for i in prices:
    print(f"${i:.2f}")

#Strings
for i in range(len(snacks)):
    print(f"{i + 1}. {snacks[i]}")


#Fill dat list
scores = [63, 96, 76, 81]
how_many = int(input("How many scores?" ))

for count in range(how_many):
    user_input = int(input("Input a score: "))
    scores.append(user_input)

print(scores)

#Average dat list
total = 0
for count in range(len(scores)):
    total = total + scores[count]

average = total / len(scores)

print(f"Average: {average}")

highest = scores[0]
for count in range(len(scores)):
    if scores[count] > highest:
        highest = scores[count]
print(f"Highest score: {highest}")


print(sorted(scores)) #Built in sort
print(sorted(scores, reverse = True))

names = ["Connor", "Luke", "Santa", "Blackbeard"]
print(", ".join(names))
