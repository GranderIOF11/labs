"""Проверки analysis."""
import json
from tempfile import TemporaryDirectory
from analysis import (validate_todos, completion_counts, top_users,
                      select_tasks)
todos = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]
assert completion_counts(todos) == {5: 2, 10: 2}
assert top_users(completion_counts(todos)) == [5, 10]
leader_ids = [r["id"] for r in todos if r["userId"] in (5, 10) and r["completed"]]
assert leader_ids == [1, 3, 4, 5]
assert completion_counts([]) == {}
assert top_users([]) == []
assert top_users({5: 0}) == []
assert top_users({5: 0, 7: 0}) == []
all_open = [{"id": 1, "userId": 5, "title": "X", "completed": False}]
assert top_users(completion_counts(all_open)) == []
assert completion_counts(all_open) == {5: 0}
assert top_users({5: 3, 10: 1}) == [5]
assert top_users({5: 2, 10: 2, 15: 1}) == [5, 10]
def ids(records):
    return [r["id"] for r in records]

assert ids(select_tasks(todos, 5, "и")) == [5]           
assert ids(select_tasks(todos, 5, "И")) == [5]           
assert ids(select_tasks(todos, 99, "и")) == []
assert ids(select_tasks(todos, 5, "xyz")) == []          
assert ids(select_tasks(todos, 10, "с")) == [3]         
assert ids(select_tasks([], 5, "и")) == []               
def expect_value_error(call):
    try:
        call()
    except ValueError:
        return
    assert False, "ValueError не возник"
expect_value_error(lambda: validate_todos({"id": 1}))                    
expect_value_error(lambda: validate_todos(todos + [{"id": 1, "userId": 5,
                     "title": "X", "completed": True}]))                
expect_value_error(lambda: validate_todos([{"id": 1, "title": "X",
                     "completed": True}]))                               
expect_value_error(lambda: validate_todos([{"id": 1, "userId": 5,
                     "title": "X", "completed": "false"}]))             
expect_value_error(lambda: validate_todos([{"id": True, "userId": 5,
                     "title": "X", "completed": True}]))                
validate_todos(todos)
validate_todos([{"id": 1, "userId": 5, "title": "X", "completed": False, "extra": 1}])
selected = select_tasks(todos, 5, "и")
with TemporaryDirectory() as directory:
    path = directory + "/selected.json"
    with open(path, "w", encoding="utf-8") as file:
        json.dump(selected, file, ensure_ascii=False, indent=2)
    with open(path, encoding="utf-8") as file:
        restored = json.load(file)
assert restored == selected
print("Все проверки пройдены")
