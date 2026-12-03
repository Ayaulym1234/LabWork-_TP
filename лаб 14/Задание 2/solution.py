def get_grade(score):
    # Контракт: баллы должны быть целым числом от 0 до 100
    if not isinstance(score, int) or score < 0 or score > 100:
        raise ValueError("Баллы должны быть целым числом от 0 до 100")
    
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "F"