import math
import pytest

from student_manager.students import StudentManager
from student_manager import validators, grading, reports, storage


# ==========================================
# 1. VALIDATOR TESTS
# ==========================================

@pytest.mark.parametrize(
    "student_id, expected",
    [
        ("S001", True),
        ("STUDENT2026", True),
        ("12345", True),
        ("", False),
        ("S 001", False),
        ("S-001", False),
        ("طالب1", False),
        (12345, False),
        (None, False),
    ],
)
def test_validate_student_id(student_id, expected):
    assert validators.validate_student_id(student_id) is expected


@pytest.mark.parametrize(
    "name, expected",
    [
        ("Ali", True),
        ("Ahmed Mohamed", True),
        ("", False),
        ("   ", False),
        (None, False),
        (123, False),
        ("A" * 100, True),
        ("A" * 101, False),
    ],
)
def test_validate_student_name(name, expected):
    assert validators.validate_student_name(name) is expected


@pytest.mark.parametrize(
    "grade, max_grade, expected",
    [
        (80, 100, True),
        (0, 100, True),
        (100, 100, True),
        (50, 100, True),
        (-1, 100, False),
        (101, 100, False),
        (50, 0, False),
        (50, -100, False),
        ("80", 100, False),
        (80, "100", False),
        (None, 100, False),
        (True, 100, False),
        (False, 100, False),
        (float("nan"), 100, False),
        (float("inf"), 100, False),
        (80, float("inf"), False),
    ],
)
def test_validate_grade(grade, max_grade, expected):
    assert validators.validate_grade(grade, max_grade) is expected


@pytest.mark.parametrize(
    "subject_name, expected",
    [
        ("Math", True),
        ("Computer Science", True),
        ("", False),
        ("   ", False),
        (None, False),
        (123, False),
        ("A" * 100, True),
        ("A" * 101, False),
    ],
)
def test_validate_subject_name(subject_name, expected):
    assert validators.validate_subject_name(subject_name) is expected


def test_validate_student_data():
    assert validators.validate_student_data("Ali", "S001") is True
    assert validators.validate_student_data("", "S001") is False
    assert validators.validate_student_data("Ali", "") is False


# ==========================================
# 2. GRADING TESTS
# ==========================================

@pytest.mark.parametrize(
    "marks, total, expected",
    [
        (80, 100, 80),
        (50, 100, 50),
        (100, 100, 100),
        (0, 100, 0),
        (25, 50, 50),
        (0, 0, 0),
        (50, -100, 0),
    ],
)
def test_calculate_percentage(marks, total, expected):
    assert grading.calculate_percentage(marks, total) == expected


def test_average_percentage_empty_list():
    assert grading.calculate_average_percentage([]) == 0


def test_average_percentage_multiple_subjects():
    grades = [
        {"grade": 90, "max_grade": 100},
        {"grade": 80, "max_grade": 100},
    ]

    assert grading.calculate_average_percentage(grades) == 85


def test_average_percentage_equal_subject_weights():
    grades = [
        {"grade": 100, "max_grade": 100},
        {"grade": 50, "max_grade": 100},
    ]

    # Each subject has equal weight.
    assert grading.calculate_average_percentage(grades) == 75


@pytest.mark.parametrize(
    "percentage, expected",
    [
        (100, "A"),
        (90, "A"),
        (89.99, "B"),
        (80, "B"),
        (79.99, "C"),
        (70, "C"),
        (69.99, "D"),
        (60, "D"),
        (59.99, "F"),
        (0, "F"),
    ],
)
def test_classify_grade(percentage, expected):
    assert grading.classify_grade(percentage) == expected


@pytest.mark.parametrize(
    "percentage, expected",
    [
        (100, True),
        (60, True),
        (59.99, False),
        (0, False),
        (-20, False),
    ],
)
def test_is_passing(percentage, expected):
    assert grading.is_passing(percentage) is expected

def test_calculate_final_grade_empty():
    result = grading.calculate_final_grade([])

    assert result == (0, None, False)


def test_calculate_final_grade():
    grades = [
        {"grade": 90, "max_grade": 100},
        {"grade": 80, "max_grade": 100},
    ]

    result = grading.calculate_final_grade(grades)

    assert result == (85, "B", True)


# ==========================================
# 3. STUDENT MANAGER TESTS
# ==========================================

def test_add_student():
    manager = StudentManager()

    assert manager.add_student("Ali", "S001") is True
    assert len(manager.students) == 1


def test_duplicate_student_id():
    manager = StudentManager()

    assert manager.add_student("Ali", "S001") is True
    assert manager.add_student("Ahmed", "S001") is False

    assert len(manager.students) == 1


def test_get_nonexistent_student():
    manager = StudentManager()

    assert manager.get_student("S999") is None


def test_remove_nonexistent_student():
    manager = StudentManager()

    assert manager.remove_student("S999") is False


def test_update_nonexistent_student():
    manager = StudentManager()

    assert manager.update_student("S999", "Ali") is False


def test_add_grade_to_nonexistent_student():
    manager = StudentManager()

    assert manager.add_grade("S999", "Math", 90, 100) is False


def test_get_all_students_returns_separate_list():
    manager = StudentManager()

    manager.add_student("Ali", "S001")

    students = manager.get_all_students()
    students.clear()

    assert len(manager.students) == 1


def test_student_without_grades():
    manager = StudentManager()

    manager.add_student("Ali", "S001")

    student = manager.get_student("S001")

    assert student["grades"] == []


# ==========================================
# 4. STORAGE TESTS
# ==========================================

def test_load_nonexistent_file(tmp_path):
    file_path = tmp_path / "missing.json"

    assert storage.load_students_from_file(file_path) == []


def test_save_creates_parent_directories(tmp_path):
    file_path = tmp_path / "new" / "folder" / "students.json"

    storage.save_students_to_file([], file_path)

    assert file_path.exists()
    assert storage.load_students_from_file(file_path) == []


def test_load_invalid_json(tmp_path):
    file_path = tmp_path / "invalid.json"
    file_path.write_text("{invalid json", encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid JSON"):
        storage.load_students_from_file(file_path)


@pytest.mark.parametrize(
    "content",
    [
        '{"name": "Ali"}',
        '"Ali"',
        "123",
        "null",
        "true",
    ],
)
def test_load_json_that_is_not_a_list(tmp_path, content):
    file_path = tmp_path / "wrong_format.json"
    file_path.write_text(content, encoding="utf-8")

    with pytest.raises(ValueError, match="must be a list"):
        storage.load_students_from_file(file_path)


def test_save_and_load_data(tmp_path):
    students = [
        {
            "name": "Ali",
            "student_id": "S001",
            "grades": [
                {
                    "subject_name": "Math",
                    "grade": 90,
                    "max_grade": 100,
                }
            ],
        }
    ]

    file_path = tmp_path / "students.json"

    storage.save_students_to_file(students, file_path)

    loaded = storage.load_students_from_file(file_path)

    assert loaded == students


# ==========================================
# 5. REPORT TESTS
# ==========================================

def test_reports_without_grades():
    students = [
        {
            "name": "Ali",
            "student_id": "S001",
            "grades": [],
        },
        {
            "name": "Sara",
            "student_id": "S002",
            "grades": [],
        },
    ]

    assert reports.get_class_average(students) == 0
    assert reports.get_top_student(students) is None
    assert reports.get_lowest_student(students) is None
    assert reports.get_passing_students(students) == []
    assert reports.get_failing_students(students) == []


def test_students_without_grades_in_report():
    students = [
        {
            "name": "Ali",
            "student_id": "S001",
            "grades": [],
        }
    ]

    report = reports.generate_class_report(students)

    assert len(report["students_without_grades"]) == 1


def test_get_total_students():
    students = [
        {"name": "Ali", "student_id": "S001", "grades": []},
        {"name": "Sara", "student_id": "S002", "grades": []},
    ]

    assert reports.get_total_students(students) == 2


# ==========================================
# 6. GENERAL EDGE CASES
# ==========================================

def test_grade_at_exact_passing_boundary():
    grades = [{"grade": 60, "max_grade": 100}]

    average, classification, passing = grading.calculate_final_grade(grades)

    assert average == 60
    assert classification == "D"
    assert passing is True


def test_grade_just_below_passing_boundary():
    grades = [{"grade": 59.99, "max_grade": 100}]

    average, classification, passing = grading.calculate_final_grade(grades)

    assert average == 59.99
    assert classification == "F"
    assert passing is False


def test_math_module_is_available():
    assert math.isfinite(100.0)