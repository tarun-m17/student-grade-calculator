def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def main():
    print("===== STUDENT GRADE CALCULATOR =====")
    name = input("Enter student name: ").strip()

    marks = []
    subjects = ["Python", "Mathematics", "English"]

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter {subject} mark (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Please enter a mark between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    average = total / len(marks)
    grade = calculate_grade(average)
    result = "PASS" if all(mark >= 35 for mark in marks) else "FAIL"

    print("\n----- RESULT -----")
    print(f"Student Name : {name}")
    for subject, mark in zip(subjects, marks):
        print(f"{subject:<14}: {mark:g}")
    print(f"Total        : {total:g}/300")
    print(f"Average      : {average:.2f}%")
    print(f"Grade        : {grade}")
    print(f"Result       : {result}")
    print("------------------")


if __name__ == "__main__":
    main()
