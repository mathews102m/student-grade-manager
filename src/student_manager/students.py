class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, name, student_id):
        # Check whether the student ID already exists
        if self.get_student(student_id) is not None:
            return False

        student = {
            "name": name,
            "student_id": student_id,
            "grades": []
        }

        self.students.append(student)
        return True

    def remove_student(self, student_id):
        student = self.get_student(student_id)

        if student is None:
            return False

        self.students.remove(student)
        return True

    def get_student(self, student_id):
        for student in self.students:
            if student["student_id"] == student_id:
                return student

        return None

    def get_all_students(self):
        return self.students.copy()

    def update_student(self, student_id, name=None):
        student = self.get_student(student_id)

        if student is None:
            return False

        if name is not None:
            student["name"] = name

        return True

    def add_grade(self, student_id, subject_name, grade, max_grade):
        student = self.get_student(student_id)

        if student is None:
            return False

        student["grades"].append({
            "subject_name": subject_name,
            "grade": grade,
            "max_grade": max_grade
        })

        return True