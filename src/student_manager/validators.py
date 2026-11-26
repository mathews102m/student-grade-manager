import math


def validate_student_id(student_id):
    return (
        isinstance(student_id, str)
        and student_id != ""
        and student_id.isascii()
        and student_id.isalnum()
    )


def validate_student_name(name):
    return (
        isinstance(name, str)
        and name.strip() != ""
        and len(name.strip()) <= 100
    )


def validate_grade(grade, max_grade):
    if isinstance(grade, bool) or isinstance(max_grade, bool):
        return False

    if not isinstance(grade, (int, float)):
        return False

    if not isinstance(max_grade, (int, float)):
        return False

    if not math.isfinite(grade) or not math.isfinite(max_grade):
        return False

    if max_grade <= 0:
        return False

    return 0 <= grade <= max_grade


def validate_subject_name(subject_name):
    return (
        isinstance(subject_name, str)
        and subject_name.strip() != ""
        and len(subject_name.strip()) <= 100
    )


def validate_student_data(name, student_id):
    return (
        validate_student_name(name)
        and validate_student_id(student_id)
    )