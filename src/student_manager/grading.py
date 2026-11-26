

def calculate_percentage(marks_obtained, total_marks):
    if total_marks <= 0:
        return 0

    return (marks_obtained / total_marks) * 100


def calculate_average_percentage(grades):
    if not grades:
        return 0

    percentages = []

    for subject in grades:
        percentage = calculate_percentage(
            subject["grade"],
            subject["max_grade"]
        )
        percentages.append(percentage)

    return sum(percentages) / len(percentages)


def classify_grade(average_percentage):
    if average_percentage >= 90:
        return "A"
    elif average_percentage >= 80:
        return "B"
    elif average_percentage >= 70:
        return "C"
    elif average_percentage >= 60:
        return "D"
    else:
        return "F"


def is_passing(average_percentage):
    return average_percentage >= 60


def calculate_final_grade(grades):
    if not grades:
        return 0, None, False

    average_percentage = calculate_average_percentage(grades)
    classification = classify_grade(average_percentage)
    passing_status = is_passing(average_percentage)

    return average_percentage, classification, passing_status