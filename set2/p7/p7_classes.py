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
