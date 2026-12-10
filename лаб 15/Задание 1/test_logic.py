import unittest
from logic import ExpenseTracker

class TestExpenseTracker(unittest.TestCase):
    
    def setUp(self):
        # Создаем новый объект перед каждым тестом
        self.tracker = ExpenseTracker()

    # 1. Обычный сценарий
    def test_add_and_total(self):
        self.tracker.add_expense("Еда", 500)
        self.tracker.add_expense("Транспорт", 200)
        self.assertEqual(self.tracker.get_total(), 700)

    # 2. Граничный сценарий (нулевая сумма)
    def test_zero_amount(self):
        self.tracker.add_expense("Еда", 0)
        self.assertEqual(self.tracker.get_total(), 0)

    # 3. Ошибочный сценарий (отрицательная сумма)
    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            self.tracker.add_expense("Еда", -100)

    # 4. Ошибочный сценарий (пустая категория)
    def test_empty_category(self):
        with self.assertRaises(ValueError):
            self.tracker.add_expense("", 100)

    # 5. Дополнительный сценарий (сумма по категории)
    def test_category_total(self):
        self.tracker.add_expense("Еда", 300)
        self.tracker.add_expense("Еда", 200)
        self.tracker.add_expense("Транспорт", 100)
        self.assertEqual(self.tracker.get_total_by_category("Еда"), 500)

if __name__ == '__main__':
    unittest.main()