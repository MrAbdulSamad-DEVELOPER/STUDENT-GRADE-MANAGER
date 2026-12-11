"""Student grade manager.

Add students, record their marks, and get averages,
letter grades and class rankings.
"""

import math


def letter_grade(average):
    if not isinstance(average, (int, float)) or isinstance(average, bool):
        raise TypeError("Average must be a number.")
    if not math.isfinite(average):
        raise ValueError("Average must be a finite number.")
    if average < 0 or average > 100:
        raise ValueError("Average must be between 0 and 100.")
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def _normalize_name(name):
    if not isinstance(name, str):
        raise TypeError("Student name must be a string.")
    return name.strip()


class GradeManager:
    def __init__(self):
        self.students = {}

    def add_student(self, name):
        if not isinstance(name, str):
            raise TypeError("Student name must be a string.")
        if not name.strip():
            raise ValueError("Student name must not be empty.")
        name = name.strip()
        if name in self.students:
            raise ValueError(f"Student '{name}' already exists.")
        self.students[name] = []

    def add_marks(self, name, mark):
        name = _normalize_name(name)
        if name not in self.students:
            raise ValueError(f"Student '{name}' not found.")
        if not isinstance(mark, (int, float)) or isinstance(mark, bool):
            raise TypeError("Mark must be a number.")
        if not math.isfinite(mark):
            raise ValueError("Mark must be a finite number.")
        if mark < 0 or mark > 100:
            raise ValueError("Mark must be between 0 and 100.")
        self.students[name].append(mark)

    def average(self, name):
        name = _normalize_name(name)
        if name not in self.students:
            raise ValueError(f"Student '{name}' not found.")
        marks = self.students[name]
        if not marks:
            return 0.0
        return sum(marks) / len(marks)

    def grade(self, name):
        name = _normalize_name(name)
        if name not in self.students:
            raise ValueError(f"Student '{name}' not found.")
        return letter_grade(self.average(name))

    def top_student(self):
        if not self.students:
            return None
        return max(self.students, key=lambda name: self.average(name))

    def class_average(self):
        if not self.students:
            return 0.0
        return sum(self.average(name) for name in self.students) / len(self.students)

    def __repr__(self):
        return f"GradeManager({self.students!r})"
