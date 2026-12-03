import unittest
from solution import celsius_to_fahrenheit

class TemperatureTests(unittest.TestCase):

    # 1. Обычный случай (100 градусов)
    def test_normal(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(100), 212.0)

    # 2. Граничный случай (0 градусов)
    def test_zero(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32.0)

    # 3. Граничный случай (отрицательная температура, но допустимая)
    def test_negative(self):
        # -40 C = -40 F (уникальная точка, где шкалы совпадают)
        self.assertAlmostEqual(celsius_to_fahrenheit(-40), -40.0)

    # 4. Дополнительный сценарий (дробные значения)
    def test_fractional(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(36.6), 97.88, places=2)

    # 5. Некорректный ввод (ниже абсолютного нуля)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            celsius_to_fahrenheit(-300)

if __name__ == "__main__":
    unittest.main()