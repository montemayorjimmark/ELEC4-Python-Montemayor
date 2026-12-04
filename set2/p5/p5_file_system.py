# Name: Jim Mark Montemayor
# Section: IV-BSIT C
# Activity: P5 - Student Information File System

import csv
from pathlib import Path


STUDENTS_FILE = Path(__file__).with_name("students.txt")


def load_students():
    """Load records by student ID. Start empty if the file is missing."""
    students = {}
    try:
        with open(STUDENTS_FILE, "r", encoding="utf-8", newline="") as file:
            for student_id, name, course_section, average in csv.reader(file):
                students[student_id] = (name, course_section, float(average))
    except FileNotFoundError:
        pass
    return students


def save_students(students):
    """Write one student record per line."""
    temporary_file = STUDENTS_FILE.with_suffix(".tmp")
    with open(temporary_file, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        for student_id, details in students.items():
            writer.writerow((student_id, *details))
    temporary_file.replace(STUDENTS_FILE)


def ask_required(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be blank.")


def ask_details():
    name = ask_required("Full name: ")
    course_section = ask_required("Course and section: ")
    while True:
        try:
            average = float(input("General average (0-100): "))
            if not 0 <= average <= 100:
                raise ValueError
        except ValueError:
            print("Enter a number between 0 and 100.")
        else:
            return name, course_section, average


def save_record(students, student_id, details):
    updated_students = students.copy()
    updated_students[student_id] = details
    try:
        save_students(updated_students)
    except OSError as error:
        print(f"Could not save the record: {error}")
        return
    students[student_id] = details
    print(f"Saved record for {student_id} to students.txt.")


def add_student(students):
    student_id = ask_required("New student ID: ").upper()
    if student_id in students:
        print("That student ID already exists.")
        return
    save_record(students, student_id, ask_details())


def print_record(student_id, details):
    name, course_section, average = details
    print(f"{student_id} | {name} | {course_section} | {average:.2f}")


def display_students(students):
    print("\nID | Full name | Course and section | General average")
    for student_id, details in students.items():
        print_record(student_id, details)
    print(f"Total students: {len(students)}")


def find_student(students):
    student_id = ask_required("Student ID: ").upper()
    if student_id not in students:
        print("Student ID not found.")
        return None
    print_record(student_id, students[student_id])
    return student_id


def update_student(students):
    student_id = find_student(students)
    if student_id is not None:
        print("Enter the updated details:")
        save_record(students, student_id, ask_details())


def main():
    try:
        students = load_students()
    except (OSError, ValueError, csv.Error) as error:
        print(f"Could not load students.txt: {error}")
        return

    print(f"Loaded {len(students)} student record(s).")
    while True:
        print("\n1. Add student | 2. Display all | 3. Search by ID")
        print("4. Update student | 5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            find_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1 to 5.")


if __name__ == "__main__":
    main()
