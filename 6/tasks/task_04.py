"""МКР. Завдання 04: Конвертер температур."""


import re


def solve(value: str, scale: str) -> str:
    """Переводить температуру між шкалами C, F та K."""

    value = value.strip()
    scale = scale.strip().upper()

    if not re.fullmatch(r"-?\d+(\.\d+)?", value):
        return "Помилка: некоректні дані"

    if scale not in ("C", "F", "K"):
        return "Помилка: некоректні дані"

    temperature = float(value)

    if scale == "C":
        if temperature < -273.15:
            return "Помилка: нижче абсолютного нуля"
        celsius = temperature

    elif scale == "F":
        if temperature < -459.67:
            return "Помилка: нижче абсолютного нуля"
        celsius = (temperature - 32) * 5 / 9

    else:
        if temperature < 0:
            return "Помилка: нижче абсолютного нуля"
        celsius = temperature - 273.15

    fahrenheit = celsius * 9 / 5 + 32
    kelvin = celsius + 273.15

    return (
        f"C: {celsius:.1f}\n"
        f"F: {fahrenheit:.1f}\n"
        f"K: {kelvin:.1f}"
    )