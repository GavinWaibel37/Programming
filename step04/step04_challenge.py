# Program: Class Score Summary
# Description: Collects student scores, calculates class average,
#              counts passing grades, and displays a summary chart.


PASSING_SCORE = 70


students = int(input("How many students? (1-30): "))
while students < 1 or students > 30:
    print("Please enter 1 to 30.")
    students = int(input("How many students? (1-30): "))


total_score = 0
passing_count = 0

for student in range(1, students + 1):
    score = float(input(f"Score for student {student}: "))
    
    while score < 0 or score > 100:
        print("Scores must be 0 to 100.")
        score = float(input(f"Score for student {student}: "))
        
    total_score += score
    
    if score >= PASSING_SCORE:
        passing_count += 1

average = total_score / students

if passing_count == 0:
    chart = "none"
else:
    chart = ""
    for _ in range(passing_count):
        chart += "#"


print("\n--- Class Summary ---")
print(f"Students:  {students}")
print(f"Average:   {average:.1f}")
print(f"Passing:   {passing_count}")
print(f"Chart:     {chart}")
