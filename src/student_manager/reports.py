from . import grading


def get_total_students(students):
    return len(students)


def get_class_average(students):
    percentages = []

    for student in students:
        if not student["grades"]:
            continue

        average_percentage, _, _ = grading.calculate_final_grade(
            student["grades"]
        )

        percentages.append(average_percentage)

    if not percentages:
        return 0

    return sum(percentages) / len(percentages)


def get_top_student(students):
    students_with_grades = [
        student for student in students if student["grades"]
    ]

    if not students_with_grades:
        return None

    return max(
        students_with_grades,
        key=lambda student: grading.calculate_final_grade(
            student["grades"]
        )[0]
    )


def get_lowest_student(students):
    students_with_grades = [
        student for student in students if student["grades"]
    ]

    if not students_with_grades:
        return None

    return min(
        students_with_grades,
        key=lambda student: grading.calculate_final_grade(
            student["grades"]
        )[0]
    )


def get_passing_students(students):
    passing_students = []

    for student in students:
        if not student["grades"]:
            continue

        _, _, passing_status = grading.calculate_final_grade(
            student["grades"]
        )

        if passing_status:
            passing_students.append(student)

    return passing_students


def get_failing_students(students):
    failing_students = []

    for student in students:
        if not student["grades"]:
            continue

        _, _, passing_status = grading.calculate_final_grade(
            student["grades"]
        )

        if not passing_status:
            failing_students.append(student)

    return failing_students


def generate_class_report(students):
    return {
        "total_students": get_total_students(students),
        "class_average": get_class_average(students),
        "top_student": get_top_student(students),
        "lowest_student": get_lowest_student(students),
        "passing_students": get_passing_students(students),
        "failing_students": get_failing_students(students),
        "students_without_grades": [
            student for student in students if not student["grades"]
        ]
    }