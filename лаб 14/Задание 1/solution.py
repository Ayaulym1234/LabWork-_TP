def celsius_to_fahrenheit(celsius):
    if celsius < -273.15:
        raise ValueError("Температура ниже абсолютного нуля невозможна")
    return (celsius * 9 / 5) + 32