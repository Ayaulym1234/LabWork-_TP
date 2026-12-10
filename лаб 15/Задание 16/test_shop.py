import unittest
from products import ProductCatalog
from cart import ShoppingCart

class TestShop(unittest.TestCase):
    
    def setUp(self):
        # Создаем чистые объекты перед каждым тестом
        self.catalog = ProductCatalog()
        # Сбрасываем каталог в тестовое состояние (в обход JSON)
        self.catalog.products = {
            "Яблоко": {"price": 50, "stock": 10},
            "Хлеб": {"price": 40, "stock": 5},
            "Молоко": {"price": 80, "stock": 0}
        }
        self.cart = ShoppingCart(self.catalog)

    # --- ТЕСТЫ КАТАЛОГА ---
    def test_catalog_check_stock_ok(self):
        """1. Обычный сценарий: товара хватает"""
        self.assertTrue(self.catalog.check_stock("Яблоко", 5))

    def test_catalog_check_stock_fail(self):
        """2. Ошибочный: товара не хватает"""
        with self.assertRaises(ValueError):
            self.catalog.check_stock("Хлеб", 10)

    def test_catalog_out_of_stock(self):
        """3. Граничный: товар закончился (stock=0)"""
        with self.assertRaises(ValueError):
            self.catalog.check_stock("Молоко", 1)

    # --- ТЕСТЫ КОРЗИНЫ ---
    def test_add_to_cart(self):
        """4. Обычный: добавление в корзину"""
        self.cart.add_to_cart("Яблоко", 2)
        self.assertEqual(self.cart.items["Яблоко"], 2)

    def test_add_to_cart_exceeds_stock(self):
        """5. Ошибочный: добавление больше, чем есть на складе"""
        with self.assertRaises(ValueError):
            self.cart.add_to_cart("Хлеб", 6)

    def test_cart_total_price(self):
        """6. Обычный: расчет стоимости корзины"""
        self.cart.add_to_cart("Яблоко", 2) # 100
        self.cart.add_to_cart("Хлеб", 1)   # 40
        self.assertEqual(self.cart.get_total_price(), 140)

    # --- ТЕСТЫ ОФОРМЛЕНИЯ ЗАКАЗА (Взаимодействие модулей) ---
    def test_checkout_success(self):
        """7. Обычный: успешное оформление заказа и списание остатков"""
        self.cart.add_to_cart("Яблоко", 3)
        self.cart.checkout()
        
        # Проверяем, что корзина очистилась, а склад уменьшился
        self.assertEqual(len(self.cart.items), 0)
        self.assertEqual(self.catalog.products["Яблоко"]["stock"], 7)

    def test_checkout_empty_cart(self):
        """8. Ошибочный: попытка оформить пустую корзину"""
        with self.assertRaises(ValueError):
            self.cart.checkout()

if __name__ == '__main__':
    unittest.main()