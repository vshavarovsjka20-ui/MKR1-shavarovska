"""МКР. Завдання 01: Перевірка пароля."""

def solve(password: str) -> str:
    """Перевіряє надійність пароля за чотирма вимогами."""

    has_length = len(password) >= 8
    has_digit = any(char.isdigit() for char in password)
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)

    if has_length and has_digit and has_upper and has_lower:
        return "Пароль прийнято"

    missing = []

    if not has_length:
        missing.append("довжини")
    if not has_digit:
        missing.append("цифри")
    if not has_upper:
        missing.append("великої літери")
    if not has_lower:
        missing.append("малої літери")

    return "Не вистачає: " + ", ".join(missing)
