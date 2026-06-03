import json
import os


class Student:
    def __init__(self, name, student_id, grade):
        self.name = name
        self.student_id = student_id
        self.grade = grade

    def to_dict(self):
        return {
            "name": self.name,
            "student_id": self.student_id,
            "grade": self.grade
        }


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_students()

    def load_students(self):
        if os.path.exists("students.json"):
            try:
                with open("students.json", "r") as file:
                    data = json.load(file)
                    self.students = [
                        Student(
                            student["name"],
                            student["student_id"],
                            student["grade"]
                        )
                        for student in data
                    ]
            except:
                self.students = []

    def save_students(self):
        with open("students.json", "w") as file:
            json.dump(
                [student.to_dict() for student in self.students],
                file,
                indent=4
            )

    def add_student(self):
        name = input("Enter Student Name: ")
        student_id = input("Enter Student ID: ")
        grade = input("Enter Grade: ")

        for student in self.students:
            if student.student_id == student_id:
                print("Student ID already exists!")
                return

        new_student = Student(name, student_id, grade)
        self.students.append(new_student)
        self.save_students()

        print("Student added successfully!")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        for student in self.students:
            if student.student_id == student_id:
                student.name = input("Enter New Name: ")
                student.grade = input("Enter New Grade: ")

                self.save_students()
                print("Student updated successfully!")
                return

        print("Student not found!")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                self.save_students()

                print("Student deleted successfully!")
                return

        print("Student not found!")

    def list_students(self):
        if not self.students:
            print("\nNo students found.\n")
            return

        print("\n" + "-" * 50)
        print(f"{'ID':<10}{'Name':<25}{'Grade':<10}")
        print("-" * 50)

        for student in self.students:
            print(
                f"{student.student_id:<10}"
                f"{student.name:<25}"
                f"{student.grade:<10}"
            )

        print("-" * 50)

    def search_student(self):
        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:
                print("\nStudent Found:")
                print(f"Name : {student.name}")
                print(f"ID   : {student.student_id}")
                print(f"Grade: {student.grade}")
                return

        print("Student not found!")

    def count_students(self):
        print(f"Total Students: {len(self.students)}")


def main():
    manager = StudentManager()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Search Student")
        print("6. Count Students")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_student()

        elif choice == "2":
            manager.update_student()

        elif choice == "3":
            manager.delete_student()

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            manager.search_student()

        elif choice == "6":
            manager.count_students()

        elif choice == "7":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()