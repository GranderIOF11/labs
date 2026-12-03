"""Проверки logic: без меню и файлов."""
from logic import (add_record, delete_record, find_records, set_completed,
                   statistics, validate_records)
def expect_value_error(call):
    try:
        call()
    except ValueError:
        return
    assert False, "ValueError не возник"
valid = [
    {"id": 1, "title": "Основная задача", "category": "учёба",
     "amount": 4, "completed": False},
    {"id": 2, "title": "Дополнительная задача", "category": "учёба",
     "amount": 2, "completed": True},
]
validate_records(valid)
validate_records([])  
validate_records([{"id": 1, "title": "X", "category": "Y", "amount": 0,
                   "completed": True, "extra": "ok"}]) 

expect_value_error(lambda: validate_records({"id": 1}))          
expect_value_error(lambda: validate_records(["x"]))              
expect_value_error(lambda: validate_records(
    [{"id": 1, "title": " ", "category": "Y", "amount": 1,
      "completed": True}]))                                      
expect_value_error(lambda: validate_records(
    [{"id": 1, "title": "X", "category": "", "amount": 1,
      "completed": True}]))                                      
expect_value_error(lambda: validate_records(
    [{"id": -1, "title": "X", "category": "Y", "amount": 1,
      "completed": True}]))                                      
expect_value_error(lambda: validate_records(
    [{"id": 1, "title": "X", "category": "Y", "amount": -1,
      "completed": True}]))                                      
expect_value_error(lambda: validate_records(
    [{"id": 1, "title": "X", "category": "Y", "amount": True,
      "completed": True}]))                                      
expect_value_error(lambda: validate_records(
    [{"id": 1, "title": "X", "category": "Y", "amount": 1,
      "completed": "false"}]))                                   
expect_value_error(lambda: validate_records(valid + [
    {"id": 1, "title": "Z", "category": "Y", "amount": 1,
     "completed": False}]))                                     
records = []
add_record(records, "  Закат  ", " пейзаж ", 12)
assert records[0]["title"] == "Закат"
assert records[0]["category"] == "пейзаж"
assert records[0]["id"] == 1
add_record(records, "Портрет", "портрет", 8)
assert records[1]["id"] == 2
add_record(records, "Закат", "город", 1)
assert records[0]["title"] == records[2]["title"]
assert records[1]["id"] != records[2]["id"]
assert [r["id"] for r in find_records(records, "закат")] == [1, 3]  
assert find_records(records, "xyz") == []
expect_value_error(lambda: find_records(records, "   "))
assert set_completed(records, 2, True) is True
assert records[1]["completed"] is True
assert set_completed(records, 99, True) is False
assert records[1]["completed"] is True  
assert delete_record(records, 1) is True
assert [r["id"] for r in records] == [2, 3]
assert delete_record(records, 1) is False
assert add_record(records, "Новая", "город", 5)["id"] == 4  
assert statistics([]) == {"total": 0, "done": 0, "not_done": 0,
                          "total_amount": 0, "by_category": {}}
photos = [
    {"id": 1, "title": "Закат на мосту", "category": "пейзаж", "amount": 12,
     "completed": True},
    {"id": 2, "title": "Портрет сестры", "category": "портрет", "amount": 8,
     "completed": False},
    {"id": 3, "title": "Утро в поле", "category": "пейзаж", "amount": 15,
     "completed": True},
]
stats = statistics(photos)
assert stats == {"total": 3, "done": 2, "not_done": 1, "total_amount": 35,
                 "by_category": {"пейзаж": 27, "портрет": 8}}
snapshot = [r.copy() for r in photos]
statistics(photos)
find_records(photos, "поле")
assert photos == snapshot  
mixed = [
    {"id": 1, "title": "A", "category": "город", "amount": 1,
     "completed": False},
    {"id": 2, "title": "B", "category": "город ", "amount": 2,
     "completed": False},
]
assert statistics(mixed)["by_category"] == {"город": 3}
print("Все проверки логики пройдены")
