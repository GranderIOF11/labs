"""Интерактивная демонстрация collections_lab."""
from collections_lab import (word_counts, print_word_counts, common_topics,
                             all_topics, make_record, totals_by_category,
                             titles_in_category)
text = input("Введите текст: ")
counts = word_counts(text)
print_word_counts(counts)
first = input("Введите темы первого списка через пробел: ").lower().split()
second = input("Введите темы второго списка через пробел: ").lower().split()
print(f"Общие темы: {common_topics(first, second)}")
print(f"Все темы: {all_topics(first, second)}")
record, title, hours = make_record()
print(f"Запись: {record}")
print(f"Кортеж: ({title}, {hours})")
records = [
    {"title": "Закат на мосту", "category": "пейзаж", "amount": 12},
    {"title": "Портрет сестры", "category": "портрет", "amount": 8},
    {"title": "Утро в поле", "category": "пейзаж", "amount": 15},
    {"title": "Кошка на подоконнике", "category": "животные", "amount": 5},
    {"title": "Городские огни", "category": "город", "amount": 20},
    {"title": "Дождь за стеклом", "category": "город", "amount": 7},
]
print("Сводка по категориям:")
totals = totals_by_category(records)
for category in sorted(totals):
    print(f"{category}: {totals[category]} снимков")
category = input("Введите категорию для поиска: ")
found = titles_in_category(records, category)
if found:
    for title in found:
        print(title)
    print(f"Количество: {len(found)}")
else:
    print("Нет снимков в этой категории")
