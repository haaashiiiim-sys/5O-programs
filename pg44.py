count = 0
total = 0

while True:
    marks = float(input("Enter marks (-1 to stop): "))

    if marks == -1:
        break

    count = count + 1
    total = total + marks

    if count == 1:
        highest = marks
        lowest = marks
    else:
        if marks > highest:
            highest = marks

        if marks < lowest:
            lowest = marks

if count > 0:
    average = total / count

    print("\n----- MARKS REPORT -----")
    print("Count:", count)
    print("Total:", total)
    print("Average:", average)
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)

else:
    print("No marks entered")
    print("Invalid choice")
