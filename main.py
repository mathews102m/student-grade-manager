from pathlib import Path
from unicodedata import name

from student_manager import StudentManager, grading, reports, storage, validators  # type: ignore

DATA_FILE = Path(__file__).parent / "data" / "students.json"


def load_data(manager):
    students = storage.load_students_from_file(DATA_FILE)
    manager.students = students


def save_data(manager):
    storage.save_students_to_file(
        manager.get_all_students(),
        DATA_FILE
    )


def display_menu():
    print("\n===== Student Grade Manager =====")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Update Student")
    print("4. View All Students")
    print("5. Search Student")
    print("6. Add Student Grade")
    print("7. View Student Grades")
    print("8. View Student Result")
    print("9. Generate Class Report")
    print("0. Exit")


def add_student(manager):
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    if not validators.validate_student_data(name, student_id):
        print("Invalid student name or ID.")
        return

    if not manager.add_student(name, student_id):
        print("Student ID already exists.")
        return

    save_data(manager)
    print("Student added successfully.")


def remove_student(manager):
    student_id = input("Enter student ID: ").strip()

    if manager.remove_student(student_id):
        save_data(manager)
        print("Student removed successfully.")
    else:
        print("Student not found.")


def update_student(manager):
    student_id = input("Enter student ID: ").strip()
    student = manager.get_student(student_id)

    if student is None:
        print("Student not found.")
        return

    name = input("Enter new name: ").strip()

    if not validators.validate_student_name(name):
        print("Invalid name.")
        return

    manager.update_student(student_id, name)
    save_data(manager)
    print("Student updated successfully.")


def view_all_students(manager):
    students = manager.get_all_students()

    if not students:
        print("No students found.")
        return

    print("\n===== Students =====")

    for student in students:
        print(
            f"Name: {student['name']} | "
            f"ID: {student['student_id']}"
        )


def search_student(manager):
    student_id = input("Enter student ID: ").strip()
    student = manager.get_student(student_id)

    if student is None:
        print("Student not found.")
        return

    print("\n===== Student Information =====")
    print(f"Name: {student['name']}")
    print(f"ID: {student['student_id']}")

    if not student["grades"]:
        print("No grades available.")
        return

    print("\nGrades:")

    for subject in student["grades"]:
        print(
            f"{subject['subject_name']}: "
            f"{subject['grade']}/{subject['max_grade']}"
        )


def add_student_grade(manager):
    student_id = input("Enter student ID: ").strip()
    student = manager.get_student(student_id)

    if student is None:
        print("Student not found.")
        return

    subject_name = input("Enter subject name: ").strip()

    if not validators.validate_subject_name(subject_name):
        print("Invalid subject name.")
        return

    try:
        grade = float(input("Enter obtained marks: "))
        max_grade = float(input("Enter maximum marks: "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    if not validators.validate_grade(grade, max_grade):
        print("Invalid grade values.")
        return

    if any(
        subject["subject_name"].casefold() == subject_name.casefold()
        for subject in student["grades"]
    ):
        print("This subject already exists for this student.")
        return

    if manager.add_grade(student_id, subject_name, grade, max_grade):
        save_data(manager)
        print("Grade added successfully.")
    else:
        print("Could not add grade.")

def view_student_grades(manager):
    student_id = input("Enter student ID: ").strip()
    student = manager.get_student(student_id)

    if student is None:
        print("Student not found.")
        return

    if not student["grades"]:
        print("This student has no grades.")
        return

    print(f"\n===== Grades of {student['name']} =====")

    for subject in student["grades"]:
        percentage = grading.calculate_percentage(
            subject["grade"],
            subject["max_grade"]
        )

        print(
            f"{subject['subject_name']}: "
            f"{subject['grade']}/{subject['max_grade']} "
            f"({percentage:.2f}%)"
        )


def view_student_result(manager):
    student_id = input("Enter student ID: ").strip()
    student = manager.get_student(student_id)

    if student is None:
        print("Student not found.")
        return

    average, classification, passing = grading.calculate_final_grade(
        student["grades"]
    )

    if classification is None:
        print("This student has no grades yet.")
        return

    print(f"\nStudent: {student['name']}")
    print(f"Average: {average:.2f}%")
    print(f"Classification: {classification}")
    print(f"Status: {'Passing' if passing else 'Failing'}")


def generate_report(manager):
    students = manager.get_all_students()
    report = reports.generate_class_report(students)

    print("\n===== Class Report =====")
    print(f"Total students: {report['total_students']}")
    print(f"Class average: {report['class_average']:.2f}%")

    top_student = report["top_student"]
    lowest_student = report["lowest_student"]

    if top_student:
        average = grading.calculate_final_grade(
            top_student["grades"]
        )[0]

        print(
            f"Top student: {top_student['name']} "
            f"({average:.2f}%)"
        )
    else:
        print("Top student: No available results")

    if lowest_student:
        average = grading.calculate_final_grade(
            lowest_student["grades"]
        )[0]

        print(
            f"Lowest student: {lowest_student['name']} "
            f"({average:.2f}%)"
        )
    else:
        print("Lowest student: No available results")

    print(f"Passing students: {len(report['passing_students'])}")
    print(f"Failing students: {len(report['failing_students'])}")
    print(
        f"Students without grades: "
        f"{len(report['students_without_grades'])}"
    )


def main():
    manager = StudentManager()

    try:
        load_data(manager)
    except (ValueError, OSError) as error:
        print(f"Could not load student data: {error}")
        return

    actions = {
        "1": add_student,
        "2": remove_student,
        "3": update_student,
        "4": view_all_students,
        "5": search_student,
        "6": add_student_grade,
        "7": view_student_grades,
        "8": view_student_result,
        "9": generate_report
    }

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Exiting Student Grade Manager. Goodbye!")
            break

        action = actions.get(choice)

        if action is None:
            print("Invalid choice. Please try again.")
            continue

        try:
            action(manager)
        except (OSError, ValueError) as error:
            print(f"An error occurred: {error}")

if __name__ == "__main__":
    main()