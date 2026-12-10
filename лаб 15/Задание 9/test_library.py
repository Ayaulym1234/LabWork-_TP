import unittest
import library

class TestLibrary(unittest.TestCase):
    
    def setUp(self):
        # Перед каждым тестом сбрасываем библиотеку в тестовое состояние
        library.library = {
            "Книга А": True,
            "Книга Б": False
        }

    def test_add_book(self):
        """1. Обычный сценарий: добавление книги"""
        library.add_book("Книга В")
        self.assertIn("Книга В", library.library)
        self.assertTrue(library.library["Книга В"])

    def test_add_duplicate(self):
        """2. Ошибочный: добавление дубликата"""
        with self.assertRaises(ValueError):
            library.add_book("Книга А")

    def test_issue_available(self):
        """3. Обычный: выдача доступной книги"""
        library.issue_book(1) # Выдаем Книгу А
        self.assertFalse(library.library["Книга А"])

    def test_issue_already_issued(self):
        """4. Ошибочный: выдача уже выданной книги"""
        with self.assertRaises(ValueError):
            library.issue_book(2) # Книга Б уже выдана

    def test_issue_invalid_index(self):
        """5. Граничный: несуществующий номер книги"""
        with self.assertRaises(ValueError):
            library.issue_book(99)

if __name__ == '__main__':
    unittest.main()