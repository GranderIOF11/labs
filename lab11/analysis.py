"""analysis: проверка JSON, анализ задач и выборка по варианту 15."""
import json
def validate_todos(data):
    """Проверяет структуру списка задач. При нарушении — ValueError."""
    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком")
    seen_ids = set()
    for index, record in enumerate(data, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {index}: не словарь")
        if type(record.get("id")) is not int or record["id"] <= 0:
            raise ValueError(f"Запись {index}: id должен быть положительным целым")
        if type(record.get("userId")) is not int or record["userId"] <= 0:
            raise ValueError(f"Запись {index}: userId должен быть положительным целым")
        if not isinstance(record.get("title"), str) or not record["title"]:
            raise ValueError(f"Запись {index}: title должен быть непустой строкой")
        if type(record.get("completed")) is not bool:
            raise ValueError(f"Запись {index}: completed должен быть логическим")
        if record["id"] in seen_ids:
            raise ValueError(f"Запись {index}: повторяющийся id {record['id']}")
        seen_ids.add(record["id"])
def completion_counts(todos):
    """Словарь «userId -> количество завершённых задач», включая нули."""
    counts = {}
    for record in todos:
        counts[record["userId"]] = counts.get(record["userId"], 0)
    for record in todos:
        if record["completed"]:
            counts[record["userId"]] += 1
    return counts
def top_users(counts):
    """Список идентификаторов с максимальным количеством завершённых."""
    if not counts:
        return []
    maximum = max(counts.values())
    if maximum == 0:
        return []
    return sorted(user for user, count in counts.items() if count == maximum)
def select_tasks(todos, user_id, parameter=None):
    """Вариант 15: завершённые задачи пользователя с подстрокой parameter
    в названии (без учёта регистра). Порядок сохраняется, записи не меняются."""
    return [record for record in todos
            if record["userId"] == user_id
            and record["completed"]
            and parameter.lower() in record["title"].lower()]
