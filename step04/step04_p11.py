# Name: Gavin Waibel
# Date: 2026 - 11 - 30
# Program: Step 4 - Ask again

rating = int(input("Rate the movie (1-10): "))

while rating < 1 or rating > 10:
    print("Please enter 1 to 10.")
    rating = int(input("Rate the movie (1-10): "))

print(f"Your rating: {rating}")
