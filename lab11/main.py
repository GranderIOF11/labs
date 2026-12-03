"""Демонстрация analysis: проверка JSON, анализ, выборка варианта 15."""
import json
from analysis import validate_todos, completion_counts, top_users, select_tasks
def read_positive_integer():
    """Повторяет ввод, пока не получено целое число больше нуля."""
    while True:
        text = input("Введите user_id (целое число больше нуля): ")
        try:
            value = int(text)
        except ValueError:
            print("Ошибка: это не целое число.")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue
        return value
def read_nonempty_text():
    """Повторяет ввод, пока строка после strip() не станет непустой."""
    while True:
        text = input("Введите подстроку для поиска: ").strip()
        if text:
            return text
        print("Ошибка: строка не должна быть пустой.")
def process(todos_path="todos.json"):
    try:
        with open(todos_path, encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Ошибка: файл {todos_path} не найден.")
        return None
    except UnicodeDecodeError:
        print(f"Ошибка: файл {todos_path} не в кодировке UTF-8.")
        return None
    except json.JSONDecodeError as error:
        print(f"Ошибка разбора JSON: {error}")
        return None
    except ValueError as error:
        print(f"Ошибка структуры JSON: {error}")
        return None
    try:
        validate_todos(data)
    except ValueError as error:
        print(f"Ошибка структуры данных: {error}")
        return None
    counts = completion_counts(data)
    leaders = top_users(counts)
    print(f"Количество завершённых задач: {counts}")
    print(f"Лидеры: {leaders}")

    user_id = read_positive_integer()
    parameter = read_nonempty_text()
    selected = select_tasks(data, user_id, parameter)
    print(f"Выбранные задачи: {[record['id'] for record in selected]}")
    try:
        leader_ids = [record["id"] for record in data
                      if record["userId"] in leaders and record["completed"]]
        with open("leaders.json", "w", encoding="utf-8") as file:
            json.dump(leader_ids, file, ensure_ascii=False)
        with open("selected.json", "w", encoding="utf-8") as file:
            json.dump(selected, file, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"Ошибка записи результатов: {error}")
        return None
    print("Результаты сохранены: leaders.json, selected.json")
    return data
if __name__ == "__main__":
    process()
