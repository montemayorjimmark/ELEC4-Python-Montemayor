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
