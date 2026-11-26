import json
from pathlib import Path


def save_students_to_file(students, filename):
    file_path = Path(filename)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(
            students,
            file,
            indent=4,
            ensure_ascii=False
        )


def load_students_from_file(filename):
    file_path = Path(filename)

    if not file_path.exists():
        return []

    try:
        with file_path.open("r", encoding="utf-8") as file:
            students = json.load(file)

    except json.JSONDecodeError:
        raise ValueError(f"Invalid JSON file: {filename}")

    if not isinstance(students, list):
        raise ValueError("Student data must be a list.")  # noqa: TRY004

    return students