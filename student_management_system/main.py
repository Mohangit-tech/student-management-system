from student import Student
from manager import StudentManager


def show_menu():
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")


def main():
    manager = StudentManager()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            student_id = input("Enter student ID: ").strip()
            name = input("Enter student name: ").strip()
            course = input("Enter course: ").strip()
            manager.add_student(Student(student_id, name, course))

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            student_id = input("Enter student ID to search: ").strip()
            manager.search_student(student_id)

        elif choice == "4":
            student_id = input("Enter student ID to delete: ").strip()
            manager.delete_student(student_id)

        elif choice == "5":
            print("Thank you for using the Student Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
