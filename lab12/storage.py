"""storage: чтение и запись JSON без консольных диалогов."""
def load_records(path):
    """Читает data.json и проверяет структуру.
    Отсутствующий файл даёт FileNotFoundError; битый JSON или кодировка —
    json.JSONDecodeError / UnicodeDecodeError; нарушение структуры —
    ValueError из validate_records. Файл открывается только на чтение.
    """
    import json
    from logic import validate_records
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    validate_records(data)
    return data
def save_records(path, records):
    """Записывает список записей в JSON (UTF-8, ensure_ascii=False).
    При ошибке доступа исключение OSError пробрасывается вызывающему коду.
    """
    import json
    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
        file.write("\n")
