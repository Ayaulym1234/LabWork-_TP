class ShoppingCart:
    def __init__(self, catalog):
        self.catalog = catalog # Ссылка на модуль каталога
        self.items = {} # {"Яблоко": 2}

    def add_to_cart(self, name, quantity):
        """Добавляет товар в корзину, проверяя остатки на складе."""
        self.catalog.check_stock(name, quantity)
        
        current_qty = self.items.get(name, 0)
        # Проверяем, чтобы в корзине вместе с новым товаром не превысило остаток
        self.catalog.check_stock(name, current_qty + quantity)
        
        self.items[name] = current_qty + quantity

    def get_total_price(self):
        """Считает итоговую стоимость корзины."""
        total = 0
        for name, qty in self.items.items():
            price = self.catalog.products[name]["price"]
            total += price * qty
        return total

    def checkout(self):
        """Оформление заказа: списание остатков и очистка корзины."""
        if not self.items:
            raise ValueError("Корзина пуста")

        # 1. Проверяем согласованность данных (вдруг кто-то купил параллельно)
        for name, qty in self.items.items():
            self.catalog.check_stock(name, qty)

        # 2. Если всё ок, списываем со склада
        for name, qty in self.items.items():
            self.catalog.reduce_stock(name, qty)

        # 3. Очищаем корзину
        total = self.get_total_price()
        self.items.clear()
        return total