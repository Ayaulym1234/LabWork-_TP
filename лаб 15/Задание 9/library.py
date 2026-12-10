import json
import os

FILENAME = "library_data.json"
library = {}

# Работа с файлом JSON

def load_data():
    global library
    if not os.path.exists(FILENAME):
        print("Файл базы данных не найден. Создана новая библиотека.")
        library = {
            "Война и мир": True,
            "Преступление и наказание": True,
            "Мастер и Маргарита": False
        }
        return

    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            library = json.load(file)
            print("Данные успешно загружены.")
    except json.JSONDecodeError:
        print("Ошибка: Файл поврежден. Создана пустая библиотека.")
        library = {}

def save_data():
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(library, file, ensure_ascii=False, indent=4)

# Бизнес-логика

def add_book(title):
    if title in library:
        print(f"Ошибка: Книга '{title}' уже есть в библиотеке.")
        return
    
    library[title] = True
    save_data()
    print(f"Книга '{title}' добавлена в библиотеку.")

def get_book_by_index(index):
    """Возвращает название книги по её номеру (начиная с 1)."""
    # Получаем список всех названий книг
    titles = list(library.keys())
    real_index = index - 1 # Переводим в индекс Python (с 0)
    
    if 0 <= real_index < len(titles):
        return titles[real_index]
    return None

def issue_book(index):
    """Выдача книги по номеру."""
    title = get_book_by_index(index)
    if not title:
        print("Ошибка: Книги с таким номером нет.")
        return
    
    if library[title] == False:
        print(f"Ошибка: Книга '{title}' уже выдана!")
    else:
        library[title] = False
        save_data()
        print(f"Книга '{title}' успешно выдана.")

def return_book(index):
    """Возврат книги по номеру."""
    title = get_book_by_index(index)
    if not title:
        print("Ошибка: Книги с таким номером нет.")
        return
    
    if library[title] == True:
        print(f"Ошибка: Книга '{title}' и так находится в библиотеке.")
    else:
        library[title] = True
        save_data()
        print(f"Книга '{title}' успешно возвращена.")

def show_books():
    """Вывод всех книг с их статусом и НОМЕРОМ."""
    if not library:
        print("Библиотека пуста.")
        return
    
    print("\n--- Список книг ---")
    # Используем enumerate, чтобы вывести номера (начиная с 1)
    for i, (title, is_available) in enumerate(library.items(), 1):
        status = "Доступна" if is_available else "Выдана"
        print(f"{i}. [{status}] {title}")

# Меню интерфейс

def main():
    load_data()

    while True:
        print("\n--- Мини библиотека ---")
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Выдать книгу (по номеру)")
        print("4. Вернуть книгу (по номеру)")
        print("5. Выход")
        
        choice = input("Выберите действие (1-5): ").strip()

        if choice == '1':
            title = input("Введите название книги: ").strip()
            if title: add_book(title)
            else: print("Название не может быть пустым!")
            
        elif choice == '2':
            show_books()
            
        elif choice == '3':
            show_books() # Показываем список, чтобы пользователь видел номера
            if not library: continue
            
            try:
                index = int(input("Введите НОМЕР книги для выдачи: "))
                issue_book(index)
            except ValueError:
                print("Ошибка: Введите целое число.")
            
        elif choice == '4':
            show_books()
            if not library: continue
            
            try:
                index = int(input("Введите НОМЕР книги для возврата: "))
                return_book(index)
            except ValueError:
                print("Ошибка: Введите целое число.")
            
        elif choice == '5':
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод. Выберите от 1 до 5.")

if __name__ == "__main__":
    main()