class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        for existing in self.students:
            if existing.student_id == student.student_id:
                print("Student ID already exists.")
                return

        self.students.append(student)
        print("Student added successfully.")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\n--- Student List ---")
        for student in self.students:
            student.display()

    def search_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                print("\nStudent found:")
                student.display()
                return

        print("Student not found.")

    def delete_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print("Student deleted successfully.")
                return

        print("Student not found.")
