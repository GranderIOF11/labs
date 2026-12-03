"""Проверки storage: чтение, запись, ошибки файлов."""
import json
from tempfile import TemporaryDirectory
from logic import validate_records
from storage import load_records, save_records
sample = [
    {"id": 1, "title": "Закат на мосту", "category": "пейзаж", "amount": 12,
     "completed": True},
    {"id": 2, "title": "Портрет сестры", "category": "портрет", "amount": 8,
     "completed": False},
]
def expect_error(call, error_type):
    try:
        call()
    except error_type:
        return
    assert False, f"Ожидалось {error_type.__name__}"
with TemporaryDirectory() as directory:
    base = directory
    path = f"{base}/data.json"
    save_records(path, sample)
    assert load_records(path) == sample
    save_records(path, [])
    assert load_records(path) == []
    expect_error(lambda: load_records(f"{base}/missing.json"), FileNotFoundError)
    with open(path, "w", encoding="utf-8") as file:
        file.write("{не json")
    expect_error(lambda: load_records(path), json.JSONDecodeError)
    with open(path, "wb") as file:
        file.write(bytes([0xFF, 0xFE, 0x00]))
    expect_error(lambda: load_records(path), UnicodeDecodeError)
    with open(path, "w", encoding="utf-8") as file:
        file.write('{"id": 1}')
    expect_error(lambda: load_records(path), ValueError)
    with open(path, "w", encoding="utf-8") as file:
        file.write(json.dumps([
            {"id": 1, "title": "A", "category": "B", "amount": 1,
             "completed": True},
            {"id": 1, "title": "C", "category": "D", "amount": 2,
             "completed": False},
        ], ensure_ascii=False))
    expect_error(lambda: load_records(path), ValueError)
    extended = [dict(sample[0], extra=42)]
    save_records(path, extended)
    assert load_records(path) == extended
    save_records(path, sample)
    before = open(path, encoding="utf-8").read()
    import os
    bad = f"{base}/data.json/subdir"
    try:
        save_records(bad, sample)
    except OSError:
        pass
    else:
        assert False, "Ожидался OSError при записи в несуществующий путь"
    assert open(path, encoding="utf-8").read() == before
print("Все проверки хранилища пройдены")
