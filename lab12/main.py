"""Итоговый проект: план обработки фотографий (вариант 15).
Консольное меню, ввод и сообщения — здесь; логика в logic.py,
работа с файлами в storage.py.
"""
import json
from logic import (add_record, delete_record, find_records, set_completed,
                   statistics, validate_records)
from storage import load_records, save_records
DATA_PATH = "data.json"
UNIT = "снимков"
def read_title(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Ошибка: строка не должна быть пустой.")
def read_amount(prompt):
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Ошибка: это не целое число.")
            continue
        if value < 0:
            print("Ошибка: количество не может быть отрицательным.")
            continue
        return value
def read_id(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("Ошибка: это не целое число.")
def read_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("да", "yes", "y"):
            return True
        if answer in ("нет", "no", "n"):
            return False
        print("Ошибка: ответьте «да» или «нет».")
def show_records(records):
    if not records:
        print("Нет записей.")
        return
    for record in sorted(records, key=lambda r: r["id"]):
        status = "обработано" if record["completed"] else "не обработано"
        print(f"ID {record['id']} | {record['title']} | "
              f"{record['category']} | {record['amount']} {UNIT} | {status}")
def show_statistics(records):
    stats = statistics(records)
    print(f"Всего записей: {stats['total']}")
    print(f"Обработано: {stats['done']}, не обработано: {stats['not_done']}")
    print(f"Сумма снимков: {stats['total_amount']}")
    print("Суммы по категориям:")
    if not stats["by_category"]:
        print("  нет данных")
    for category in sorted(stats["by_category"]):
        print(f"  {category}: {stats['by_category'][category]} {UNIT}")
def change_status(records):
    record_id = read_id("Введите ID записи: ")
    completed = read_yes_no("Статус «выполнено»? (да/нет): ")
    if set_completed(records, record_id, completed):
        print("Статус изменён.")
    else:
        print(f"Запись с ID {record_id} не найдена; данные не изменены.")
def remove_record(records):
    record_id = read_id("Введите ID записи: ")
    if not any(record["id"] == record_id for record in records):
        print(f"Запись с ID {record_id} не найдена; список не изменён.")
        return
    if read_yes_no("Удалить запись? (да/нет): "):
        delete_record(records, record_id)
        print("Запись удалена.")
    else:
        print("Удаление отменено, запись сохранена.")
def save(records):
    try:
        save_records(DATA_PATH, records)
    except OSError as error:
        print(f"Ошибка записи: {error}. Работа продолжается.")
        return False
    print("Данные сохранены.")
    return True
def search(records):
    try:
        query = read_title("Введите подстроку для поиска: ")
        found = find_records(records, query)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return
    if not found:
        print("Ничего не найдено.")
        return
    show_records(found)
MENU = """
Меню:
  1 — показать записи
  2 — добавить запись
  3 — найти записи
  4 — изменить статус
  5 — удалить запись
  6 — статистика
  7 — сохранить данные
  0 — выйти
"""
def run():
    try:
        records = load_records(DATA_PATH)
    except FileNotFoundError:
        records = []
        print(f"Файл {DATA_PATH} не найден: начинаем с пустого списка.")
    except UnicodeDecodeError:
        print(f"Ошибка: файл {DATA_PATH} не в кодировке UTF-8. "
              "Запуск прекращён, файл не изменён.")
        return
    except json.JSONDecodeError as error:
        print(f"Ошибка: повреждённый JSON: {error}. "
              "Запуск прекращён, файл не изменён.")
        return
    except ValueError as error:
        print(f"Ошибка структуры данных: {error}. "
              "Запуск прекращён, файл не изменён.")
        return
    while True:
        print(MENU)
        command = input("Выберите команду: ").strip()
        if command == "1":
            show_records(records)
        elif command == "2":
            title = read_title("Название: ")
            category = read_title("Категория: ")
            amount = read_amount("Количество снимков: ")
            record = add_record(records, title, category, amount)
            print(f"Добавлена запись с ID {record['id']}.")
        elif command == "3":
            search(records)
        elif command == "4":
            change_status(records)
        elif command == "5":
            remove_record(records)
        elif command == "6":
            show_statistics(records)
        elif command == "7":
            save(records)
        elif command == "0":
            if read_yes_no("Сохранить данные перед выходом? (да/нет): "):
                if not save(records):
                    continue  
            print("Работа завершена.")
            return
        else:
            print("Неизвестная команда. Повторите выбор.")
if __name__ == "__main__":
    run()
