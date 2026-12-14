# Name: Gavin Luke
# Date: 14 Dec 2026
# Program: Daily Steps Tracker

GOAL = 10000


def main():
    """
    Purpose: Get daily step counts and print a summary report.
    Parameters: None
    Returns: None
    """
    # Input
    days = int(input("How many days? (1-7): "))
    while days < 1 or days > 7:
        print("Please enter 1 to 7.")
        days = int(input("How many days? (1-7): "))

    steps = []
    for day in range(1, days + 1):
        steps.append(int(input(f"Steps on day {day}: ")))

    # Processing
    total = 0
    reached_goal = 0
    best_index = 0

    for i in range(len(steps)):
        total += steps[i]
        if steps[i] >= GOAL:
            reached_goal += 1
        if steps[i] > steps[best_index]:
            best_index = i

    average = total / len(steps)
    sorted_steps = sorted(steps)

    # Output
    print()
    print("--- Step Report ---")
    print(f"Total steps:   {total}")
    print(f"Average:       {average:.1f}")
    print(f"Best day:      day {best_index + 1} ({steps[best_index]} steps)")
    print(f"Goal reached:  {reached_goal} of {days} days")
    print("Sorted:        " + str(sorted_steps))


if __name__ == "__main__":
    main()
