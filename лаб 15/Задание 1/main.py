from logic import ExpenseTracker

def main():
    tracker = ExpenseTracker()
    
    while True:
        print("\n--- Кальукулятор расходов ---")
        print("1. Добавить расход")
        print("2. Показать итог")
        print("3. Выход")
        
        choice = input("Выберите действие (1-3): ").strip()

        if choice == '1':
            category = input("Введите категорию (Еда, Транспорт и т.д.): ").strip()
            try:
                amount = float(input("Введите сумму: "))
                tracker.add_expense(category, amount)
                print("Расход успешно добавлен!")
            except ValueError as e:
                print(f"Ошибка: {e}")
                
        elif choice == '2':
            total = tracker.get_total()
            print(f"\nОбщая сумма расходов: {total} тенге.")
            
            if tracker.expenses:
                print("Детализация по категориям:")
                for cat, amounts in tracker.expenses.items():
                    print(f"  - {cat}: {sum(amounts)} тенге.")
            else:
                print("Расходов пока нет.")
                
        elif choice == '3':
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")

if __name__ == "__main__":
    main()