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
    # Collapse runs of whitespace (extra spaces, tabs) to single spaces,
    # so "Sara  Khan" and "Sara Khan" are the same student.
    return " ".join(name.split())


class GradeManager:
    def __init__(self):
        self.students = {}

    def add_student(self, name):
        name = _normalize_name(name)
        if not name:
            raise ValueError("Student name must not be empty.")
        if self._find_name(name) is not None:
            raise ValueError(f"Student '{name}' already exists.")
        self.students[name] = []

    def remove_student(self, name):
        name = _normalize_name(name)
        found = self._find_name(name)
        if found is None:
            raise ValueError(f"Student '{name}' not found.")
        del self.students[found]

    def rename_student(self, old_name, new_name):
        old_name = _normalize_name(old_name)
        new_name = _normalize_name(new_name)
        if not new_name:
            raise ValueError("Student name must not be empty.")
        found = self._find_name(old_name)
        if found is None:
            raise ValueError(f"Student '{old_name}' not found.")
        existing = self._find_name(new_name)
        if existing is not None and existing != found:
            raise ValueError(f"Student '{new_name}' already exists.")
        # Rebuild so the renamed student keeps their place and marks.
        self.students = {
            (new_name if name == found else name): marks
            for name, marks in self.students.items()
        }

    def _find_name(self, name):
        folded = name.casefold()
        for existing in self.students:
            if existing.casefold() == folded:
                return existing
        return None

    def add_marks(self, name, marks):
        name = _normalize_name(name)
        found = self._find_name(name)
        if found is None:
            raise ValueError(f"Student '{name}' not found.")
        name = found
        if not isinstance(marks, (int, float)) or isinstance(marks, bool):
            raise TypeError("Marks must be a number.")
        if not math.isfinite(marks):
            raise ValueError("Marks must be a finite number.")
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100.")
        self.students[name].append(marks)

    def average(self, name):
        name = _normalize_name(name)
        found = self._find_name(name)
        if found is None:
            raise ValueError(f"Student '{name}' not found.")
        name = found
        marks = self.students[name]
        if not marks:
            return 0.0
        return sum(marks) / len(marks)

    def grade(self, name):
        name = _normalize_name(name)
        found = self._find_name(name)
        if found is None:
            raise ValueError(f"Student '{name}' not found.")
        name = found
        if not self.students[name]:
            return "N/A"
        return letter_grade(self.average(name))

    def ranking(self):
        ranked = sorted(
            self.students.keys(),
            key=lambda name: (
                0 if self.students[name] else 1,
                -self.average(name),
                name.casefold(),
                name,
            ),
        )
        return [(name, round(self.average(name), 2), self.grade(name)) for name in ranked]

    def class_average(self):
        totals = [self.average(name) for name in self.students if self.students[name]]
        if not totals:
            return 0.0
        return round(sum(totals) / len(totals), 2)

    def grade_distribution(self):
        distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0, "N/A": 0}
        for name in self.students:
            distribution[self.grade(name)] += 1
        return distribution

    def top_student(self):
        ranked = [row for row in self.ranking() if self.students[row[0]]]
        if not ranked:
            return None
        return ranked[0]

    def lowest_student(self):
        """Return (name, average, grade) of the lowest average with marks.

        Ties are ordered alphabetically by name, like the ranking, and
        students with no marks yet are ignored. Returns None when
        nobody has marks yet.
        """
        candidates = [name for name in self.students if self.students[name]]
        if not candidates:
            return None
        name = min(
            candidates,
            key=lambda n: (self.average(n), n.casefold(), n),
        )
        return (name, round(self.average(name), 2), self.grade(name))



    def student_count(self):
        return len(self.students)



    def passing_students(self):
        return [name for name in self.students if self.students[name] and self.average(name) >= 60]



    def failing_students(self):
        return [name for name in self.students if self.students[name] and self.average(name) < 60]

    def students_without_marks(self):
        """Return names of students who have no marks recorded yet.

        Useful for following up on missing work before averages and
        rankings are final. Names keep the order students were
        added in, matching passing_students() and failing_students().
        """
        return [name for name in self.students if not self.students[name]]

    def median_average(self):
        """Return the median student average, or None with no marks.

        The median is the middle average once students who have marks
        are sorted by average, so one very high or very low student
        does not skew it the way they skew class_average(). Students
        with no marks yet are excluded.
        """
        averages = sorted(
            self.average(name) for name in self.students if self.students[name]
        )
        if not averages:
            return None
        middle = len(averages) // 2
        if len(averages) % 2:
            return round(averages[middle], 2)
        return round((averages[middle - 1] + averages[middle]) / 2, 2)

    def students_above(self, threshold):
        """Return names averaging at least ``threshold``.

        Useful for honour-roll or scholarship shortlists at any cut-off,
        not just the fixed passing mark. Students with no marks yet are
        excluded even at a threshold of 0, and names keep the order
        students were added in.
        """
        if not isinstance(threshold, (int, float)) or isinstance(threshold, bool):
            raise TypeError("Threshold must be a number.")
        if not math.isfinite(threshold):
            raise ValueError("Threshold must be a finite number.")
        if threshold < 0 or threshold > 100:
            raise ValueError("Threshold must be between 0 and 100.")
        return [
            name
            for name in self.students
            if self.students[name] and self.average(name) >= threshold
        ]


    def students_below(self, threshold):
        """Return names averaging below ``threshold``.

        Useful for extra-help or intervention shortlists at any cut-off,
        not just the fixed passing mark. Students with no marks yet are
        excluded, and names keep the order students were added in.
        """
        if not isinstance(threshold, (int, float)) or isinstance(threshold, bool):
            raise TypeError("Threshold must be a number.")
        if not math.isfinite(threshold):
            raise ValueError("Threshold must be a finite number.")
        if threshold < 0 or threshold > 100:
            raise ValueError("Threshold must be between 0 and 100.")
        return [
            name
            for name in self.students
            if self.students[name] and self.average(name) < threshold
        ]

    def students_between(self, low, high):
        """Return names averaging between ``low`` and ``high`` inclusive.

        Useful for borderline shortlists, such as students close to
        passing who need a small push. Students with no marks yet
        are excluded, and names keep the order students were
        added in.
        """
        for bound in (low, high):
            if not isinstance(bound, (int, float)) or isinstance(bound, bool):
                raise TypeError("Bounds must be numbers.")
            if not math.isfinite(bound):
                raise ValueError("Bounds must be finite numbers.")
            if bound < 0 or bound > 100:
                raise ValueError("Bounds must be between 0 and 100.")
        if low > high:
            raise ValueError("Low bound must not exceed high bound.")
        return [
            name
            for name in self.students
            if self.students[name] and low <= self.average(name) <= high
        ]


    def students_with_grade(self, grade):
        """Return names of students whose letter grade is ``grade``.

        Useful for grouping the class by outcome (for example,
        everyone on an A for certificates, or everyone on an F
        for extra help) instead of only counting them with
        grade_distribution(). The grade must be one of
        "A", "B", "C", "D", "F" or "N/A" (no marks yet);
        matching ignores surrounding whitespace and case.
        Names keep the order students were added in.
        """
        if not isinstance(grade, str):
            raise TypeError("Grade must be a string.")
        wanted = grade.strip().upper()
        if wanted not in ("A", "B", "C", "D", "F", "N/A"):
            raise ValueError("Grade must be one of 'A', 'B', 'C', 'D', 'F' or 'N/A'.")
        return [name for name in self.students if self.grade(name) == wanted]


def main():
    gm = GradeManager()
    gm.add_student("Sara")
    gm.add_student("Ali")
    gm.add_marks("Sara", 85)
    gm.add_marks("Sara", 92)
    gm.add_marks("Ali", 78)
    gm.add_marks("Ali", 88)
    print("Class ranking:")
    for rank, (name, avg, grade) in enumerate(gm.ranking(), start=1):
        print(f"{rank}. {name}: {avg} ({grade})")
    print(f"Class average: {gm.class_average()}")


if __name__ == "__main__":
    main()
