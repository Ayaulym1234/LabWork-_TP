class ExpenseTracker:
    def __init__(self):
        # Словарь для хранения расходов: {категория: [суммы]}
        self.expenses = {}

    def add_expense(self, category, amount):
        # Добавляет расход. Вызывает ошибку, если сумма отрицательная.
        if not isinstance(amount, (int, float)):
            raise ValueError("Сумма должна быть числом")
        if amount < 0:
            raise ValueError("Сумма не может быть отрицательной")
        if not category:
            raise ValueError("Категория не может быть пустой")

        # Если категории нет, создаем её
        if category not in self.expenses:
            self.expenses[category] = []
        
        self.expenses[category].append(amount)
        return True

    def get_total(self):
        # Считает общую сумму всех расходов.
        total = 0
        for amounts in self.expenses.values():
            total += sum(amounts)
        return total

    def get_total_by_category(self, category):
        # Возвращает сумму по конкретной категории.
        if category not in self.expenses:
            return 0
        return sum(self.expenses[category])