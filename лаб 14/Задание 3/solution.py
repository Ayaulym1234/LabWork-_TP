def count_vowels(text):
    if not isinstance(text, str):
        raise ValueError("Входные данные должны быть строкой")
    
    # 1. Добавили букву "ё"
    vowels = "аеёиоуыэюя" 
    
    # 2. Приводим весь текст к нижнему регистру
    text_lower = text.lower()
    
    count = 0
    for char in text_lower:
        if char in vowels:
            count += 1
            
    return count
