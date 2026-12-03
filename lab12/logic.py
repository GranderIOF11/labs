"""logic: проверка записей, добавление, поиск, статус, удаление, статистика.
Модуль не содержит input() и print(). Функции, изменяющие список,
принимают его как аргумент; изменяемых глобальных переменных нет.
"""
def validate_records(records):
    """Проверяет весь список записей. При нарушении — ValueError с пояснением.
    Корень — список, каждая запись — словарь. Обязательные ключи:
    id (положительное целое, уникальное), title и category (непустые
    строки после strip), amount (целое >= 0, bool не принимается),
    completed (строго bool). Дополнительные ключи допустимы.
    """
    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком")
    seen_ids = set()
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {index}: не словарь")
        if type(record.get("id")) is not int or record["id"] <= 0:
            raise ValueError(
                f"Запись {index}: id должен быть положительным целым числом")
        if record["id"] in seen_ids:
            raise ValueError(f"Запись {index}: повторяющийся id {record['id']}")
        for field in ("title", "category"):
            value = record.get(field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"Запись {index}: поле {field} должно быть непустой строкой")
        amount = record.get("amount")
        if type(amount) is not int or amount < 0:
            raise ValueError(
                f"Запись {index}: amount должен быть целым числом не меньше нуля")
        if type(record.get("completed")) is not bool:
            raise ValueError(
                f"Запись {index}: completed должен быть логическим значением")
        seen_ids.add(record["id"])
def next_id(records):
    """Возвращает идентификатор для новой записи: max существующих + 1,
    для пустого списка — 1. Существующие идентификаторы не меняются."""
    return max((record["id"] for record in records), default=0) + 1
def add_record(records, title, category, amount):
    """Добавляет запись в records и возвращает её.
    ИЗМЕНЯЕТ список. Название и категория очищаются от краевых пробелов;
    полагается, что вызывающая сторона уже проверила корректность значений
    (повторная проверка выполняется в validate_records при сохранении).
    Статус новой записи — False.
    """
    record = {
        "id": next_id(records),
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False,
    }
    records.append(record)
    return record
def find_records(records, query):
    """Возвращает список записей с подстрокой query в названии
    без учёта регистра. Исходный список не изменяется.
    Пустой запрос после strip() — ValueError."""
    if not query.strip():
        raise ValueError("Поисковый запрос не должен быть пустым")
    needle = query.strip().lower()
    return [record for record in records
            if needle in record["title"].lower()]
def set_completed(records, record_id, completed):
    """Устанавливает статус записи по ID. Возвращает True при успехе,
    False, если запись не найдена. Список изменяется только при успехе."""
    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False
def delete_record(records, record_id):
    """Удаляет запись по ID. Возвращает True при успехе,
    False, если запись не найдена. Идентификаторы остальных
    записей не перенумеровываются."""
    for index, record in enumerate(records):
        if record["id"] == record_id:
            records.pop(index)
            return True
    return False
def statistics(records):
    """Возвращает словарь статистики. Исходные данные не изменяются:
    total — всего записей, done — выполненных, not_done — невыполненных,
    total_amount — сумма amount по всем записям, by_category — суммы
    amount по категориям (категории сравниваются точно, после strip)."""
    by_category = {}
    total_amount = 0
    done = 0
    for record in records:
        category = record["category"].strip()
        by_category[category] = by_category.get(category, 0) + record["amount"]
        total_amount += record["amount"]
        if record["completed"]:
            done += 1
    return {
        "total": len(records),
        "done": done,
        "not_done": len(records) - done,
        "total_amount": total_amount,
        "by_category": by_category,
    }
