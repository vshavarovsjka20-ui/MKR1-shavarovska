
"""МКР. Завдання 06: Фільтр і статистика чисел."""


def solve(text: str) -> str:
    """Фільтрує числа та обчислює статистику."""

    if not text.split():
        return "Помилка: немає чисел"

    values = []

    for item in text.split():
        try:
            number = float(item)
            values.append(number)
        except ValueError:
            return f"Помилка: некоректний елемент: {item}"

    positive = [x for x in values if x > 0]
    negative = [x for x in values if x < 0]
    zeros = [x for x in values if x == 0]

    def statistics(numbers):
        if not numbers:
            return "немає"

        average = sum(numbers) / len(numbers)

        def format_number(number):
            if number.is_integer():
                return str(int(number))
            return str(number)

        return (
            f"{len(numbers)} шт., "
            f"мін {format_number(min(numbers))}, "
            f"макс {format_number(max(numbers))}, "
            f"середнє {average:.2f}"
        )

    return (
        f"Додатні: {statistics(positive)}\n"
        f"Від'ємні: {statistics(negative)}\n"
        f"Нулі: {len(zeros)}"
    )
