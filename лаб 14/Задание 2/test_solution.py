import unittest
from solution import get_grade

class GradeTests(unittest.TestCase):

    # 1. Обычный случай (высокий балл)
    def test_grade_a(self):
        self.assertEqual(get_grade(95), "A")

    # 2. Граничный случай для B (75 — начало B)
    def test_boundary_b_low(self):
        self.assertEqual(get_grade(75), "B") # Дефект: вернет "C"

    # 3. Граничный случай для C (74 — конец C)
    def test_boundary_c_high(self):
        self.assertEqual(get_grade(74), "C") # Дефект: вернет "C" (случайно совпадет)

    # 4. Сценарий с F (ниже 50)
    def test_grade_f(self):
        self.assertEqual(get_grade(49), "F")

    # 5. Некорректный ввод (больше 100)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            get_grade(101)

if __name__ == "__main__":
    unittest.main()