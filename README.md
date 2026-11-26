# Student Grade Manager

A Python CLI application for managing student records, grades,
academic averages, and performance reports.

## Features

- Add, update, search, and delete students.
- Manage multiple subjects and grades.
- Calculate individual and class averages.
- Classify academic performance.
- Identify passing and failing students.
- Store student data using JSON.
- Export reports using CSV (planned).
- Automated unit tests.

## Requirements

- Python 3.11+
- No external dependencies.

## Installation

git clone <your-repository-url>
cd student-grade-manager
python3 -m venv .venv
source .venv/bin/activate
## Run

python main.py
## Run tests

python -m unittest discover -s tests -v
## Project structure

- main.py: CLI entry point.
- src/student_manager/students.py: Student management.
- src/student_manager/grading.py: Grade calculations.
- src/student_manager/storage.py: JSON storage.
- src/student_manager/reports.py: Academic reports.
- src/student_manager/validators.py: Input validation.
- tests/: Automated tests.

## License

MIT License. See LICENSE.
