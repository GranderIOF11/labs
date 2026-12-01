"""Проверки collections_lab."""
from collections_lab import (word_counts, common_topics, all_topics,
                             totals_by_category, titles_in_category)
assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}
assert word_counts("  ") == {}
assert common_topics(["python", "sql", "python"], ["sql", "git"]) == ["sql"]
assert all_topics(["python", "sql", "python"], ["sql", "git"]) == ["git", "python", "sql"]
assert common_topics([], ["sql", "git"]) == []
assert all_topics([], ["sql", "git"]) == ["git", "sql"]
assert common_topics([], []) == []
assert all_topics([], []) == []
records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]
assert totals_by_category(records) == {"основное": 7, "дополнительное": 2}
photos = [
    {"title": "Закат на мосту", "category": "пейзаж", "amount": 12},
    {"title": "Портрет сестры", "category": "портрет", "amount": 8},
    {"title": "Утро в поле", "category": "пейзаж", "amount": 15},
    {"title": "Кошка на подоконнике", "category": "животные", "amount": 5},
    {"title": "Городские огни", "category": "город", "amount": 20},
    {"title": "Дождь за стеклом", "category": "город", "amount": 7},
]
assert totals_by_category(photos) == {"пейзаж": 27, "портрет": 8,
                                      "животные": 5, "город": 27}
assert titles_in_category(photos, "пейзаж") == ["Закат на мосту", "Утро в поле"]
assert titles_in_category(photos, "архитектура") == []
assert titles_in_category([], "пейзаж") == []
assert totals_by_category([]) == {}
snapshot = [record.copy() for record in photos]
totals_by_category(photos)
titles_in_category(photos, "город")
assert photos == snapshot
print("Все проверки пройдены")
