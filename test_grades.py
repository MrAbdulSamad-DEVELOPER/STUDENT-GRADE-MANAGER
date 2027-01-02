"""Tests for the student grade manager."""

import unittest

from grades import GradeManager, letter_grade


class TestGradeManager(unittest.TestCase):
    def setUp(self):
        self.gm = GradeManager()
        self.gm.add_student("Sara")
        self.gm.add_student("Ali")

    def test_add_duplicate_student_fails(self):
        with self.assertRaises(ValueError):
            self.gm.add_student("Sara")
    def test_add_student_trims_surrounding_whitespace(self):
        self.gm.add_student("  Zara  ")
        self.assertIn("Zara", self.gm.students)
        with self.assertRaises(ValueError):
            self.gm.add_student("Zara")

    def test_add_student_empty_name_fails(self):
        with self.assertRaises(ValueError):
            self.gm.add_student("")
        with self.assertRaises(ValueError):
            self.gm.add_student("   ")
        self.assertNotIn("", self.gm.students)

    def test_add_student_non_string_name_fails(self):
        with self.assertRaises(TypeError):
            self.gm.add_student(123)
        with self.assertRaises(TypeError):
            self.gm.add_student(None)
        self.assertNotIn(123, self.gm.students)

    def test_add_marks_unknown_student_fails(self):
        with self.assertRaises(ValueError):
            self.gm.add_marks("Zara", 90)

    def test_marks_out_of_range_fails(self):
        with self.assertRaises(ValueError):
            self.gm.add_marks("Sara", 150)

    def test_nan_marks_fails(self):
        with self.assertRaises(ValueError):
            self.gm.add_marks("Sara", float("nan"))
        self.assertEqual(self.gm.students["Sara"], [])

    def test_infinity_marks_fails(self):
        with self.assertRaises(ValueError):
            self.gm.add_marks("Sara", float("inf"))
        self.assertEqual(self.gm.students["Sara"], [])

    def test_average(self):
        self.gm.add_marks("Sara", 80)
        self.gm.add_marks("Sara", 90)
        self.assertEqual(self.gm.average("Sara"), 85.0)

    def test_average_no_marks_is_zero(self):
        self.assertEqual(self.gm.average("Sara"), 0.0)

    def test_grade_no_marks_is_not_applicable(self):
        self.assertEqual(self.gm.grade("Sara"), "N/A")

    def test_ranking_shows_na_for_student_without_marks(self):
        self.gm.add_marks("Ali", 80)
        ranking = self.gm.ranking()
        self.assertEqual(ranking[0][0], "Ali")
        self.assertEqual(ranking[1], ("Sara", 0.0, "N/A"))

    def test_letter_grade(self):
        self.gm.add_marks("Sara", 95)
        self.gm.add_marks("Ali", 65)
        self.assertEqual(self.gm.grade("Sara"), "A")
        self.assertEqual(self.gm.grade("Ali"), "D")

    def test_ranking_order(self):
        self.gm.add_marks("Sara", 90)
        self.gm.add_marks("Ali", 70)
        ranking = self.gm.ranking()
        self.assertEqual(ranking[0][0], "Sara")
        self.assertEqual(ranking[1][0], "Ali")

    def test_letter_grade_invalid_input_fails(self):
        with self.assertRaises(TypeError):
            letter_grade("abc")
        with self.assertRaises(TypeError):
            letter_grade(None)
        with self.assertRaises(ValueError):
            letter_grade(float("nan"))
        with self.assertRaises(ValueError):
            letter_grade(float("inf"))
        with self.assertRaises(ValueError):
            letter_grade(150)
        with self.assertRaises(ValueError):
            letter_grade(-5)

    def test_class_average(self):
        self.gm.add_marks("Sara", 80)
        self.gm.add_marks("Ali", 60)
        self.assertEqual(self.gm.class_average(), 70.0)

    def test_class_average_ignores_students_without_marks(self):
        self.gm.add_marks("Sara", 100)
        self.assertEqual(self.gm.class_average(), 100.0)

    def test_class_average_no_marks_at_all_is_zero(self):
        self.assertEqual(self.gm.class_average(), 0.0)

    def test_ranking_ties_are_ordered_alphabetically(self):
        self.gm.add_student("Zara")
        for name in ("Zara", "Sara", "Ali"):
            self.gm.add_marks(name, 80)
        self.assertEqual(
            [name for name, avg, grade in self.gm.ranking()],
            ["Ali", "Sara", "Zara"],
        )

    def test_lookups_trim_surrounding_whitespace(self):
        self.gm.add_marks(" Sara ", 80)
        self.gm.add_marks("Sara", 90)
        self.assertEqual(self.gm.average("Sara "), 85.0)
        self.assertEqual(self.gm.grade(" Sara"), "B")
        with self.assertRaises(ValueError):
            self.gm.add_marks(" Zara ", 90)


    def test_add_student_duplicate_with_different_case_fails(self):
        with self.assertRaises(ValueError):
            self.gm.add_student("sara")
        with self.assertRaises(ValueError):
            self.gm.add_student(" ALI ")
        self.assertEqual(sorted(self.gm.students), ["Ali", "Sara"])

    def test_lookups_ignore_name_case(self):
        self.gm.add_marks("sara", 80)
        self.gm.add_marks("SARA", 90)
        self.assertEqual(self.gm.average("SaRa"), 85.0)
        self.assertEqual(self.gm.grade("sara"), "B")

    def test_names_collapse_repeated_whitespace(self):
        self.gm.add_student("Zara  Khan")
        self.assertIn("Zara Khan", self.gm.students)
        with self.assertRaises(ValueError):
            self.gm.add_student("Zara Khan")
        self.assertEqual(sorted(self.gm.students), ["Ali", "Sara", "Zara Khan"])

    def test_lookups_collapse_repeated_whitespace(self):
        self.gm.add_student("Zara Khan")
        self.gm.add_marks("Zara   Khan", 80)
        self.gm.add_marks("Zara\tKhan", 90)
        self.assertEqual(self.gm.average("Zara  Khan"), 85.0)
        self.assertEqual(self.gm.grade(" Zara\t Khan "), "B")

    def test_ranking_puts_students_without_marks_last(self):
        self.gm.add_student("Aaron")
        self.gm.add_marks("Sara", 0)
        self.gm.add_marks("Ali", 50)
        self.assertEqual(
            [name for name, avg, grade in self.gm.ranking()],
            ["Ali", "Sara", "Aaron"],
        )

    def test_ranking_orders_students_without_marks_alphabetically(self):
        self.gm.add_student("Zara")
        self.gm.add_student("Aaron")
        self.gm.add_marks("Ali", 10)
        self.assertEqual(
            [name for name, avg, grade in self.gm.ranking()],
            ["Ali", "Aaron", "Sara", "Zara"],
        )

    def test_remove_student_removes_them_and_their_marks(self):
        self.gm.add_marks("Sara", 90)
        self.gm.remove_student("Sara")
        self.assertNotIn("Sara", self.gm.students)
        self.assertEqual([name for name, avg, grade in self.gm.ranking()], ["Ali"])
        with self.assertRaises(ValueError):
            self.gm.average("Sara")

    def test_remove_student_ignores_case_and_whitespace(self):
        self.gm.remove_student("  sara ")
        self.assertEqual(sorted(self.gm.students), ["Ali"])
        with self.assertRaises(ValueError):
            self.gm.remove_student("Zara")
        self.assertEqual(sorted(self.gm.students), ["Ali"])

    def test_rename_student_keeps_marks_and_place(self):
        self.gm.add_marks("Sara", 90)
        self.gm.rename_student("  sara ", "Sara  Khan")
        self.assertEqual(list(self.gm.students), ["Sara Khan", "Ali"])
        self.assertEqual(self.gm.average("sara khan"), 90.0)
        with self.assertRaises(ValueError):
            self.gm.average("Sara")

    def test_rename_student_rejects_unknown_duplicate_and_empty_names(self):
        with self.assertRaises(ValueError):
            self.gm.rename_student("Zara", "Zara Khan")
        with self.assertRaises(ValueError):
            self.gm.rename_student("Sara", " ali ")
        with self.assertRaises(ValueError):
            self.gm.rename_student("Sara", "   ")
        self.assertEqual(sorted(self.gm.students), ["Ali", "Sara"])

    def test_grade_distribution_counts_each_letter_grade(self):
        self.gm.add_marks("Sara", 95)
        self.gm.add_marks("Ali", 85)
        self.gm.add_student("Zara")
        self.gm.add_marks("Zara", 40)
        self.gm.add_student("Omar")
        self.assertEqual(
            self.gm.grade_distribution(),
            {"A": 1, "B": 1, "C": 0, "D": 0, "F": 1, "N/A": 1},
        )

    def test_grade_distribution_empty_class_is_all_zero(self):
        empty = GradeManager()
        self.assertEqual(
            empty.grade_distribution(),
            {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0, "N/A": 0},
        )

    def test_top_student_returns_highest_average(self):
        self.gm.add_marks("Sara", 95)
        self.gm.add_marks("Ali", 85)
        self.gm.add_student("Zara")
        self.gm.add_marks("Zara", 95)
        self.assertEqual(self.gm.top_student(), ("Sara", 95.0, "A"))

    def test_top_student_is_none_without_any_marks(self):
        self.assertIsNone(self.gm.top_student())
        self.assertIsNone(GradeManager().top_student())

    def test_lowest_student_returns_lowest_average(self):
        self.gm.add_marks("Sara", 95)
        self.gm.add_marks("Ali", 85)
        self.gm.add_student("Zara")
        self.gm.add_student("Omar")
        self.assertEqual(self.gm.lowest_student(), ("Ali", 85.0, "B"))

    def test_lowest_student_ties_alphabetically_and_none_without_marks(self):
        self.assertIsNone(self.gm.lowest_student())
        self.assertIsNone(GradeManager().lowest_student())
        self.gm.add_marks("Sara", 70)
        self.gm.add_marks("Ali", 70)
        self.assertEqual(self.gm.lowest_student(), ("Ali", 70.0, "C"))



    def test_student_count_counts_students(self):
        self.assertEqual(self.gm.student_count(), 2)
        self.gm.add_student("Zara")
        self.assertEqual(self.gm.student_count(), 3)

    def test_student_count_empty_and_after_removal(self):
        self.assertEqual(GradeManager().student_count(), 0)
        self.gm.remove_student("Ali")
        self.assertEqual(self.gm.student_count(), 1)



    def test_passing_students_lists_passing_only(self):
        self.gm.add_marks("Sara", 90)
        self.gm.add_marks("Ali", 50)
        self.gm.add_student("Zara")
        self.assertEqual(self.gm.passing_students(), ["Sara"])

    def test_passing_students_boundary_is_sixty(self):
        self.gm.add_marks("Sara", 60)
        self.gm.add_marks("Ali", 59)
        self.assertEqual(self.gm.passing_students(), ["Sara"])



    def test_failing_students_lists_failing_only(self):
        self.gm.add_marks("Sara", 90)
        self.gm.add_marks("Ali", 50)
        self.gm.add_student("Zara")
        self.assertEqual(self.gm.failing_students(), ["Ali"])

    def test_failing_students_boundary_is_below_sixty(self):
        self.gm.add_marks("Sara", 60)
        self.gm.add_marks("Ali", 59)
        self.assertEqual(self.gm.failing_students(), ["Ali"])

    def test_students_without_marks_lists_only_unmarked(self):
        self.gm.add_marks("Sara", 90)
        self.gm.add_student("Zara")
        self.assertEqual(self.gm.students_without_marks(), ["Ali", "Zara"])

    def test_students_without_marks_empty_when_all_marked_or_no_students(self):
        self.assertEqual(GradeManager().students_without_marks(), [])
        self.gm.add_marks("Sara", 90)
        self.gm.add_marks("Ali", 50)
        self.assertEqual(self.gm.students_without_marks(), [])

    def test_median_average_odd_count_ignores_unmarked(self):
        self.gm.add_marks("Sara", 90)
        self.gm.add_marks("Ali", 50)
        self.gm.add_student("Zara")
        self.gm.add_marks("Zara", 70)
        self.gm.add_student("Noor")
        self.assertEqual(self.gm.median_average(), 70.0)

    def test_median_average_even_count_and_none_without_marks(self):
        self.assertIsNone(self.gm.median_average())
        self.assertIsNone(GradeManager().median_average())
        self.gm.add_marks("Sara", 90)
        self.gm.add_marks("Ali", 50)
        self.assertEqual(self.gm.median_average(), 70.0)

    def test_students_above_lists_at_or_above_threshold(self):
        self.gm.add_marks("Sara", 90)
        self.gm.add_marks("Ali", 70)
        self.gm.add_student("Zara")
        self.assertEqual(self.gm.students_above(70), ["Sara", "Ali"])
        self.assertEqual(self.gm.students_above(71), ["Sara"])
        self.assertEqual(self.gm.students_above(0), ["Sara", "Ali"])

    def test_students_above_rejects_bad_threshold(self):
        with self.assertRaises(TypeError):
            self.gm.students_above("70")
        with self.assertRaises(TypeError):
            self.gm.students_above(True)
        with self.assertRaises(ValueError):
            self.gm.students_above(float("nan"))
        with self.assertRaises(ValueError):
            self.gm.students_above(101)


    def test_students_below_lists_under_threshold(self):
        self.gm.add_marks("Sara", 90)
        self.gm.add_marks("Ali", 70)
        self.gm.add_student("Zara")
        self.assertEqual(self.gm.students_below(90), ["Ali"])
        self.assertEqual(self.gm.students_below(70), [])
        self.assertEqual(self.gm.students_below(100), ["Sara", "Ali"])

    def test_students_below_rejects_bad_threshold(self):
        with self.assertRaises(TypeError):
            self.gm.students_below("70")
        with self.assertRaises(TypeError):
            self.gm.students_below(True)
        with self.assertRaises(ValueError):
            self.gm.students_below(float("nan"))
        with self.assertRaises(ValueError):
            self.gm.students_below(-1)

    def test_students_between_inclusive_bounds_and_excludes_unmarked(self):
        self.gm.add_marks("Sara", 90)
        self.gm.add_marks("Ali", 70)
        self.gm.add_student("Zara")
        self.assertEqual(self.gm.students_between(70, 90), ["Sara", "Ali"])
        self.assertEqual(self.gm.students_between(71, 89), [])
        self.assertEqual(self.gm.students_between(90, 90), ["Sara"])

    def test_students_between_rejects_bad_bounds(self):
        with self.assertRaises(TypeError):
            self.gm.students_between("70", 90)
        with self.assertRaises(TypeError):
            self.gm.students_between(70, True)
        with self.assertRaises(ValueError):
            self.gm.students_between(float("nan"), 90)
        with self.assertRaises(ValueError):
            self.gm.students_between(90, 70)
        with self.assertRaises(ValueError):
            self.gm.students_between(-1, 50)


    def test_students_with_grade_groups_by_letter_grade(self):
        self.gm.add_marks("Sara", 95)
        self.gm.add_marks("Ali", 55)
        self.gm.add_student("Zara")
        self.gm.add_marks("Zara", 92)
        self.gm.add_student("Noor")
        self.assertEqual(self.gm.students_with_grade("A"), ["Sara", "Zara"])
        self.assertEqual(self.gm.students_with_grade(" f "), ["Ali"])
        self.assertEqual(self.gm.students_with_grade("N/A"), ["Noor"])
        self.assertEqual(self.gm.students_with_grade("C"), [])

    def test_students_with_grade_rejects_bad_grade(self):
        with self.assertRaises(TypeError):
            self.gm.students_with_grade(90)
        with self.assertRaises(TypeError):
            self.gm.students_with_grade(None)
        with self.assertRaises(ValueError):
            self.gm.students_with_grade("E")
        with self.assertRaises(ValueError):
            self.gm.students_with_grade("")


if __name__ == "__main__":
    unittest.main()
