print("=" * 50)
print("       STUDENT POCKET CGPA SYSTEM")
print("=" * 50)

while True:

    subjects = int(input("\nEnter Total Courses Offered: "))

    total_load = 0
    total_quality = 0

    for i in range(subjects):

        print(f"\nCOURSE {i + 1}")

        load = int(input("Enter Course Unit: "))
        mark = int(input("Enter Course Score: "))

        match mark:

            case x if 70 <= x <= 100:
                grade = "A"
                point = 5

            case x if 60 <= x <= 69:
                grade = "B"
                point = 4

            case x if 50 <= x <= 59:
                grade = "C"
                point = 3

            case x if 45 <= x <= 49:
                grade = "D"
                point = 2

            case x if 40 <= x <= 44:
                grade = "E"
                point = 1

            case x if 0 <= x <= 39:
                grade = "F"
                point = 0

            case _:
                print("Invalid Score Entered.")
                continue

        quality = load * point

        total_load += load
        total_quality += quality

        print("Grade Obtained :", grade)
        print("Grade Point    :", point)
        print("Quality Point  :", quality)

    result = total_quality / total_load

    print("\n" + "=" * 30)
    print("      RESULT")
    print("=" * 30)
    print("Total Units       :", total_load)
    print("Total Quality     :", total_quality)
    print("Calculated CGPA   :", round(result, 2))
    print("=" * 30)

    decision = input("\nPress Y to Continue or N to Exit: ").upper()

    match decision:
        case "Y":
            print("\nStarting New Calculation...")
            continue

        case "N":
            print("\nProgram Terminated.")
            break

        case _:
            print("\nInvalid Option.")
            break