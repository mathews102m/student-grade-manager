from student_manager.students import StudentManager
from student_manager import grading, reports, storage


def test_complete_student_workflow(tmp_path):
    """Test adding students, grades, generating reports, and saving data."""

    manager = StudentManager()

    # Add students
    assert manager.add_student("Ali", "S001") is True
    assert manager.add_student("Sara", "S002") is True

    # Add grades
    assert manager.add_grade("S001", "Math", 90, 100) is True
    assert manager.add_grade("S001", "English", 80, 100) is True
    assert manager.add_grade("S002", "Math", 50, 100) is True

    students = manager.get_all_students()

    # Check student data
    assert len(students) == 2
    assert manager.get_student("S001")["name"] == "Ali"

    # Check grading calculations
    average, classification, passing = grading.calculate_final_grade(
        manager.get_student("S001")["grades"]
    )

    assert average == 85
    assert classification == "B"
    assert passing is True

    # Generate class report
    report = reports.generate_class_report(students)

    assert report["total_students"] == 2
    assert report["class_average"] == 67.5
    assert report["top_student"]["student_id"] == "S001"
    assert report["lowest_student"]["student_id"] == "S002"

    assert len(report["passing_students"]) == 1
    assert len(report["failing_students"]) == 1

    # Save students
    file_path = tmp_path / "data" / "students.json"

    storage.save_students_to_file(students, file_path)

    assert file_path.exists()

    # Load students
    loaded_students = storage.load_students_from_file(file_path)

    assert loaded_students == students


def test_student_removal_workflow():
    manager = StudentManager()

    manager.add_student("Ali", "S001")

    assert manager.remove_student("S001") is True
    assert manager.get_student("S001") is None

    assert manager.remove_student("S001") is False


def test_student_update_workflow():
    manager = StudentManager()

    manager.add_student("Ali", "S001")

    assert manager.update_student("S001", "Ahmed") is True
    assert manager.get_student("S001")["name"] == "Ahmed"

    assert manager.update_student("S999", "Unknown") is False


def test_empty_class_report():
    report = reports.generate_class_report([])

    assert report["total_students"] == 0
    assert report["class_average"] == 0
    assert report["top_student"] is None
    assert report["lowest_student"] is None
    assert report["passing_students"] == []
    assert report["failing_students"] == []
    assert report["students_without_grades"] == []