import json
import os

DATA_FILE = "students.json"


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


class StudentManager:
    def __init__(self, filename=DATA_FILE):
        self.filename = filename
        self.students = {}
        self.load()

    def load(self):
        """Load student records from a JSON file."""
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)
                for s in data:
                    self.students[s["id"]] = Student(
                        s["id"], s["name"], s["grade"]
                    )

    def save(self):
        """Save student records to a JSON file."""
        data = [s.to_dict() for s in self.students.values()]
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    def add_student(self, student_id, name, grade):
        if student_id in self.students:
            print("❌ Error: Student ID must be unique.")
            return
        self.students[student_id] = Student(student_id, name, grade)
        self.save()
        print("✅ Student added successfully.")

    def update_student(self, student_id, name=None, grade=None):
        if student_id not in self.students:
            print("❌ Student not found.")
            return
        if name:
            self.students[student_id].name = name
        if grade:
            self.students[student_id].grade = grade
        self.save()
        print("✅ Student updated successfully.")

    def delete_student(self, student_id):
        if student_id not in self.students:
            print("❌ Student not found.")
            return
        del self.students[student_id]
        self.save()
        print("🗑️ Student deleted successfully.")

    def list_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\n=== Student Records ===")
        print(f"{'ID':<10} {'Name':<20} {'Grade':<10}")
        print("-" * 40)
        for s in self.students.values():
            print(f"{s.student_id:<10} {s.name:<20} {s.grade:<10}")
        print("-" * 40)


def main():
    manager = StudentManager()

    while True:
        print("\n=== Student Management System ===")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("ID: ")
            name = input("Name: ")
            grade = input("Grade: ")
            manager.add_student(sid, name, grade)

        elif choice == "2":
            sid = input("Enter ID to update: ")
            name = input("New Name (leave blank to skip): ")
            grade = input("New Grade (leave blank to skip): ")
            manager.update_student(sid, name or None, grade or None)

        elif choice == "3":
            sid = input("Enter ID to delete: ")
            manager.delete_student(sid)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
