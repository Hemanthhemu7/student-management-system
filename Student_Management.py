"""Student Management System (CLI)

Menu-driven Python application for managing student names and marks
with duplicate prevention, input validation, and JSON persistence.
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "students.json"
students = []


def load_students():
    """Load student records from students.json."""
    global students
    if not DATA_FILE.exists():
        students = []
        return

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        if isinstance(data, list):
            students = [
                item for item in data
                if isinstance(item, dict) and "name" in item and "marks" in item
            ]
        else:
            print("Warning: Invalid data format in students.json. Starting fresh.")
            students = []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read students.json. Starting with an empty list.")
        students = []


def save_students():
    """Save student records to students.json."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
        return True
    except OSError:
        print("Error: Could not save student records.")
        return False


def find_student(name):
    """Return the first student matching name (case-insensitive), or None."""
    target = name.strip().lower()
    for student in students:
        if str(student.get("name", "")).strip().lower() == target:
            return student
    return None


def get_marks():
    """Prompt until valid marks between 0 and 100 are entered."""
    while True:
        try:
            marks = int(input("Enter marks (0-100): ").strip())
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100!")
        except ValueError:
            print("Enter whole numbers only!")


def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return

    if find_student(name) is not None:
        print(f"A student named '{name}' already exists!")
        return

    marks = get_marks()
    students.append({"name": name, "marks": marks})
    if save_students():
        print("Student added successfully!")


def view_students():
    if not students:
        print("No students available!")
        return

    print("\n--- Student Records ---")
    for index, student in enumerate(students, start=1):
        print(f"{index}. Name: {student['name']} | Marks: {student['marks']}")


def search_student():
    query = input("Enter student name to search: ").strip().lower()
    if not query:
        print("Search query cannot be empty!")
        return

    matches = [
        student for student in students
        if query in str(student.get("name", "")).lower()
    ]

    if not matches:
        print("Student not found!")
        return

    print("\n--- Matching Students ---")
    for index, student in enumerate(matches, start=1):
        print(f"{index}. Name: {student['name']} | Marks: {student['marks']}")


def update_student():
    name = input("Enter student name to update: ").strip()
    student = find_student(name)
    if student is None:
        print("Student not found!")
        return

    print(f"Current Marks for {student['name']}: {student['marks']}")
    student["marks"] = get_marks()
    if save_students():
        print("Marks updated successfully!")


def delete_student():
    name = input("Enter student name to delete: ").strip()
    student = find_student(name)
    if student is None:
        print("Student not found!")
        return

    confirm = input(f"Delete '{student['name']}'? (yes/no): ").strip().lower()
    if confirm in ("yes", "y"):
        students.remove(student)
        if save_students():
            print("Student deleted successfully!")
    else:
        print("Delete cancelled!")


def main():
    load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you! Program closed.")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
