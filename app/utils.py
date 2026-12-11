def normalize_title(title: str) -> str:
    """
    Убирает лишние пробелы из названия задачи.

    Вызывает ValueError, если название пустое.
    """

    normalized = title.strip()

    if not normalized:
        raise ValueError("Название задачи не может быть пустым")

    return normalized
