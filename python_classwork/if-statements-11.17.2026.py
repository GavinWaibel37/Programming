age = 16
print(age == 16)
print(age == 18)
print(age != 18)

score = int(input("Score: "))

if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'

print(f"Your final grade: {grade}")

#Age example

age = int(input("Age: "))

if(age < 0 or age > 120):
    print("Age must be between 0 and 120")
elif(age >= 13 and age <= 19):
    print("You're a teenager")
else:
    print("You are not a teenager")


total = 7.00

#Day of the week

day = input("Day of the week: ")

if day.lower() == "tuesday":
    print("Its tuesday boys, you get da discount")
    total = total - 2.00
else:
    print("Its not tuesday dats all I know")

#3d movie
three_d_movie = input("Is it 3d (y/n)?")

if three_d_movie.lower() == "y":
    total = total + 3.00
    print(f"The new total {total:.2f}")
else:
    print(f"Total: {total:.2f}")
