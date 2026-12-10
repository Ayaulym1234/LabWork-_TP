import json
import os

FILENAME = "products_data.json"

class ProductCatalog:
    def __init__(self):
        # Формат: {"Яблоко": {"price": 50, "stock": 10}}
        self.products = {}
        self.load_data()

    def load_data(self):
        if not os.path.exists(FILENAME):
            # Стартовый каталог для теста
            self.products = {
                "Яблоко": {"price": 50, "stock": 10},
                "Хлеб": {"price": 40, "stock": 5},
                "Молоко": {"price": 80, "stock": 0} # Нет в наличии
            }
            self.save_data()
            return
        try:
            with open(FILENAME, "r", encoding="utf-8") as f:
                self.products = json.load(f)
        except json.JSONDecodeError:
            self.products = {}

    def save_data(self):
        with open(FILENAME, "w", encoding="utf-8") as f:
            json.dump(self.products, f, ensure_ascii=False, indent=4)

    def get_all_products(self):
        return self.products

    def check_stock(self, name, quantity):
        """Проверяет, хватает ли товара на складе."""
        if name not in self.products:
            raise ValueError(f"Товара '{name}' нет в каталоге")
        if quantity <= 0:
            raise ValueError("Количество должно быть больше нуля")
        if self.products[name]["stock"] < quantity:
            raise ValueError(f"Недостаточно товара '{name}'. В наличии: {self.products[name]['stock']}")
        return True

    def reduce_stock(self, name, quantity):
        """Списывает товар со склада при оформлении заказа."""
        if self.check_stock(name, quantity):
            self.products[name]["stock"] -= quantity
            self.save_data()