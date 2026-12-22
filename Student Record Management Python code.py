"""
Student Record Management System
Codomax Internship - Module 02
Functions, Files & Exception Handling

Features:
- Add a student record (Create)
- View all student records (Read)
- Update a student record (Update)
- Delete a student record (Delete)
- Search students by name
- Save records in CSV and JSON files
"""

import csv
import json
import os

CSV_FILE = "students.csv"
JSON_FILE = "students.json"
FIELDS = ["student_id", "name", "age", "course", "marks"]


def load_students():
    """Load student records from the JSON file."""
    if not os.path.exists(JSON_FILE):
        return []

    try:
        with open(JSON_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not read {JSON_FILE}: {error}")
        return []


def save_students(students):
    """Save student records to JSON and CSV files."""
    try:
        with open(JSON_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(students)

    except OSError as error:
        print(f"Could not save the records: {error}")
    finally:
        print("Save operation finished.")


def find_student(students, student_id):
    """Return a student using the student ID, or None if not found."""
    matches = [s for s in students if s["student_id"] == student_id]
    return matches[0] if matches else None


def add_student(students):
    """Add a new student record."""
    try:
        student_id = input("Enter student ID: ").strip()
        if not student_id:
            print("Student ID cannot be empty.")
            return

        if find_student(students, student_id):
            print("A student with this ID already exists.")
            return

        name = input("Enter student name: ").strip()
        age = int(input("Enter age: "))
        course = input("Enter course: ").strip()
        marks = float(input("Enter marks: "))

        student = {
            "student_id": student_id,
            "name": name,
            "age": age,
            "course": course,
            "marks": marks,
        }
        students.append(student)
        save_students(students)
        print("Student record added successfully.")

    except ValueError:
        print("Please enter age as a whole number and marks as a number.")


def view_students(students):
    """Display all students, sorted by marks using a lambda function."""
    if not students:
        print("No student records found.")
        return

    sorted_students = sorted(students, key=lambda s: s["marks"], reverse=True)

    print("\n--- Student Records ---")
    for student in sorted_students:
        print(
            f"ID: {student['student_id']} | "
            f"Name: {student['name']} | "
            f"Age: {student['age']} | "
            f"Course: {student['course']} | "
            f"Marks: {student['marks']}"
        )


def update_student(students):
    """Update the course and marks of an existing student."""
    student_id = input("Enter the student ID to update: ").strip()
    student = find_student(students, student_id)

    if not student:
        print("Student not found.")
        return

    try:
        student["course"] = input("Enter new course: ").strip()
        student["marks"] = float(input("Enter new marks: "))
        save_students(students)
        print("Student record updated successfully.")
    except ValueError:
        print("Please enter marks as a number.")


def delete_student(students):
    """Delete a student record."""
    student_id = input("Enter the student ID to delete: ").strip()
    student = find_student(students, student_id)

    if not student:
        print("Student not found.")
        return

    students.remove(student)
    save_students(students)
    print("Student record deleted successfully.")


def search_students(students):
    """Search students by name using a list comprehension."""
    keyword = input("Enter a name to search: ").strip().lower()
    results = [s for s in students if keyword in s["name"].lower()]

    if not results:
        print("No matching student found.")
        return

    print("\n--- Search Results ---")
    for student in results:
        print(f"{student['student_id']} - {student['name']} - {student['course']}")


def main():
    students = load_students()

    while True:
        print("\n===== Student Record Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice (1-6): "))
        except ValueError:
            print("Please enter a number from 1 to 6.")
            continue

        if choice == 1:
            add_student(students)
        elif choice == 2:
            view_students(students)
        elif choice == 3:
            update_student(students)
        elif choice == 4:
            delete_student(students)
        elif choice == 5:
            search_students(students)
        elif choice == 6:
            print("Thank you! Program closed.")
            break
        else:
            print("Invalid choice. Please select from 1 to 6.")


if __name__ == "__main__":
    main()
