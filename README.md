# STUDENT-GRADE-MANAGER

A small Python tool to manage student marks, averages, letter grades and class rankings.

## Features

- Add students and record marks (0–100)
- Student names must be non-empty strings; surrounding whitespace is trimmed, so " Sara " and "Sara" are the same student, including when recording marks or looking up averages and grades. Names are matched case-insensitively, so "sara" and "Sara" are the same student, and repeated whitespace inside a name is collapsed, so "Sara  Khan" and "Sara Khan" are also the same student.
- Non-finite marks (NaN, infinity) are rejected
- Average marks per student
- Letter grades (A / B / C / D / F) — averages must be finite numbers between 0 and 100; a student with no marks yet gets 'N/A' instead of 'F'
- Class ranking (highest average first; ties are ordered alphabetically by name, so the ranking does not depend on the order students were added; students with no marks yet rank after everyone with marks, including a student who scored 0)
- Class average (students with no marks yet are excluded)
- Remove a student (and their marks) with `remove_student` — the name is matched the same way as everywhere else, ignoring case and extra whitespace; removing an unknown student raises an error
- Grade distribution with `grade_distribution` — counts how many students earned each letter grade (A / B / C / D / F), with students who have no marks yet counted under 'N/A'
- Top student with `top_student` — returns the name, average and letter grade of the highest-ranked student who has marks (ties ordered alphabetically, like the ranking), or `None` when nobody has marks yet
- Lowest student with `lowest_student` — returns the name, average and letter grade of the lowest-ranked student who has marks (ties ordered alphabetically), or `None` when nobody has marks yet
- Rename a student with `rename_student` — marks and place in the list are kept, names are matched ignoring case and extra whitespace, and renaming to an existing or empty name is rejected
- Count students with `student_count` — returns how many students are currently in the manager
- Passing students with `passing_students` — names of students whose average is at least 60 (a D or better); students with no marks yet are excluded
- Failing students with `failing_students` — names of students whose average is below 60; students with no marks yet are excluded
- Students without marks with `students_without_marks` — names of students who have no marks recorded yet, for following up on missing work
- Median average with `median_average` — the middle student average (students with no marks yet excluded, `None` when nobody has marks), so one very high or low student does not skew it like the class average
- Students above a cut-off with `students_above(threshold)` — names of students with marks averaging at least the threshold (for honour-roll or scholarship shortlists); students with no marks yet are excluded and the threshold must be a finite number between 0 and 100
- Students below a cut-off with `students_below(threshold)` — names of students with marks averaging below the threshold (for extra-help or intervention shortlists); students with no marks yet are excluded and the threshold must be a finite number between 0 and 100
- Students in an average range with `students_between(low, high)` — names of students with marks averaging between low and high inclusive (for borderline shortlists); students with no marks yet are excluded and both bounds must be finite numbers between 0 and 100 with low not above high
- Students with a given grade with `students_with_grade(grade)` — names of students whose letter grade is the given grade (A / B / C / D / F, or 'N/A' for no marks yet), for grouping the class by outcome; matching ignores surrounding whitespace and case, and unknown grades are rejected

## Run it

```bash
python grades.py
```

## Run the tests

```bash
python -m unittest test_grades.py -v
```

## Project structure

- `grades.py` — the GradeManager class and a demo
- `test_grades.py` — unit tests (54 tests)
