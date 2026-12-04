# Name: Jim Mark Montemayor
# Section: IV-BSIT C
# Activity: P8 - Inheritance and Polymorphism


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"My name is {self.name}. I am {self.age} years old."


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        return f"{super().introduce()} I study {self.course}."


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        return f"{super().introduce()} I teach {self.subject}."


def main():
    people = [
        Student("Maria Santos", 21, "BSIT"),
        Teacher("Alex Reyes", 34, "Python Programming"),
    ]

    print("=== School Introductions ===")
    for person in people:
        print(person.introduce())


if __name__ == "__main__":
    main()


# Student and Teacher inherit the name and age setup from Person.
# Both child classes call super().__init__() and add a detail for their own role.
# Each child overrides introduce() to include that role-specific detail.
# The same call in the loop gives different results based on the object's class.
