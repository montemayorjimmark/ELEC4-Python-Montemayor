# Name: Jim Mark Montemayor
# Section: IV-BSIT C
# Activity: P7 - Student Management System with Classes


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if not isinstance(grade, (int, float)) or not 0 <= grade <= 100:
            raise ValueError("Grade must be a number from 0 to 100.")
        self.__grade = grade

    def update_info(self, name, grade):
        self.set_grade(grade)
        self.name = name

    def display_info(self):
        print(f"{self.student_id} | {self.name} | Grade: {self.get_grade():.2f}")


class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display_info(self):
        print(f"Subject: {self.code} - {self.title}")


class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"\nSection: {self.name}")
        self.subject.display_info()
        print("ID | Student | Grade")
        for student in self.students:
            student.display_info()


def main():
    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT C", subject)

    first = Student("S001", "Maria Santos", 87)
    second = Student("S002", "Juan Cruz", 90)
    third = Student("S003", "Alex Reyes", 89)
    for student in (first, second, third):
        section.add_student(student)

    old_grade = first.get_grade()
    first.update_info(first.name, 95)
    print(f"Updated {first.name}'s grade from {old_grade} to {first.get_grade()}.")

    try:
        first.set_grade(110)
    except ValueError as error:
        print(f"Rejected grade 110: {error}")

    section.display_students()


if __name__ == "__main__":
    main()
