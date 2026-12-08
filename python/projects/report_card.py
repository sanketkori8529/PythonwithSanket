
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def get_number(prompt, minimum, maximum=None):
    while True:
        try:
            value = float(input(prompt))

            if value < minimum:
                print(f"Value must be at least {minimum}.")
            elif maximum is not None and value > maximum:
                print(f"Value cannot exceed {maximum}.")
            else:
                return value

        except ValueError:
            print("Invalid input! Enter a valid number.")


def add_student(students):

    print("\n========== ADD STUDENT RECORD ==========")

    roll_no = input("Enter Roll Number: ").strip()

    if not roll_no:
        print("Roll number cannot be empty.")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            print("This roll number already exists!")
            return

    name = input("Enter Student Name: ").strip()
    father_name = input("Enter Father's Name: ").strip()
    class_name = input("Enter Class / Year: ").strip()
    section = input("Enter Section: ").strip()
    dob = input("Enter Date of Birth (DD-MM-YYYY): ").strip()
    contact = input("Enter Contact Number: ").strip()
    session = input("Enter Academic Session: ").strip()

    if not all([name, father_name, class_name,
                section, dob, contact, session]):
        print("All student details are required.")
        return

    print("\n========== SUBJECT DETAILS ==========")

    number_of_subjects = int(
        get_number("Enter Number of Subjects: ", 1, 50)
    )

    subjects = []
    total_marks = 0
    obtained_marks = 0
    subject_results = []

    for i in range(number_of_subjects):

        print(f"\n--- Subject {i + 1} ---")

        while True:
            subject_name = input("Enter Subject Name: ").strip()

            if not subject_name:
                print("Subject name cannot be empty.")
            elif subject_name.lower() in [s.lower() for s in subjects]:
                print("Subject already exists!")
            else:
                break

        subjects.append(subject_name)

        maximum_marks = get_number(
            "Enter Maximum Marks: ", 1
        )

        marks = get_number(
            f"Enter Marks Obtained (0-{maximum_marks}): ",
            0,
            maximum_marks
        )

        total_marks += maximum_marks
        obtained_marks += marks

        percentage = (marks / maximum_marks) * 100

        status = "PASS" if percentage >= 33 else "FAIL"

        subject_results.append({
            "name": subject_name,
            "maximum": maximum_marks,
            "obtained": marks,
            "percentage": percentage,
            "grade": calculate_grade(percentage),
            "status": status
        })

    overall_percentage = (
        obtained_marks / total_marks
    ) * 100

    overall_grade = calculate_grade(overall_percentage)

    overall_result = (
        "PASS"
        if all(s["status"] == "PASS" for s in subject_results)
        else "FAIL"
    )

    student_record = {
        "roll_no": roll_no,
        "name": name,
        "father_name": father_name,
        "class": class_name,
        "section": section,
        "dob": dob,
        "contact": contact,
        "session": session,
        "subjects": subject_results,
        "total": total_marks,
        "obtained": obtained_marks,
        "percentage": overall_percentage,
        "grade": overall_grade,
        "result": overall_result
    }

    students.append(student_record)

    print(f"\nReport card generated successfully for {name}!")


def display_report(student):

    print("\n")
    print("=" * 65)
    print("                 STUDENT REPORT CARD")
    print("=" * 65)

    print(f"Student Name       : {student['name']}")
    print(f"Roll Number        : {student['roll_no']}")
    print(f"Father's Name      : {student['father_name']}")
    print(f"Class / Year       : {student['class']}")
    print(f"Section            : {student['section']}")
    print(f"Date of Birth      : {student['dob']}")
    print(f"Contact Number     : {student['contact']}")
    print(f"Academic Session   : {student['session']}")

    print("-" * 65)
    print(f"{'SUBJECT':<22}{'MAX':>9}{'OBTAINED':>12}{'GRADE':>10}{'RESULT':>12}")
    print("-" * 65)

    for subject in student["subjects"]:

        print(
            f"{subject['name']:<22}"
            f"{subject['maximum']:>9.2f}"
            f"{subject['obtained']:>12.2f}"
            f"{subject['grade']:>10}"
            f"{subject['status']:>12}"
        )

    print("-" * 65)

    print(f"Total Maximum Marks : {student['total']:.2f}")
    print(f"Total Obtained      : {student['obtained']:.2f}")
    print(f"Percentage          : {student['percentage']:.2f}%")
    print(f"Overall Grade       : {student['grade']}")
    print(f"Overall Result      : {student['result']}")

    print("=" * 65)
    print("              END OF REPORT CARD")
    print("=" * 65)


def display_all_reports(students):

    if not students:
        print("\nNo student records found.")
        return

    for student in students:
        display_report(student)


def search_student(students):

    roll_no = input("\nEnter Roll Number to Search: ").strip()

    for student in students:

        if student["roll_no"] == roll_no:
            display_report(student)
            return

    print("\nStudent record not found!")


def main():

    students = []

    while True:

        print("\n====================================")
        print("      STUDENT REPORT CARD SYSTEM")
        print("====================================")
        print("1. Add Student & Generate Report")
        print("2. Display All Report Cards")
        print("3. Search Student")
        print("4. Exit")
        print("====================================")

        choice = input("Enter Your Choice (1-4): ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_all_reports(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            print("\nThank you for using Student Report Card System!")
            print("Exiting Program...")
            break

        else:
            print("\nInvalid Choice! Please select 1-4.")


if __name__ == "__main__":
    main()
