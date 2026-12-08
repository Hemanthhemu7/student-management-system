
import json
import os

students = []

# Load students
def load_students():
    global students

    if os.path.exists("students.json"):
        try:
            with open("students.json", "r") as file:
                students = json.load(file)
        except json.JSONDecodeError:
            students = []

# Save students
def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

# Add student
def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    marks = get_marks()
    students.append({"name": name, "marks": marks})
    save_students()
    print("Student added successfully!")

# Validate marks
def get_marks():
    while True:
        try:
            marks = int(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100!")
        except ValueError:
            print("Enter numbers only!")

# View students
def view_students():
    if not students:
        print("No students available!")
        return

    print("\n--- Student Records ---")
    for index, student in enumerate(students, start=1):
        print("\nStudent:", index)
        print("Name:", student["name"])
        print("Marks:", student["marks"])

# Search student
def search_student():
    name = input("Enter student name: ").strip().lower()

    for student in students:
        if student["name"].lower() == name:
            print("Student Found!")
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            return

    print("Student not found!")

# Update student
def update_student():
    name = input("Enter student name: ").strip().lower()

    for student in students:
        if student["name"].lower() == name:
            print("Old Marks:", student["marks"])
            student["marks"] = get_marks()
            save_students()
            print("Marks updated successfully!")
            return

    print("Student not found!")

# Delete student
def delete_student():
    name = input("Enter student name: ").strip().lower()

    for student in students:
        if student["name"].lower() == name:
            confirm = input("Delete this student? (yes/no): ").lower()

            if confirm == "yes":
                students.remove(student)
                save_students()
                print("Student deleted successfully!")
            else:
                print("Delete cancelled!")
            return

    print("Student not found!")

# Main menu
load_students()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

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
        print("Invalid choice! Try again.")
