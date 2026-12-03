import unittest
from solution import count_vowels

class VowelTests(unittest.TestCase):

    # 1. Обычный случай (все буквы строчные)
    def test_normal(self):
        self.assertEqual(count_vowels("молоко"), 3) # о, о, о

    # 2. Проверка верхнего регистра
    def test_uppercase(self):
        self.assertEqual(count_vowels("АРБУЗ"), 2) # А, У (Дефект: выдаст 0)

    # 3. Пустая строка (по заданию)
    def test_empty(self):
        self.assertEqual(count_vowels(""), 0)

    # 4. Буква "ё" (Дефект: не посчитает)
    def test_letter_yo(self):
        self.assertEqual(count_vowels("ёжик"), 2) # ё, и

    # 5. Некорректный ввод (не строка)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            count_vowels(123)

if __name__ == "__main__":
    unittest.main()