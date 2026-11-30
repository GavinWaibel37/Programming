
# Print "Hi" 8 times w/ out using a loop
print("Hi")
print("Hi")
print("Hi")
print("Hi")
print("Hi")
print("Hi")
print("Hi")
print("Hi")

#Print "Hi" 8 times using a loop
for i in range(8):
    print("Hi")

# Loop variable doesnt need to be named i, everything needs indentation to be in the loop

# Watch the number print, range of 1-5
for i in range(1, 6):
    print(f"Loop iteration: {i}")

#Can use math in loops (wowwwww)
for number in range(1,6):
    print(f"{number} doubled is {number *2}")

#Using input on loops
name = input("Your Name: ")
times = int(input("How many times do you want to print your name? "))

for i in range(times):
    print(name)

#Making steps with loops
for step in range(1,6):
    print("#" * step)

total = 0

for number in range(1, 6):
    total = total + number
    print(f"Current total: {total}")

print(f"Final total: {total}")

count = 3
while count < 5:
    print(f"Count is {count}")
    count += 1

SECRET = "imGay"

guess = input("Guess the password: ")
while guess != SECRET:
    print("Wrong password, try again")
    guess = input("Guess the password: ")
    

print("youre in!")


#Functions practice 
def say_hello():
    print("Hello!")
    print("Welcome to the class.")

#Functions are called by their name and parentheses
say_hello()

def cheer(team):
    print(f"go {team}!")

for i in range(3):
    cheer("Pirates")
